#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""抓取相关热图 -> 筛相关性 -> 16:9 裁剪 -> 按站内命名规范落盘"""
import os, re, io, json, sys, html, hashlib, urllib.parse, urllib.request
from PIL import Image, ImageFilter, ImageChops

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
ALLIMG = r"C:\hexo\source\uploads\allimg"
LITIMG = r"C:\hexo\source\uploads\litimg"
W, H = 1280, 720


def http_get(url, timeout=15, limit=9 << 20, referer=None):
    req = urllib.request.Request(url)
    req.add_header("User-Agent", UA)
    req.add_header("Accept", "image/avif,image/webp,image/*,*/*;q=0.8")
    if referer:
        req.add_header("Referer", referer)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read(limit + 1)
    if len(data) > limit:
        raise ValueError("too large")
    return data


def bing_meta(query, pages=(0, 35, 70)):
    """返回 [(title, murl, turl)]，带标题，便于筛相关性"""
    out, seen = [], set()
    for first in pages:
        url = ("https://www.bing.com/images/async?q=%s&first=%d&count=35&mkt=zh-CN"
               "&setlang=zh-hans&qft=+filterui:imagesize-large&adlt=off"
               % (urllib.parse.quote(query), first))
        try:
            req = urllib.request.Request(url)
            req.add_header("User-Agent", UA)
            req.add_header("Referer", "https://www.bing.com/images/search")
            h = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
        except Exception:
            continue
        for b in re.findall(r'\bm="(\{.*?\})"', h):
            try:
                m = json.loads(html.unescape(b))
            except Exception:
                continue
            u = (m.get("murl") or "").strip()
            if not u.startswith("http") or u in seen:
                continue
            seen.add(u)
            out.append((m.get("t") or "", u, (m.get("turl") or "").strip()))
    return out


def trim_edges(im, l=0.03, t=0.055, r=0.03, b=0.13):
    """四边各收一点：底部收 13%（水印高发区），上下左右各留少量，再拉回 1280x720。
    比图像修补稳：不会糊出方块，代价是边缘少量内容。"""
    w, h = im.size
    box = (int(w * l), int(h * t), int(w * (1 - r)), int(h * (1 - b)))
    return im.crop(box).resize((W, H), Image.LANCZOS)


WM_BOXES = [(0.60, 0.90, 1.00, 1.00),   # 右下角：CSDN@ / 知乎@ / 站名
            (0.25, 0.93, 0.75, 1.00),   # 底部中间：公众号横幅
            (0.00, 0.90, 0.25, 1.00)]   # 左下角：来源标注


