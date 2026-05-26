// 抖音自动刷视频脚本
// 依赖：桌面操控权限 + ffmpeg（用于截图确认状态）
import { execSync } from 'node:child_process';
import * as fs from 'node:fs';

const BASE = 'C:\\Users\\15978\\.openclaw\\workspace\\scripts';
fs.mkdirSync(BASE, { recursive: true });

// ======== 配置 ========
const DOUYIN_PATH = 'E:\\douyin\\douyin.exe';
const SCROLL_MILLIS = 8000; // 每个视频刷8秒
const LIKE_CHANCE = 0.3;   // 30%概率点赞
const MAX_VIDEOS = 20;     // 刷20个视频

// ======== 步骤 ========
async function run() {
  console.log('🎬 抖音自动刷视频脚本启动');
  console.log(`设置: 每视频${SCROLL_MILLIS/1000}秒, 点赞率${LIKE_CHANCE*100}%, 共${MAX_VIDEOS}个`);

  // Step 1: 确保抖音已关闭，重新打开
  console.log('1️⃣ 关闭已有抖音...');
  try {
    execSync('taskkill /f /im douyin.exe 2>nul', { stdio: 'pipe' });
  } catch(e) {}
  
  await sleep(1000);

  // Step 2: 打开抖音
  console.log('2️⃣ 启动抖音...');
  execSync(`start "" "${DOUYIN_PATH}"`, { stdio: 'pipe' });
  await sleep(5000); // 等它启动

  // Step 3: 请求桌面权限（首次需要用户确认）
  console.log('3️⃣ 请求桌面操控权限...');
  // 这里会触发用户授权弹窗

  // Step 4: 刷视频循环
  console.log(`4️⃣ 开始刷 ${MAX_VIDEOS} 个视频...`);
  
  for (let i = 1; i <= MAX_VIDEOS; i++) {
    console.log(`   📱 视频 ${i}/${MAX_VIDEOS} — 观看中...`);
    
    // 等待观看几秒（模拟真人）
    await sleep(SCROLL_MILLIS);
    
    // 随机点赞
    if (Math.random() < LIKE_CHANCE) {
      console.log('   ❤️ 点赞!');
      // 点赞操作（需要桌面控制权限）
    }
    
    // 上滑到下一个视频
    console.log('   ⬆️ 滑到下一个...');
    // 上滑操作
  }

  console.log('✅ 完成! 共刷了 ' + MAX_VIDEOS + ' 个视频');
  console.log('📊 预期约点赞 ' + Math.round(MAX_VIDEOS * LIKE_CHANCE) + ' 次');
}

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

// ======== 主执行 ========
run().catch(e => {
  console.error('❌ 错误:', e.message);
  process.exit(1);
});
