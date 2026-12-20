#!/usr/bin/env python3
"""打包前自检：分类按钮/页脚一致/内部词/计数/文件存在。任何一项不过退出码 1。"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
d = json.load(open("wallpapers.json"))
W, S = d["wallpapers"], d["series"]
index = open("index.html").read()
errs = []
# 1) 数据里的分类，首页必须有按钮
cats = sorted(set(w["category"] for w in W))
for c in cats:
    if f'data-f="{c}"' not in index: errs.append(f"分类「{c}」首页无筛选按钮")
# 1b) 深链 ?category= 的 JS 白名单也必须含每个分类（漏加则深链筛选静默失效）
_m = re.search(r"pCat && \[([^\]]+)\]\.includes\(pCat\)", index)
if not _m:
    errs.append("首页 JS 找不到 pCat 分类白名单")
else:
    for c in cats:
        if f"'{c}'" not in _m.group(1): errs.append(f"分类「{c}」不在首页 JS pCat 白名单，深链 ?category={c} 会失效")
# 2) 页脚全站一致（抽查代表页）
def foot(p):
    m = re.search(r"<footer>.*?</footer>", open(p).read(), re.S)
    return m.group(0).replace('href="pages/', 'href="').replace('<a href="/feed.xml">RSS 订阅</a>', '') if m else None
base = foot("index.html")
for p in ["pages/about.html", "pages/guide.html", "pages/terms.html", "pages/privacy.html",
          "pages/changelog.html", "404.html", f"pages/{W[-1]['id']}.html", f"pages/series-{S[-1]['id']}.html"]:
    if foot(p) != base: errs.append(f"页脚不一致: {p}")
# 2a) 手机版题签不得继承桌面竖排的 min-height:340px（2026-12-18 用户截图：首屏大空白）
if "min-height:0;border-right:0" not in index: errs.append("手机版 .tiqian 未重置 min-height，首屏会出现大空白")
# 2b) 共享样式：全站引 site.css 且不许再内联 footer 规则
import glob
for p in ["index.html", "404.html"] + glob.glob("pages/*.html"):
    h = open(p).read()
    if "/assets/site.css" not in h: errs.append(f"未引共享样式: {p}")
    for sel in ("footer{", "footer a{", ".topbar{", "a.brand{", ".eyebrow{", ".masthead", "mh-eyebrow", "mh-brand", "home-top", "home-nav", "border-radius:999px"):
        if sel in h: errs.append(f"仍内联共享样式 {sel}: {p}")
# 3) 访客文案内部词扫描
JARGON = ["提示词", "测试作", "试作", "pack", "seed", "种子", "cell", "Colab", "wpush", "入库"]
for s in S:
    for j in JARGON:
        if j in (s.get("desc") or ""): errs.append(f"系列 {s['id']} desc 含内部词「{j}」")
for w in W:
    for j in ["提示词", "测试作", "试作"]:
        if j in w["title"] or j in (w.get("caption") or ""): errs.append(f"{w['id']} 标题/说明含内部词「{j}」")
for e in d.get("extras", []):
    for j in ["测试", "试作", "产品图"]:
        if j in e["title"]: errs.append(f"{e['id']} 标题含内部词「{j}」")
# 4) 计数一致
sm = open("sitemap.xml").read().count("<loc>")
if sm != len(W) + len(S) + 6: errs.append(f"sitemap {sm} != 图{len(W)}+系列{len(S)}+6")
fd = open("feed.xml").read().count("<item>")
if fd != len(W): errs.append(f"feed {fd} != {len(W)}")
if sum(1 for w in W if "story" in w) != len(W): errs.append("有图缺故事")
# 5) 文件存在
for w in W:
    for k in ("file", "small_file", "thumb_file"):
        if not w.get(k) or not os.path.exists(w[k]): errs.append(f"{w['id']} 缺文件 {w.get(k)}")
    if w.get("thumb_width", 9999) > 720: errs.append(f"{w['id']} 缩略图过宽 {w.get('thumb_width')}")
for e in d.get("extras", []):
    if not e.get("thumb_file") or not os.path.exists(e["thumb_file"]):
        errs.append(f"{e['id']} 缺缩略图 {e.get('thumb_file')}")
    if not os.path.exists(f"pages/{w['id']}.html"): errs.append(f"{w['id']} 缺详情页")
for f in ["googlef4aa49b902f6ff0d.html", "robots.txt", "favicon.svg", "fonts/fonts.css"]:
    if not os.path.exists(f): errs.append(f"缺 {f}")
# 5b) 生成模型与参数必须一致（API 换图后 gen 残留 SDXL 是 2026-12-16 实测坑）
for w in W:
    if "GPT" in (w.get("model") or "") and "SDXL" in (w.get("gen") or ""):
        errs.append(f"{w['id']} 模型是 GPT Image 但 gen 残留 SDXL: {w['gen']}")
    if (w.get("gen") or "") == "api":
        errs.append(f"{w['id']} gen 是占位词 api")
# 5c) 页脚授权口径与条款模型说明不得过期（2026-12-18：页脚曾与 CC BY 矛盾）
for p in ["index.html", "404.html", "pages/terms.html", "pages/guide.html", "pages/privacy.html"]:
    h = open(p).read()
    if "仅供个人" in h: errs.append(f"{p} 仍写仅供个人，与 CC BY 4.0 授权矛盾")
    if "CC BY 4.0" not in h: errs.append(f"{p} 页脚缺 CC BY 4.0 口径")
    if "<div>©" in h: errs.append(f"{p} 页脚 © 又独占一行")
if "Stable Diffusion XL + Real-ESRGAN 超分，或内置生图工具" in open("pages/terms.html").read():
    errs.append("条款页生成模型说明过期（全站已是 API 图）")
for p in ["index.html", "pages/guide.html", "pages/terms.html", "pages/privacy.html"]:
    for m in re.finditer(r'property="og:image" content="https://images\.anemy\.org/([^"]+)"', open(p).read()):
        if not os.path.exists(m.group(1)): errs.append(f"{p} og:image 指向不存在文件 {m.group(1)}")
# 6) 重复标题/id/文件、坏链、JSON-LD、alt
import collections, glob as _g
for k in ("id", "title", "file"):
    for v, n in collections.Counter(w[k] for w in W).items():
        if n > 1: errs.append(f"重复{k}: {v} x{n}")
for p in ["index.html", "404.html"] + _g.glob("pages/*.html"):
    h = open(p).read()
    for href in re.findall(r'href="([^"#]+)"', h):
        if href.startswith(("http", "mailto:", "?", "/feed")) or "${" in href: continue
        t = href[1:].split("?")[0] if href.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(p), href.split("?")[0]))
        if t and not os.path.exists(t): errs.append(f"{p} 坏链 {href}")
    for m in re.finditer(r'application/ld\+json">(.*?)</script>', h, re.S):
        try: json.loads(m.group(1))
        except Exception: errs.append(f"{p} JSON-LD 不合法")
# 7) 字体子集字形覆盖：站内文字用到的字必须都在子集里，否则标题会混排系统字体
try:
    from fontTools.ttLib import TTFont
    _chars = set()
    for w in W:
        _chars.update(w["title"] + (w.get("caption") or "") + (w.get("story") or ""))
    for s in S:
        _chars.update((s.get("name") or "") + (s.get("desc") or ""))
    for _f in sorted(glob.glob("fonts/*.woff2")):
        _cmap = TTFont(_f).getBestCmap()
        _miss = sorted(c for c in _chars if ord(c) > 127 and ord(c) not in _cmap)
        if _miss:
            errs.append(f"字体子集缺字 {_f}: {len(_miss)} 个（{''.join(_miss[:20])}…），跑 tools/subset-fonts.py 补字")
except ImportError:
    errs.append("fontTools 未装，无法核字体子集字形覆盖")
# 8) 图片色彩完整性：超分偶发通道损坏（整图泛红、G/B 近零），入库前必须拦
try:
    from PIL import Image as _Im
    for w in W:
        _p = w.get("thumb_file") or w["file"]
        if not os.path.exists(_p):
            continue
        _im = _Im.open(_p).convert("RGB").resize((40, 40))
        _px = list(_im.getdata())
        _avg = [sum(c[i] for c in _px) / len(_px) for i in range(3)]
        if max(_avg) > 200 and sorted(_avg)[1] < 25:
            errs.append(f"{w['id']} {w['title']} 疑似通道损坏（平均色 {_avg}），重跑超分")
except ImportError:
    errs.append("PIL 未装，无法核图片色彩完整性")
if errs:
    print("自检未过 %d 项:" % len(errs)); [print(" -", e) for e in errs]; sys.exit(1)
print(f"自检通过：{len(W)} 张 / {len(S)} 系列 / 分类 {len(cats)} 个 / sitemap {sm} / feed {fd}")
