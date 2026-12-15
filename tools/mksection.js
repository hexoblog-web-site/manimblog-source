'use strict';
/* 从一个已生成的页面里抽出某一节，拼成可单独截图的预览页
 * 用法：node tools/mksection.js <源 html> <起始片段> <结束片段> <输出 html>
 */
const fs = require('fs');

const [src, startMark, endMark, out] = process.argv.slice(2);
const h = fs.readFileSync(src, 'utf8');

const i = h.indexOf(startMark);
const j = h.indexOf(endMark, i);
if (i < 0 || j < 0) {
  console.error('未找到标记', i, j);
  process.exit(1);
}
const seg = h.slice(h.lastIndexOf('<h3', i), h.lastIndexOf('<h3', j));

const cfgMatch = h.match(/<script[^>]*data-mermaid[^>]*><\/script>/);
const cfg = cfgMatch ? cfgMatch[0] : '';
const mods = (h.match(/<script src="\/js\/modules\/diagram\.js[^"]*"><\/script>/g) || []).join('');

const page = '<!DOCTYPE html><html><head><meta charset="utf-8">' +
  '<link rel="stylesheet" href="/css/style.css"></head>' +
  '<body style="margin:0;padding:24px;background:var(--c-bg)">' +
  '<div id="article-container" class="post-body post-content" style="max-width:680px">' +
  seg + '</div>' + cfg + mods + '</body></html>';

fs.writeFileSync(out, page);
console.log('写出', out, page.length, '字节；配置脚本', cfg ? '有' : '无');
