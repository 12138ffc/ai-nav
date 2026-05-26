// 小说推文视频生成器 - 纯 ffmpeg 字幕版
// 30秒推文：悬念开头+高潮转折
import { execSync } from 'node:child_process';
import * as fs from 'node:fs';
import * as path from 'node:path';

const OUTDIR = 'C:\\Users\\15978\\.openclaw\\workspace\\tuitui-output';
const W = 720, H = 1280; // 9:16 竖屏

// ============ 推文文案（30秒版） ============
const LINES = [
  // 每行：文字, 开始秒, 持续秒, 字体大小
  { text: '日耀当空，金秋的阳光', start: 0, dur: 3, size: 48 },
  { text: '懒洋洋的洒在南国大地。', start: 2, dur: 3, size: 48 },
  { text: '"砰！"', start: 4.5, dur: 1.5, size: 72, color: 'red' },
  { text: '高台上四道身影应声倒地', start: 5.5, dur: 3, size: 48 },
  { text: '全场目光落于那道身影之上', start: 8, dur: 3, size: 48 },
  { text: '"叶晨，此次比试通过！"', start: 10.5, dur: 3, size: 52, color: 'yellow' },
  { text: '少年嘴角浮现一丝嘲讽', start: 13, dur: 2.5, size: 44 },
  { text: '"承让了。"', start: 15, dur: 2, size: 52, color: 'cyan' },
  { text: '', start: 16.5, dur: 0.5, size: 1 }, // gap
  { text: '一道惨叫声响起——', start: 17, dur: 2.5, size: 48, color: 'red' },
  { text: '银色武士长袍的少年', start: 19, dur: 2.5, size: 48 },
  { text: '青龙血脉·风属最强！', start: 21, dur: 2.5, size: 56, color: 'cyan' },
  { text: '叶晨脸上闪过一丝黯然', start: 23, dur: 2.5, size: 44 },
  { text: '"唷，这不是叶二少爷吗？"', start: 25, dur: 3, size: 48, color: 'yellow' },
  { text: '全场目光骤然集中', start: 27.5, dur: 2.5, size: 44 },
];

// ============ 背景色渐变 ============
const BG_COLORS = [
  { start: 0, color: '0x1a1a2e' },   // 深蓝紫
  { start: 5, color: '0x16213e' },   // 深蓝
  { start: 10, color: '0x0f3460' },  // 钴蓝
  { start: 15, color: '0x1a1a2e' },  // 回到深紫
  { start: 17, color: '0x2d1320' },  // 暗红 (惨叫声)
  { start: 19, color: '0x0f3460' },  // 蓝
  { start: 21, color: '0x1a3a5c' },  // 亮蓝 (青龙)
  { start: 23, color: '0x1a1a2e' },  // 暗
  { start: 25, color: '0x2d1320' },  // 暗红
];

// ============ Generate video ============
function makeVideo() {
  const duration = Math.max(...LINES.map(l => l.start + l.dur)) + 1;
  
  // Build complex ffmpeg filter
  // Background: solid color with gradient transitions
  // For simplicity: single dark bg with text overlay
  
  let filterParts = [
    // 1. Base black background video
    `color=c=black:s=${W}x${H}:d=${duration}:r=30`,
    // 2. Drawtext for each line
  ];

  // Text overlay filters
  const drawtextFilters = LINES
    .filter(l => l.text)
    .map((l, i) => {
      const escapedText = l.text
        .replace(/'/g, "\\\\\\'")
        .replace(/"/g, '\\"')
        .replace(/！/g, '!')
        .replace(/。/g, '.');
      
      const color = l.color || 'white';
      const size = l.size || 48;
      const x = '(w-text_w)/2';
      const y = '(h-text_h)/2';
      
      // Fade in/out
      const t = l.start;
      const d = l.dur;
      
      return `drawtext=text='${escapedText}':fontcolor=${color}:fontsize=${size}:x=${x}:y=${y}:enable='between(t,${t},${t+d})':fontfile='C\\:/Windows/Fonts/msyhbd.ttc'`;
    });

  const filter = `[0:v]${drawtextFilters.join(',\n')}[v]`;
  
  // Write to file
  const tmpFilterFile = path.join(OUTDIR, 'filter.txt');
  fs.writeFileSync(tmpFilterFile, filter);
  
  const outputPath = path.join(OUTDIR, 'tuitui_demo.mp4');
  
  const cmd = `ffmpeg -y -f lavfi -i "color=c=black:s=${W}x${H}:d=${duration}:r=30" -filter_complex_script "${tmpFilterFile}" -map "[v]" -c:v libx264 -preset ultrafast -crf 28 "${outputPath}" 2>&1`;
  
  console.log('🎬 Generating video...');
  console.log(`Duration: ${duration}s`);
  console.log(`Lines: ${LINES.length}`);
  
  try {
    const out = execSync(cmd, { encoding: 'utf8', timeout: 60000 });
    console.log('✅ Video saved:', outputPath);
    return outputPath;
  } catch (e) {
    console.error('❌ ffmpeg failed:', e.message);
    console.error(e.stdout?.slice(-500));
    process.exit(1);
  }
}

makeVideo();
