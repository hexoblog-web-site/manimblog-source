#!/usr/bin/env node
/**
 * 装备页 · 新建一篇内容页
 *
 *   node tools/new-equipment.js "匹克 62 骨自动伞：62 不是伞骨数" "通勤出行"
 *   node tools/new-equipment.js "标题" "分组" top值
 *
 * 做的事：
 *   1. 从 source/equipment/_template.md 生成骨架
 *   2. 自动填 date / 组内 top（不给就取该组当前最大值 +1）
 *   3. 建好图片目录 source/uploads/shop/YYYY/MMDD
 *   4. 打印接下来要填的字段
 */
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const EQ_DIR = path.join(ROOT, 'source', 'equipment');
const TPL = path.join(EQ_DIR, '_template.md');

const args = process.argv.slice(2);
if (args.length < 2) {
  console.log('用法: node tools/new-equipment.js "标题" "分组名" [top]');
  process.exit(1);
}
const [title, kind, topArg] = args;

const pad = (n) => String(n).padStart(2, '0');
const now = new Date();
const ymd = `${now.getFullYear()}${pad(now.getMonth() + 1)}${pad(now.getDate())}`;
const yyyy = String(now.getFullYear());
const mmdd = `${pad(now.getMonth() + 1)}${pad(now.getDate())}`;
const dateStr = `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())} ${pad(now.getHours())}:${pad(now.getMinutes())}:00`;

// 组内 top：取现有同组文章最大值 +1
function maxTop(kindName) {
  let max = 0;
  for (const f of fs.readdirSync(EQ_DIR)) {
    if (!f.endsWith('.md') || f.startsWith('_') || f === 'index.md') continue;
    const t = fs.readFileSync(path.join(EQ_DIR, f), 'utf8');
    if (!new RegExp(`^kind:\\s*${kindName}\\s*$`, 'm').test(t)) continue;
    const m = t.match(/^top:\s*(\d+)/m);
    if (m) max = Math.max(max, Number(m[1]));
  }
  return max + 1;
}

const top = topArg ? String(topArg) : String(maxTop(kind));

// 各组的固定描述，新建时自动带上（改文案只改这里）
const GROUP_DESC = {
  '数码配件': '每天在用的数码装备，主打一个真好用。',
  '桌面生产力': '每天在用的桌面装备，主打一个真好用。',
  '通勤出行': '每天背着来回的那几样，舒服与否全看它们。',
  '健康养生': '工位上那些看不见的损耗，靠它们找补回来一点是一点。',
  '顺手买的小东西': '几十块的耗材和小件，买的时候不用想太久，用起来能省不少事。'
};

let tpl = fs.readFileSync(TPL, 'utf8');
tpl = tpl.replace(/^<!--[\s\S]*?-->\s*/, ''); // 去掉模板说明
tpl = tpl
  .replace(/^title:.*$/m, `title: ${title}`)
  .replace(/^kind:.*$/m, `kind: ${kind}`)
  .replace(/^kind_desc:.*$/m, `kind_desc: ${GROUP_DESC[kind] || '一句话说清这组是干什么的。'}`)
  .replace(/^top:.*$/m, `top: ${top}`)
  .replace(/^date:.*$/m, `date: ${dateStr}`)
  .replace(/^abbrlink:.*$/m, `abbrlink: ${Math.random().toString(16).slice(2, 10)}`)
  .replace(/2026\/0101/g, `${yyyy}/${mmdd}`)
  .replace(/20260101/g, `${ymd}`);

// 文件名：标题里冒号前那一段，去掉空格与特殊符号
const slug = title.split(/[：:]/)[0].replace(/[\s"'’“”·/\\|?*<>]/g, '').slice(0, 40) || '未命名装备';
const outFile = path.join(EQ_DIR, `${slug}.md`);
if (fs.existsSync(outFile)) {
  console.error(`已存在：${path.relative(ROOT, outFile)}`);
  process.exit(1);
}
fs.writeFileSync(outFile, tpl, 'utf8');

const imgDir = path.join(ROOT, 'source', 'uploads', 'shop', yyyy, mmdd);
fs.mkdirSync(imgDir, { recursive: true });

console.log(`\n已创建：${path.relative(ROOT, outFile)}`);
console.log(`分组：${kind}   top：${top}   日期：${dateStr}`);
console.log(`图片目录：${path.relative(ROOT, imgDir)}`);
console.log(`\n接下来要填（其余留空也没事）：`);
console.log(`  spec / price / cover / link / qr / description`);
console.log(`  图片命名：${ymd}1200001.jpg 起，001 封面、002 003 正文、004 二维码\n`);
