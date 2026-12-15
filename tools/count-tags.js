/**
 * 标签插件计数（统一口径：渲染函数，不是注册名）
 *
 * 规则：`hexo.extend.tag.register('name', fn)` 里，fn 是同一个标识符的只算 1 个
 * （别名，如 subnote→postNote、hideToggle/hideBlock→block）；匿名函数各算各的
 * （如 hideInline 与 hide 是两份实现，算 2 个）。
 *
 * 用法：node tools/count-tags.js [主题目录...]
 */
const fs = require('fs');
const path = require('path');

function walk(dir, out = []) {
  for (const f of fs.readdirSync(dir)) {
    if (f === 'node_modules' || f === '.git') continue;
    const p = path.join(dir, f);
    const st = fs.statSync(p);
    if (st.isDirectory()) walk(p, out);
    else if (f.endsWith('.js')) out.push(p);
  }
  return out;
}

const RE = /extend\.tag\.register\(\s*['"]([\w-]+)['"]\s*,\s*(function\s*\(|function\s+[\w$]+|[A-Za-z_$][\w$]*)/g;

function scan(dir) {
  const names = [];
  const impls = new Map(); // impl id -> [names]
  let anon = 0;
  for (const file of walk(dir)) {
    const src = fs
      .readFileSync(file, 'utf8')
      .replace(/\/\*[\s\S]*?\*\//g, '')
      .replace(/^\s*\/\/.*$/gm, '');
    RE.lastIndex = 0;
    let m;
    while ((m = RE.exec(src))) {
      const name = m[1];
      const target = m[2].trim();
      names.push(name);
      let key;
      if (target.startsWith('function')) key = `${file}#anon${++anon}`;
      else key = `${file}#id:${target}`;
      if (!impls.has(key)) impls.set(key, { file, target, names: [] });
      impls.get(key).names.push(name);
    }
  }
  const aliases = [];
  for (const v of impls.values()) if (v.names.length > 1) aliases.push(v.names.join(' = '));
  return { names: [...new Set(names)].sort(), fns: impls.size, aliases };
}

const dirs = process.argv.slice(2);
const targets = dirs.length ? dirs : ['themes/anzhiyu', 'themes/butterfly', 'themes/mint'];
console.log('主题'.padEnd(12), '注册名', ' 渲染函数', '  别名');
for (const d of targets) {
  const r = scan(d);
  console.log(
    path.basename(path.resolve(d)).padEnd(12),
    String(r.names.length).padEnd(6),
    String(r.fns).padEnd(9),
    r.aliases.join(' | ') || '—'
  );
}
