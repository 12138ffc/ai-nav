// Edge TTS using WebSocket to Microsoft's TTS endpoint
import WebSocket from 'ws';
import * as crypto from 'node:crypto';
import * as fs from 'node:fs';

const VOICE = 'zh-CN-YunyangNeural';

function buildSsml(text) {
  const escaped = text
    .replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;');
  return `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="zh-CN"><voice name="${VOICE}"><prosody rate="0%" pitch="0%">${escaped}</prosody></voice></speak>`;
}

function wavHeader(dataLen) {
  const buf = Buffer.alloc(44);
  const sr = 24000, ch = 1, bps = 16;
  const br = sr * ch * bps / 8;
  const ba = ch * bps / 8;
  buf.write('RIFF', 0);
  buf.writeUInt32LE(36 + dataLen, 4);
  buf.write('WAVE', 8);
  buf.write('fmt ', 12);
  buf.writeUInt32LE(16, 16);
  buf.writeUInt16LE(1, 20);
  buf.writeUInt16LE(ch, 22);
  buf.writeUInt32LE(sr, 24);
  buf.writeUInt32LE(br, 28);
  buf.writeUInt16LE(ba, 32);
  buf.writeUInt16LE(bps, 34);
  buf.write('data', 36);
  buf.writeUInt32LE(dataLen, 40);
  return buf;
}

async function synthesize(text) {
  const ssml = buildSsml(text);
  const rid = crypto.randomUUID().replace(/-/g, '').substring(0, 20);

  return new Promise((resolve, reject) => {
    const ws = new WebSocket(
      `wss://speech.platform.bing.com/consumer/speech/synthesize/readaloud/edge/v1?TrustedClientToken=6A5AA1D4EAFF4E9FB37E23D68491D6F4&ConnectionId=${rid}`,
      { headers: { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0)' } }
    );

    let audioChunks = [];
    let timeout = setTimeout(() => {
      ws.close();
      reject(new Error('Timeout'));
    }, 20000);

    ws.on('open', () => {
      // Send SSML
      const msg = `X-RequestId:${rid}\r\nContent-Type:application/ssml+xml\r\nX-Timestamp:${new Date().toISOString().replace(/[:-]/g,'').split('.')[0]}Z\r\nPath:speech\r\n\r\n${ssml}`;
      ws.send(msg);
    });

    ws.on('message', (data) => {
      const str = data.toString();
      if (str.startsWith('X-RequestId:')) {
        // Header, might contain audio metadata
      }
      
      // Binary audio data comes as raw 24kHz PCM
      if (Buffer.isBuffer(data) || data instanceof Buffer) {
        audioChunks.push(data);
      }
    });

    ws.on('close', () => {
      clearTimeout(timeout);
      if (audioChunks.length === 0) {
        return reject(new Error('No audio received'));
      }
      const raw = Buffer.concat(audioChunks);
      const wav = Buffer.concat([wavHeader(raw.length), raw]);
      resolve(wav);
    });

    ws.on('error', reject);
  });
}

async function main() {
  const text = process.argv[2];
  const out = process.argv[3] || 'output.wav';

  if (!text) {
    console.log('Usage: node tts3.mjs "text to speak" [output.wav]');
    process.exit(1);
  }

  console.log(`🎙️  TTS: "${text.slice(0, 50)}..."`);
  const wav = await synthesize(text);
  fs.writeFileSync(out, wav);
  console.log(`✅ Saved: ${out} (${(wav.length / 1024).toFixed(1)} KB, ${(wav.length / 48000).toFixed(1)}s)`);
}

main().catch(e => { console.error('❌', e.message); process.exit(1); });
