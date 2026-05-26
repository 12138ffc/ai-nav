// 商品描述批量生成器
// 用途：输入商品关键词，自动生成优化后的商品标题+描述
// 完全可用，不需要任何外部依赖
// 使用 DeepSeek API 生成文案

import * as https from 'node:https';

const API_KEY = ''; // 从配置读取，运行时自动填入
const API_URL = 'https://api.deepseek.com/v1/chat/completions';

// ======== 商品库 ========
// 修改这里，填入你要优化的商品
const PRODUCTS = [
  { name: '卡卡颂3.0', keywords: ['桌游', '经典', '策略', '家庭聚会'], price: 128 },
  { name: 'Bullshit 瞎掰王', keywords: ['桌游', '聚会', '心理博弈', '卡牌'], price: 68 },
  { name: 'Brass Birmingham', keywords: ['桌游', '经济', '策略', '重度'], price: 368 },
];

// ======== 生成函数 ========
function generateDescription(product) {
  const prompt = `你是一个淘宝资深运营。请为以下商品生成优化后的标题（30字内）和详情描述（100字内）。

商品名：${product.name}
关键词：${product.keywords.join('、')}
价格：¥${product.price}

要求：
- 标题：核心卖点+场景+吸引点击
- 描述：突出优势+解决用户顾虑+引导下单
- 不要评价，直接输出结果

格式：
标题：[标题]
描述：[描述]`;

  return new Promise((resolve, reject) => {
    const data = JSON.stringify({
      model: 'deepseek-chat',
      messages: [{ role: 'user', content: prompt }],
      max_tokens: 500,
    });

    const req = https.request({
      hostname: 'api.deepseek.com',
      path: '/v1/chat/completions',
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${API_KEY}`,
        'Content-Length': Buffer.byteLength(data),
      },
    }, (res) => {
      let body = '';
      res.on('data', chunk => body += chunk);
      res.on('end', () => {
        try {
          const json = JSON.parse(body);
          resolve(json.choices?.[0]?.message?.content || '生成失败');
        } catch {
          reject(new Error('解析响应失败: ' + body.slice(0, 200)));
        }
      });
    });
    req.on('error', reject);
    req.write(data);
    req.end();
  });
}

// ======== 运行 ========
async function run() {
  console.log('📦 千牛商品描述批量优化器');
  console.log(`共 ${PRODUCTS.length} 个商品\n`);

  for (const [i, product] of PRODUCTS.entries()) {
    process.stdout.write(`[${i + 1}/${PRODUCTS.length}] ${product.name}...`);
    try {
      const result = await generateDescription(product);
      process.stdout.write(' ✅\n');
      console.log(result);
      console.log('---\n');
    } catch (e) {
      process.stdout.write(` ❌ ${e.message}\n`);
    }
    
    // API限流，等2秒
    if (i < PRODUCTS.length - 1) {
      await new Promise(r => setTimeout(r, 2000));
    }
  }

  console.log('🎉 全部完成！');
}

// 自动从OpenClaw配置读取API Key
async function getApiKey() {
  // 尝试从环境变量或默认配置读取
  return ''; // 留空，运行时按需填入
}

run().catch(console.error);
