// Edge TTS via WebSocket - zero dependencies (uses built-in fetch + WebSocket from node 24)
// Microsoft Edge Read Aloud internal API

const VOICE = 'zh-CN-YunyangNeural';

function buildSsml(text) {
  const escaped = text
    .replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  return `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="zh-CN"><voice name="${VOICE}"><prosody rate="0%" pitch="0%">${escaped}</prosody></voice></speak>`;
}

function wavHeader(dataLen) {
  const buf = Buffer.alloc(44);
  const sr = 24000, ch = 1, bps = 16, br = sr * ch * bps / 8, ba = ch * bps / 8;
  buf.write('RIFF', 0); buf.writeUInt32LE(36 + dataLen, 4);
  buf.write('WAVE', 8); buf.write('fmt ', 12); buf.writeUInt32LE(16, 16);
  buf.writeUInt16LE(1, 20); buf.writeUInt16LE(ch, 22);
  buf.writeUInt32LE(sr, 24); buf.writeUInt32LE(br, 28);
  buf.writeUInt16LE(ba, 32); buf.writeUInt16LE(bps, 34);
  buf.write('data', 36); buf.writeUInt32LE(dataLen, 40);
  return buf;
}

function uuid() {
  return 'xxxxxxxxxxxx4xxxyxxxxxxxxxxxxxxx'.replace(/[xy]/g, c => {
    const r = Math.random() * 16 | 0;
    return (c === 'x' ? r : (r & 0x3 | 0x8)).toString(16);
  });
}

async function synthesize(text) {
  const ssml = buildSsml(text);
  const connId = uuid();
  const reqId = uuid().substring(0, 20);

  const ws = new WebSocket(
    `wss://speech.platform.bing.com/consumer/speech/synthesize/readaloud/edge/v1?TrustedClientToken=6A5AA1D4EAFF4E9FB37E23D68491D6F4&ConnectionId=${connId}`
  );

  return new Promise((resolve, reject) => {
    const audioChunks = [];
    const timeout = setTimeout(() => { ws.close(); reject(new Error('TTS timeout')); }, 25000);

    ws.onopen = () => {
      const ts = new Date().toISOString().replace(/[:-]/g, '').split('.')[0] + 'Z';
      ws.send(`X-RequestId:${reqId}\r\nContent-Type:application/ssml+xml\r\nX-Timestamp:${ts}\r\nPath:speech\r\n\r\n${ssml}`);
    };

    ws.onmessage = (event) => {
      if (typeof event.data === 'string') return; // header, skip
      audioChunks.push(event.data);
    };

    ws.onclose = () => {
      clearTimeout(timeout);
      if (audioChunks.length === 0) return reject(new Error('No audio'));
      const raw = Buffer.concat(audioChunks.map(d => Buffer.from(d)));
      const wav = Buffer.concat([wavHeader(raw.length), raw]);
      resolve(wav);
    };

    ws.onerror = (e) => { clearTimeout(timeout); reject(e); };
  });
}

const text = process.argv[2];
const out = process.argv[3] || 'output.wav';

if (!text) { console.log('Usage: node tts_final.mjs "text" [out.wav]'); process.exit(1); }

console.log(`🎙️  "${text.slice(0, 60)}..."`);
synthesize(text).then(wav => {
  require('fs').writeFileSync(out, wav);
  console.log(`✅ ${out} (${(wav.length/1024).toFixed(1)} KB, ${(wav.length/48000).toFixed(1)}s)`);
}).catch(e => { console.error('❌', e.message); process.exit(1); });
