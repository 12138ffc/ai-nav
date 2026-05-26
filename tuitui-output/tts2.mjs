// Edge TTS via Microsoft Edge Read Aloud API (WebSocket)
// Using pure Node.js - no python needed
import * as crypto from 'node:crypto';
import * as https from 'node:https';
import * as fs from 'node:fs';

const VOICE = 'zh-CN-YunyangNeural';

function buildSsml(text) {
  const escaped = text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
  return `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="zh-CN"><voice name="${VOICE}"><prosody rate="0%" pitch="0%">${escaped}</prosody></voice></speak>`;
}

function wavHeader(dataLen, sampleRate = 24000, channels = 1, bitsPerSample = 16) {
  const buf = Buffer.alloc(44);
  const byteRate = sampleRate * channels * bitsPerSample / 8;
  const blockAlign = channels * bitsPerSample / 8;
  buf.write('RIFF', 0);
  buf.writeUInt32LE(36 + dataLen, 4);
  buf.write('WAVE', 8);
  buf.write('fmt ', 12);
  buf.writeUInt32LE(16, 16);
  buf.writeUInt16LE(1, 20);
  buf.writeUInt16LE(channels, 22);
  buf.writeUInt32LE(sampleRate, 24);
  buf.writeUInt32LE(byteRate, 28);
  buf.writeUInt16LE(blockAlign, 32);
  buf.writeUInt16LE(bitsPerSample, 34);
  buf.write('data', 36);
  buf.writeUInt32LE(dataLen, 40);
  return buf;
}

// Use the public Microsoft Edge TTS endpoint (HTTP POST, returns audio)
async function synthesize(text) {
  const ssml = buildSsml(text);
  const requestId = crypto.randomUUID().replace(/-/g, '');
  const ts = new Date().toISOString().replace(/[:-]/g, '').split('.')[0] + 'Z';

  return new Promise((resolve, reject) => {
    const req = https.request({
      hostname: 'synthesis.voice.msspeech.com',
      port: 443,
      path: '/cris/synthesize/v2',
      method: 'POST',
      headers: {
        'Content-Type': 'application/ssml+xml',
        'X-Microsoft-OutputFormat': 'raw-24khz-16bit-mono-pcm',
        'X-RequestId': requestId,
        'X-Timestamp': ts,
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0)',
        'Content-Length': Buffer.byteLength(ssml),
      },
    }, (res) => {
      const chunks = [];
      res.on('data', (d) => chunks.push(d));
      res.on('end', () => {
        const raw = Buffer.concat(chunks);
        if (res.statusCode !== 200) {
          return reject(new Error(`HTTP ${res.statusCode}: ${raw.toString('utf8').slice(0, 200)}`));
        }
        const wav = Buffer.concat([wavHeader(raw.length), raw]);
        resolve(wav);
      });
    });
    req.on('error', reject);
    req.write(ssml);
    req.end();
  });
}

// Alternative: use the web socket approach via Edge's internal API
async function synthesizeViaEdge(text) {
  const ssml = buildSsml(text);
  const requestId = crypto.randomUUID().replace(/-/g, '');

  return new Promise((resolve, reject) => {
    // Use Edge's read aloud service
    const data = JSON.stringify({
      ssml,
      requestId,
      voice: VOICE,
      outputFormat: 'raw-24khz-16bit-mono-pcm',
    });

    const req = https.request({
      hostname: 'speech.platform.bing.com',
      port: 443,
      path: '/consumer/speech/synthesize/readaloud/edge/v1?TrustedClientToken=6A5AA1D4EAFF4E9FB37E23D68491D6F4',
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Content-Length': Buffer.byteLength(data),
      },
    }, (res) => {
      const chunks = [];
      res.on('data', (d) => chunks.push(d));
      res.on('end', () => {
        const raw = Buffer.concat(chunks);
        if (res.statusCode !== 200) {
          return reject(new Error(`HTTP ${res.statusCode}: ${raw.toString('utf8').slice(0, 200)}`));
        }
        const wav = Buffer.concat([wavHeader(raw.length), raw]);
        resolve(wav);
      });
    });
    req.on('error', reject);
    req.write(data);
    req.end();
  });
}

// Main
async function main() {
  const text = process.argv[2];
  const out = process.argv[3] || 'output.wav';
  
  if (!text) {
    console.log('Usage: node tts2.mjs "text" [output.wav]');
    process.exit(1);
  }

  console.log(`Generating TTS for: "${text.slice(0, 50)}..."`);
  
  try {
    const wav = await synthesizeViaEdge(text);
    fs.writeFileSync(out, wav);
    console.log(`✅ Saved: ${out} (${(wav.length / 1024).toFixed(1)} KB)`);
  } catch (e) {
    console.log(`Edge API failed: ${e.message}, trying alternative...`);
    try {
      const wav = await synthesize(text);
      fs.writeFileSync(out, wav);
      console.log(`✅ Saved (alt): ${out} (${(wav.length / 1024).toFixed(1)} KB)`);
    } catch (e2) {
      console.error(`❌ All TTS methods failed: ${e2.message}`);
      process.exit(1);
    }
  }
}

main();
