<div align="center">

# AI 壁纸库

**489 张 AI 手机与桌面壁纸，26 个系列，免费下载。**

纯静态站，没有服务器、不用构建，托管在 Cloudflare Pages。

[![License: MIT](https://img.shields.io/badge/license-MIT-144a8a)](LICENSE) ![Static site](https://img.shields.io/badge/site-static_HTML-144a8a) ![Cloudflare Pages](https://img.shields.io/badge/hosting-Cloudflare_Pages-f38020) ![PWA](https://img.shields.io/badge/PWA-installable-5a0fc8)

[English](README.md) · [简体中文](README.zh-CN.md)

</div>

---

线上站 [images.anemy.org](https://images.anemy.org)，每周上新，最近一批 2026-12-18。
More from Ecoik: [ecoik.com](https://ecoik.com) · [到手计算器与工具拆解](https://tools.ecoik.com)

## 不用部署直接用

打开 [images.anemy.org](https://images.anemy.org)，选手机或桌面，按系列、分类、标签筛，下载原图或省流量版。不用注册，没有水印。

- 手机壁纸 397 张，竖版，原图最高 1440×3120
- 桌面壁纸 92 张，横版 4K
- 系列有山水之间、四季、青花、敦煌、山海经神兽等共 26 个

## 怎么跑

一个 JSON 驱动全站。`wallpapers.json` 存站名、系列列表和每张壁纸的记录，首页在浏览器里读它渲染筛选、搜索和卡片。Python 脚本生成每张壁纸的详情页、系列合集页、`sitemap.xml` 和 RSS。

```mermaid
flowchart LR
  A[新图 PNG + metadata.json] --> B[tools/add-batch.py]
  B --> C[WebP 原图 + 省流量版]
  B --> D[wallpapers.json]
  B --> E[详情页、系列页、sitemap、feed]
  C --> F[Cloudflare Pages]
  D --> F
  E --> F
```

## 功能

| 功能 | 说明 |
|---|---|
| 筛选 | 设备（手机/桌面）、系列、分类、标签、文字搜索可叠加，状态同步到 URL |
| 本周上新 | 首页横幅展示最新系列，封面取该系列最新一张 |
| 今日壁纸 | 按日期轮换，每天固定一张 |
| 收藏 | 点星标收藏，只存在浏览器 localStorage |
| 两种下载 | 原图，加省流量版（手机 1080 宽，桌面 1920 宽） |
| 详情页 | 每张壁纸有独立页面，含尺寸，有记录的还含生成模型和参数 |
| PWA | 可安装，有图标和 manifest，没有 service worker |
| RSS | `feed.xml` 含全部壁纸，附件为原图 |

## 命令

| 命令 | 谁用 | 做什么 |
|---|---|---|
| `python3 tools/add-batch.py incoming/ --dry-run` | 维护者 | 预览新批次：系列、编号、标题 |
| `python3 tools/add-batch.py incoming/` | 维护者 | 正式入库：转 WebP、出省流量版、追加 `wallpapers.json`、重建全部页面 |
| `python3 tools/add-batch.py --rebuild` | 维护者 | 改完文案后重建详情页、系列页、sitemap 和 feed |
| `python3 tools/check-site.py` | 维护者 | 打包前自检：筛选、页脚、计数、文件存在 |
| `python3 -m http.server --directory .` | 任何人 | 本地预览（首页要 fetch `wallpapers.json`，双击 `file://` 打不开） |

一个批次是一个文件夹：PNG 原图加 `metadata.json`，逐张写标题、分类、季节和文案，需要时外层包一个新系列定义。桌面批次给系列和每条记录加 `"kind": "desktop"`。

## 自己部署一份

任何静态托管都行，线上站用 Cloudflare Pages 连这个仓库。

1. Fork 或克隆本仓库。注意仓库约 760 MB，壁纸图都在仓里。
2. Cloudflare 面板 → Workers & Pages → Create → Pages → Connect to Git，选这个仓库。
3. Framework preset 选 None，Build command 留空，Output directory 留空，根目录就是站点。
4. 绑自己的域名，改 `wallpapers.json` 里 `site.base_url`，再跑 `python3 tools/add-batch.py --rebuild`。

## 已知边界

- 收藏只存在一台设备的浏览器里，没有账号、不同步。
- 搜索在浏览器里对标题、标签、分类过滤，没有服务端搜索。
- 生成模型和参数有记录才显示，早期批次只写了用的内置工具。
- 仓库带全部图片，克隆很重，没有用 Git LFS。

## 常见问题

**收费吗？** 不收。浏览和下载都免费，不用注册。

**数据存哪？** 收藏不出你的设备，站点本身是静态文件。

**和壁纸 App 比差在哪？** 不用装 App，画廊里没有广告，每张图有可分享的固定页面。代价是没有个性化推荐，只有本地收藏。

**能商用吗？** 先问一下，联系方式见下面反馈。

## 反馈

提 [issue](https://github.com/ecoik/ai-wallpaper/issues) 或写 hello@ecoik.com，工作日 48 小时内回复。

## 协议

代码 [MIT](LICENSE)。壁纸图片不在 MIT 范围内：可从站点下载自用，商用或再分发前先问。
