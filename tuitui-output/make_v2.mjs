// 小说推文 v2 - 竖屏文字卡点视频
import { execSync } from 'node:child_process';
import * as fs from 'node:fs';

const OUT = 'C:\\Users\\15978\\.openclaw\\workspace\\tuitui-output';
const W = 720, H = 1280;
const FONT = 'C\\:/Windows/Fonts/msyhbd.ttc';
const FONT2 = 'C\\:/Windows/Fonts/simkai.ttf';

// 文案
const LINES = [
  { t: '日耀当空，金秋的阳光', s: 0.0, d: 2.5, f: FONT, sz: 46, c: 'white' },
  { t: '懒洋洋的洒在南国大地。', s: 2.0, d: 2.5, f: FONT, sz: 46, c: 'white' },
  { t: '"砰！"', s: 4.0, d: 1.5, f: FONT, sz: 80, c: '#FF4444' },
  { t: '全场目光，落于高台之上', s: 5.0, d: 3.0, f: FONT, sz: 46, c: 'white' },
  { t: '"叶晨，此次比试通过！"', s: 7.5, d: 3.0, f: FONT2, sz: 48, c: '#FFD700' },
  { t: '少年嘴角浮现一抹嘲讽：', s: 10.0, d: 2.5, f: FONT, sz: 42, c: 'white' },
  { t: '"承让了。"', s: 12.0, d: 2.0, f: FONT, sz: 56, c: '#00BFFF' },
  { t: '→ 点击查看《日耀当空》全文', s: 14.0, d: 4.0, f: FONT, sz: 32, c: '#FFD700' },
];

const DURATION = 18;

function buildFilter() {
  const txtFilters = LINES.map(l => {
    const text = l.t.replace(/'/g, "'\\\\\\''").replace(/"/g, '\\"');
    const y = `(h-text_h)/2${(parseInt(l.s) % 2 === 0) ? '-40' : '+40'}`;
    return `drawtext=text='${text}':fontcolor=${l.c}:fontsize=${l.sz}:x=(w-text_w)/2:y=${y}:fontfile='${l.f}':enable='between(t,${l.s},${l.s+l.d})'`;
  });

  const filter = `[0:v]${txtFilters.join(',\n')}[v]`;
  fs.writeFileSync(`${OUT}/filter_v2.txt`, filter);
  return filter;
}

function run() {
  console.log('🎬 Building v2...');
  buildFilter();
  
  const cmd = `ffmpeg -y -f lavfi -i "color=c=#0a0a1a:s=${W}x${H}:d=${DURATION}:r=30" -filter_complex_script "${OUT}/filter_v2.txt" -map "[v]" -c:v libx264 -preset fast -crf 23 -pix_fmt yuv420p "${OUT}/tuitui_v2.mp4" 2>&1`;
  
  try {
    const out = execSync(cmd, { encoding: 'utf8', timeout: 120000 });
    console.log('✅ Done:', `${OUT}\\tuitui_v2.mp4`);
  } catch (e) {
    console.error('❌', e.message);
    if (e.stdout) console.error(e.stdout.slice(-500));
  }
}

run();