def _wm_mask(im):
    """只在三个“水印高发角”里找“比背景更亮/更暗的细碎小字”"""
    rgb = im.convert("RGB")
    w, h = rgb.size
    bg = rgb.filter(ImageFilter.GaussianBlur(15))
    g1, g2 = rgb.convert("L"), bg.convert("L")
    hi = ImageChops.subtract(g1, g2).point(lambda v: 255 if v > 14 else 0)
    hi = ImageChops.multiply(hi, g1.point(lambda v: 255 if v > 85 else 0))
    lo = ImageChops.subtract(g2, g1).point(lambda v: 255 if v > 14 else 0)
    lo = ImageChops.multiply(lo, g2.point(lambda v: 255 if v > 140 else 0))
    m = ImageChops.lighter(hi, lo)
    zone = Image.new("L", (w, h), 0)
    for x0, y0, x1, y1 in WM_BOXES:
        zone.paste(255, (int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    return ImageChops.multiply(m, zone), bg, rgb


def wm_score(im):
    m, _, _ = _wm_mask(im)
    hist = m.histogram()
    return sum(hist[128:]) / float(im.size[0] * im.size[1])


def remove_watermark(im):
    """角区去水印：命中就在角区按背景回填；返回 (图, 是否做过处理)"""
    m, bg, rgb = _wm_mask(im)
    if not m.getbbox():
        return rgb, 0
    m = m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
    return Image.composite(bg, rgb, m), 1


def norm(data):
    im = Image.open(io.BytesIO(data))
    im.load()
    if im.mode in ("RGBA", "LA", "P"):
        bg = Image.new("RGB", im.size, (255, 255, 255))
        im = im.convert("RGBA")
        bg.paste(im, mask=im.split()[-1])
        im = bg
    else:
        im = im.convert("RGB")
    w, h = im.size
    if w < 620 or h < 340:
        raise ValueError(f"small {w}x{h}")
    r = w / h
    if r < 1.1 or r > 3.4:
        raise ValueError(f"aspect {r:.2f}")
    if r >= 1.5:
        # 横向图：裁成 16:9，裁切位置略偏上（截图标题多在上方）
        if r > 16 / 9:
            nw = int(h * 16 / 9)
            im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else:
            nh = int(w * 9 / 16)
            y = max(0, int((h - nh) * 0.32))
            im = im.crop((0, y, w, y + nh))
        return im.resize((W, H), Image.LANCZOS)

    # 竖图 / 近方形（多为截图、海报）：模糊底 + 完整contain，不切文字
    bg = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(26))
    ov = Image.new("RGB", (W, H), (18, 20, 28))
    bg = Image.blend(bg, ov, 0.45)
    k = min(W / w, H / h)
    nw, nh = int(w * k), int(h * k)
    fg = im.resize((nw, nh), Image.LANCZOS)
    bg.paste(fg, ((W - nw) // 2, (H - nh) // 2))
    return bg



# ---------- 水印处理（纯 PIL：找贴边小字 -> 镜像补 -> 羽化） ----------
def dewatermark(im):
    """只动“贴边的小字号文字条”：底部 18% / 顶部 12% 内、
    高度不超过该区 4 成、宽度不超过画面 72% 的窄条。
    补法：从同宽的上方条带镜像贴过来（比纯色填充更耐看），再轻模糊。"""
    from statistics import median
    rgb = im.convert("RGB")
    w, h = rgb.size
    SW = 480
    sm = rgb.resize((SW, max(1, int(h * SW / w))), Image.LANCZOS)
    sw, sh = sm.size
    px = sm.load()

    def rows_of(y0, y1, thr=16, lo=0.002, hi=0.45):
        out = []
        for y in range(y0, y1):
            vals = [sum(px[x, y]) / 3 for x in range(sw)]
            m = median(vals)
            ink = sum(1 for v in vals if abs(v - m) > thr)
            if lo * sw <= ink <= hi * sw:
                out.append(y)
        return out

    def extent(y0, y1, thr=16):
        xs = []
        for y in range(y0, y1 + 1):
            vals = [sum(px[x, y]) / 3 for x in range(sw)]
            m = median(vals)
            xs += [x for x, v in enumerate(vals) if abs(v - m) > thr]
        return (min(xs), max(xs)) if xs else (0, 0)

    hits = []
    for y0, y1, maxh in ((int(sh * 0.82), sh, 0.42), (0, int(sh * 0.12), 0.55)):
        rows = rows_of(y0, y1)
        marks = [y in rows for y in range(sh)]
        cur = None
        for y in range(y0, y1):
            if marks[y]:
                cur = [y, y] if cur is None else [cur[0], y]
            elif cur and y - cur[1] > 1:
                hits.append(tuple(cur)); cur = None
        if cur:
            hits.append(tuple(cur))

    boxes = []
    for (b0, b1) in hits:
        bh = b1 - b0 + 1
        if bh < 2:
            continue
        x0, x1 = extent(b0, b1)
        if x1 - x0 < 10 or (x1 - x0) > sw * 0.72:
            continue
        k = w / sw
        bx = (max(0, int(x0 * k) - 8), max(0, int(b0 * k) - 6),
              min(w, int(x1 * k) + 10), min(h, int(b1 * k) + 7))
        if bx[3] - bx[1] > h * 0.075:      # 太高，疑似正文，不动
            continue
        boxes.append(bx)

    if not boxes:
        return rgb, 0

    out = rgb.copy()
    for (x0, y0, x1, y1) in boxes:
        bw, bh = x1 - x0, y1 - y0
        src_y1 = max(0, y0 - 4)
        src_y0 = max(0, src_y1 - bh)
        if src_y1 - src_y0 >= 3:
            patch = out.crop((x0, src_y0, x1, src_y1)).transpose(Image.FLIP_TOP_BOTTOM)
            patch = patch.resize((bw, bh), Image.LANCZOS)
        else:
            patch = Image.new("RGB", (bw, bh), out.crop((x0, y1, x1, min(h, y1 + 6))).getpixel((0, 0)))
        out.paste(patch, (x0, y0))
    for (x0, y0, x1, y1) in boxes:
        bx = (max(0, x0 - 4), max(0, y0 - 4), min(w, x1 + 4), min(h, y1 + 4))
        out.paste(out.crop(bx).filter(ImageFilter.GaussianBlur(2.6)), bx)
    return out, len(boxes)


def save(im, kind, dt, seq):
    year, mmdd = dt[:4], dt[4:8]
    d = os.path.join(LITIMG if kind == "litimg" else ALLIMG, year, mmdd)
    os.makedirs(d, exist_ok=True)
    name = f"{dt}{seq:03d}.jpg"
    im.save(os.path.join(d, name), "JPEG", quality=86, optimize=True, progressive=True)
    return f"/uploads/{kind}/{year}/{mmdd}/{name}"


def collect(ev):
    must = [k.lower() for k in ev["must"]]
    need = ev.get("need", 3) + 1
    got, hashes, log = [], set(), []
    for q in ev["queries"]:
        if len(got) >= need:
            break
        metas = bing_meta(q)
        BLACK = ("壁纸", "头像", "表情", "素材", "模板", "logo", "icon", "矢量", "图标",
                 "2017", "2018", "2019", "2020", "2021", "2023", "2024",
                 "教程", "实战", "统计", "客服", "awesome", "ranked", "top 10",
                 "招聘", "面试", "简历", "课程", "培训")
        mh = ev.get("minhits", 1)
        hit = []
        for m in metas:
            t = m[0].lower()
            if any(b in m[0] for b in BLACK):
                continue
            if sum(1 for k in must if k in t) >= mh:
                hit.append(m)
        log.append(f"[q] {q}: {len(metas)} 条, 命中 {len(hit)}")
        for title, u, tu in hit:
            if len(got) >= need:
                break
            for cand in (u, tu):
                if not cand:
                    continue
                try:
                    data = http_get(cand, referer="https://cn.bing.com/")
                    h = hashlib.md5(data).hexdigest()
                    if h in hashes:
                        break
                    im = norm(data)
                    im, _wm = remove_watermark(im)
                except Exception as e:
                    log.append(f"  miss {cand[:70]} :: {e}")
                    continue
                hashes.add(h)
                try:
                    _w, _hh = Image.open(io.BytesIO(data)).size
                    _ratio = _w / max(1, _hh)
                except Exception:
                    _ratio = 1.6
                got.append((im, title, _ratio))
                log.append(f"  ok {im.size} wm={_wm} {title[:46]}")
                break
    return got, log


def main(cfg_path):
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    mapping = {}
    for ev in cfg:
        dt = ev["dt"]
        imgs, log = collect(ev)
        NEWS = ("事故", "删库", "失控", "惨剧", "泄露", "宕机", "漏洞", "攻击",
                "崩溃", "崩了", "背刺", "认罪", "致歉", "被封", "瘫痪", "裸奔", "反转")
        def score(it):
            t, r = it[1], it[2]
            sc = 3 if any(k in t for k in NEWS) else 0
            if any(k in t for k in ("教程", "指南", "实战", "入门", "配置")):
                sc -= 2
            if 1.5 <= r <= 2.3:
                sc += 1
            return sc
        if len(imgs) > 1:
            best = max(range(len(imgs)), key=lambda i: score(imgs[i]))
            imgs = [imgs[best]] + [it for i, it in enumerate(imgs) if i != best]
        paths, titles = [], []
        for i, (im, title, _r) in enumerate(imgs):
            seq = 1 if i == 0 else i + 1
            paths.append(save(im, "litimg" if i == 0 else "allimg", dt, seq))
            titles.append(title)
        mapping[ev["id"]] = {"title": ev["title"], "paths": paths,
                            "srcs": titles, "log": log}
        print(f'[{ev["id"]}] {ev["title"]}: {len(paths)} 张')
        for p, t in zip(paths, titles):
            print("   ", p, "|", t[:50])
    json.dump(mapping, open(r"C:\hexo\tools\_imgmap.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main(sys.argv[1])
