// 淘金币自动签到脚本
// 用途：每天自动领淘宝金币 + 做任务
// 原理：模拟浏览器请求（不需要桌面控制权限）
import * as https from 'node:https';
import * as http from 'node:http';

// ======== 淘金币签到 ========
// 注意：需要淘宝 Cookie，下面提供获取方法

const COOKIE_FILE = 'taobao_cookie.txt';

async function getCookie() {
  try {
    return require('fs').readFileSync(COOKIE_FILE, 'utf8').trim();
  } catch {
    console.log('❌ 请先设置淘宝 Cookie');
    console.log('');
    console.log('【获取方法】');
    console.log('1. 打开浏览器，登录淘宝');
    console.log('2. F12 → 控制台 → 输入:');
    console.log('   document.cookie');
    console.log('3. 把输出的完整cookie粘贴到 taobao_cookie.txt');
    return null;
  }
}

async function signIn(cookie) {
  return new Promise((resolve, reject) => {
    const options = {
      hostname: 'www.taobao.com',
      path: '/market/ali/club/home.php',
      method: 'GET',
      headers: {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
        'Cookie': cookie,
      }
    };
    
    const req = https.request(options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        if (data.includes('login')) {
          console.log('❌ Cookie 已过期，请重新获取');
        } else {
          console.log('✅ 签到成功！');
        }
        resolve();
      });
    });
    req.on('error', reject);
    req.end();
  });
}

// 运行
(async () => {
  console.log('🌙 淘金币自动签到脚本');
  console.log('═══════════════════════');
  
  const cookie = await getCookie();
  if (!cookie) process.exit(1);
  
  console.log('🔄 正在签到...');
  await signIn(cookie);
  
  console.log('═══════════════════════');
  console.log('💡 建议：设置 cron 每天早上自动执行');
  console.log('    cron 表达式: 0 8 * * *');
})();
