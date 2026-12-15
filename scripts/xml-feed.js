/* global hexo */
'use strict';

/**
 * XML 输出的两处修正（站点级脚本，不涉及主题）
 *
 * 一、乱码
 *   hexo-server 的 route 中间件命中 feed 时把 Content-Type 写死成
 *   `application/atom+xml`，却不带 charset。Chrome 不认识这个类型，
 *   退化成按系统默认编码（简体中文 Windows 是 GBK）解码，
 *   于是 UTF-8 的中文全变成「楠嗘敼绗旇」这类乱码。
 *   文件本身没问题——`<?xml version="1.0" encoding="utf-8"?>` 一直都在。
 *
 *   下面这个中间件用 priority 1 抢在 hexo-server 自带中间件（默认 10）之前
 *   注册，包一层 setHeader，凡是 XML / JSON 类响应都补上 `charset=utf-8`。
 *
 * 二、排版
 *   hexo-generator-feed 与 sitemap / search 的 nunjucks 模板把 `{% if %}`
 *   单独成行，条件不成立时那一行只剩下模板自身的缩进空格，于是 XML 源码里
 *   到处都是「只有空格的行」（atom 360 行、sitemap 218 行、search 514 行），
 *   看上去东一块西一块。
 *
 *   feed 生成器直接用 nunjucks 渲染，不经过 Hexo 的 render 管线，
 *   所以 `after_render:xml` 不会触发——只能在 after_generate 里
 *   改写 route 中的内容（同时也就是 `hexo generate` 最终写盘的内容）。
 */

// 需要补 charset 的响应类型（hexo 给 html 设的 text/html 也不带 charset，
// 页面里有 <meta charset> 兜底，一并补上无害）
const NEED_CHARSET = /^(?:application|text)\/(?:atom\+xml|rss\+xml|xml|json|javascript|html)/i;

// 会被清洗的 XML 产物
const XML_ROUTES = ['atom.xml', 'sitemap.xml', 'baidusitemap.xml', 'search.xml'];

hexo.extend.filter.register('server_middleware', app => {
  app.use((req, res, next) => {
    const original = res.setHeader;

    res.setHeader = function (name, value) {
      if (
        String(name).toLowerCase() === 'content-type' &&
        typeof value === 'string' &&
        NEED_CHARSET.test(value) &&
        !/charset=/i.test(value)
      ) {
        value = `${value}; charset=utf-8`;
      }
      return original.call(this, name, value);
    };

    next();
  });
}, 1);

function readRoute(path) {
  return new Promise((resolve, reject) => {
    const stream = hexo.route.get(path);
    if (!stream) return resolve(null);

    const chunks = [];
    stream.on('data', chunk => chunks.push(Buffer.from(chunk)));
    stream.on('end', () => resolve(Buffer.concat(chunks).toString('utf8')));
    stream.on('error', reject);
  });
}

function tidy(xml) {
  const cleaned = xml
    .split(/\r?\n/)
    .map(line => line.replace(/[ \t]+$/, ''))
    .filter(line => line !== '')
    .join('\n');

  return cleaned.endsWith('\n') ? cleaned : `${cleaned}\n`;
}

hexo.extend.filter.register('after_generate', () => {
  return Promise.all(XML_ROUTES.map(async name => {
    const raw = await readRoute(name);
    if (!raw) return;

    const next = tidy(raw);
    if (next !== raw) hexo.route.set(name, next);
  }));
});
