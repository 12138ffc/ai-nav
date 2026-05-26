// Edge TTS via Microsoft's speech API - WebSocket based
import * as crypto from 'node:crypto';
import * as https from 'node:https';
import * as http2 from 'node:http2';
import * as fs from 'node:fs';
import * as path from 'node:path';
import { Writable } from 'node:stream';
import { once } from 'node:events';

// Voices with prosody support
const VOICE = 'zh-CN-YunyangNeural'; // 沉稳男声旁白
// const VOICE = 'zh-CN-YunxiNeural'; // 年轻男声

function uuidv4() {
  return crypto.randomUUID();
}

function buildSsml(text, voice) {
  return `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="zh-CN">
    <voice name="${voice}">
      <prosody rate="0%" pitch="0%" volume="100">
        ${text.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
      </prosody>
    </voice>
  </speak>`;
}

function buildWavHeader(dataLength, sampleRate = 24000, channels = 1, bitsPerSample = 16) {
  const buffer = Buffer.alloc(44);
  const byteRate = sampleRate * channels * bitsPerSample / 8;
  const blockAlign = channels * bitsPerSample / 8;
  buffer.write('RIFF', 0);
  buffer.writeUInt32LE(36 + dataLength, 4);
  buffer.write('WAVE', 8);
  buffer.write('fmt ', 12);
  buffer.writeUInt32LE(16, 16); // chunk size
  buffer.writeUInt16LE(1, 20); // PCM
  buffer.writeUInt16LE(channels, 22);
  buffer.writeUInt32LE(sampleRate, 24);
  buffer.writeUInt32LE(byteRate, 28);
  buffer.writeUInt16LE(blockAlign, 32);
  buffer.writeUInt16LE(bitsPerSample, 34);
  buffer.write('data', 36);
  buffer.writeUInt32LE(dataLength, 40);
  return buffer;
}

async function synthesize(text, voice = VOICE) {
  return new Promise((resolve, reject) => {
    const ssml = buildSsml(text, voice);
    const requestId = uuidv4().replace(/-/g, '');
    const timestamp = new Date().toISOString().replace(/[:-]/g, '').split('.')[0] + 'Z';
    const connectId = uuidv4();

    const connectPath = `/consumer/speech/synthesize/readaloud/edge/v1?TrustedClientToken=6A5AA1D4EAFF4E9FB37E23D68491D6F4&ConnectionId=${connectId}`;

    const client = https.connect('speech.platform.bing.com', {
      method: 'CONNECT',
      path: connectPath,
      headers: {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
      }
    });

    let audioChunks = [];
    let audioSize = 0;
    client.on('connect', () => {
      // Send HTTP request over tunnel
      const req = client.request({
        'Content-Type': 'application/ssml+xml',
        'X-Microsoft-OutputFormat': 'raw-24khz-16bit-mono-pcm',
        'X-RequestId': requestId,
        'X-Timestamp': timestamp,
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Content-Length': Buffer.byteLength(ssml),
      });

      req.on('response', (res) => {
        // Parse response
        const chunks = [];
        res.on('data', (chunk) => chunks.push(chunk));
        res.on('end', () => {
          const full = Buffer.concat(chunks);
          // Find audio data boundary: look for "Path:audio\r\n"
          const audioStart = full.indexOf('Path:audio\r\n');
          if (audioStart >= 0) {
            const dataStart = full.indexOf('\r\n\r\n', audioStart) + 4;
            const audioData = full.subarray(dataStart);
            // Skip any trailing headers
            const nextHeader = audioData.indexOf('X-RequestId:');
            const pcmData = nextHeader > 0 ? audioData.subarray(0, nextHeader) : audioData;
            
            // Build WAV
            const wav = Buffer.concat([
              buildWavHeader(pcmData.length, 24000, 1, 16),
              pcmData
            ]);
            resolve(wav);
          } else {
            reject(new Error('No audio data in response: ' + full.toString('utf8', 0, 500)));
          }
        });
      });
      req.end(ssml);
    });

    client.on('error', reject);

    // Timeout
    setTimeout(() => {
      reject(new Error('TTS timeout'));
      client.destroy();
    }, 30000);

    // Pipe through
    client.end();
  });
}

// CLI usage
const text = process.argv[2];
const out = process.argv[3] || 'output.wav';

if (!text && process.stdin.isTTY) {
  console.log('Usage: node tts.mjs "text to speak" [output.wav]');
  console.log('   or: echo "text" | node tts.mjs [output.wav]');
  process.exit(1);
}

async function main() {
  const t = text || await new Promise(res => {
    let d = '';
    process.stdin.on('data', c => d += c);
    process.stdin.on('end', () => res(d.trim()));
  });
  console.log(`Synthesizing: "${t.slice(0, 40)}..."`);
  const wav = await synthesize(t);
  fs.writeFileSync(out, wav);
  console.log(`Saved: ${out} (${(wav.length/1024).toFixed(1)} KB)`);
}

main().catch(e => { console.error('Error:', e.message); process.exit(1); });
