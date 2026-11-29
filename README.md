# 使徒行传深读-20261129-v4.1.0-GROKstudy

> **主题**：《使徒行传》作为初代教会历史的深度解读 · 欧陆改革宗正统（三项联合信条 + 三大公信经）· 圣经神学与圣约神学
> **时间**：2026-11-29（台北时间）　**版本**：v4.1.0　**标识**：使徒行传深读-20261129-v4.1.0-GROKstudy

## 🔗 当前版本链接（v4.1.0）

| 平台 | 链接 |
|---|---|
| GitHub Pages | https://07-je-grok-love-personal-20260928.github.io/Acts-GROKstudy/ |
| Surge | https://acts-20261129-v4-1-grokstudy.surge.sh |
| Netlify | https://acts-20261129-v4-1-grokstudy.netlify.app |
| 源代码仓库 | https://github.com/07-Je-Grok-Love-Personal-20260928/Acts-GROKstudy |
| 本版发布 | https://github.com/07-Je-Grok-Love-Personal-20260928/Acts-GROKstudy/releases/tag/v4.1.0-20261129 |

先前版本的标签、Release 与独立镜像均保留，可随时恢复：

- v4.0.0（2026-11-29）标签 `v4.0.0-20261129` · [surge v4](https://acts-20261129-v4-grokstudy.surge.sh) · [Netlify v4](https://acts-20261129-v4-grokstudy.netlify.app) · [Release v4](https://github.com/07-Je-Grok-Love-Personal-20260928/Acts-GROKstudy/releases/tag/v4.0.0-20261129)
- v3.1.0（2026-11-14）标签 `v3.1.0-20261114` · [surge v3.1](https://acts-20261114-v3-1-grokstudy.surge.sh) · [Netlify v3.1](https://acts-20261114-v3-1-grokstudy.netlify.app) · [Release v3.1](https://github.com/07-Je-Grok-Love-Personal-20260928/Acts-GROKstudy/releases/tag/v3.1.0-20261114)
- v3.0.0（2026-11-14）标签 `v3.0.0-20261114` · [surge v3](https://acts-20261114-v3-grokstudy.surge.sh) · [Netlify v3](https://acts-20261114-v3-grokstudy.netlify.app) · [Release v3](https://github.com/07-Je-Grok-Love-Personal-20260928/Acts-GROKstudy/releases/tag/v3.0.0-20261114)
- v2.0.0（2026-11-14）标签 `v2.0.0-20261114` · [surge v2](https://acts-20261114-v2-grokstudy.surge.sh) · [Netlify v2](https://acts-20261114-v2-grokstudy.netlify.app) · [Release v2](https://github.com/07-Je-Grok-Love-Personal-20260928/Acts-GROKstudy/releases/tag/v2.0.0-20261114)
- v1.0.0（2026-10-31）标签 `v1.0.0-20261031` · [surge v1](https://acts-20261031-v1-grokstudy.surge.sh) · [Netlify v1](https://acts-20261031-v1-grokstudy.netlify.app) · [Release v1](https://github.com/07-Je-Grok-Love-Personal-20260928/Acts-GROKstudy/releases/tag/v1.0.0-20261031)

GitHub Pages 始终指向当前 `main`（现为 v4.1.0）。

## 📚 内容（14 页）

沿用 v4.0.0 的十四页结构（含「主线·专题」）、54 幅地图、10 个动画模块，以及可点击的和合本修订版（RCUV 2010）经文弹出。v4.1.0 按站内阅读偏好逐项核对并补齐界面与用字，不改动信条逐字引文与已打包的经文。

### v4.1.0 相对 v4.0.0

- 问答以 **Q / A 徽章**显示（CSS，不改 CCI 原文）。
- 目录一级序号改为「一、二、三」（与正文层级对应）；选中部分细目仍置顶，其余收至一级。
- 章节分段标题完整换行，不再用省略号截断。
- 导航统一为「撒马利亚」（与正文用字一致）；RCUV 经文本身按信望爱站原文保留「撒玛利亚」。
- 正文仅见的繁体/异体「拋」改为「抛」。
- 默认暗色更接近 X／Twitter，浅色主题更接近 Facebook 浅底，仍保持护眼对比。
- 顶栏页面菜单按钮补上 tooltip；四套主题仍只通过右下角两点启动器切换。

## ✅ 校验（v4.1.0，2026-11-29）

- CCI 引文 78 块 / 120 段，与 ccifellowship.org 现场及本地 JSON 逐字比对：120/120 通过。信经 3/3，威斯敏斯特 7/7。正文引号片段未匹配 0 处。
- 经文弹出统计与 v4.0.0 相同：1615 处链接（722 个不重复范围）；2 处未包裹（历史页地图图例按钮内的跨章行程）；RCUV 不含徒 8:37、徒 15:34，已标明、未用 1919 和合本填补。
- `tools/qa.py`：14 页 × 6 种宽度（390×844、844×390、768、1024×768、1440、1920），含目录、经文弹出、动画、地图源，以及四套主题切换与对比度／溢出检查：**84/84** 通过。

## ⚡ 性能（同机、同脚本：每帧滚动 48px，最长 3.5 秒；jank = 帧间隔 >24ms）

4x 为 Chrome `Emulation.setCPUThrottlingRate=4`。v4.1 测量时同机仍有其他项目的 Playwright 任务。

| 场景 | 页面 | 项目 | v3.1.0 | v4.0.0 | v4.1.0 |
|---|---|---|---:|---:|---:|
| 桌面 1x | 首页 | 滚动帧率 / 卡顿帧 | 60.5 / 0 | 60.6 / 0 | 60.6 / 0 |
| 桌面 1x | 时间·地图 | 滚动帧率 / 卡顿帧 | 60.0 / 0 | 59.9 / 0 | 60.2 / 0 |
| 桌面 1x | 往罗马 | 滚动帧率 / 卡顿帧 | 60.2 / 0 | 58.4 / 6 | 60.2 / 0 |
| 桌面 4x CPU | 首页 | 滚动帧率 / 卡顿帧 | 60.8 / 0 | 54.2 / 9 | 59.1 / 1 |
| 桌面 4x CPU | 时间·地图 | 滚动帧率 / 卡顿帧 | 59.4 / 2 | 52.8 / 21 | 57.6 / 8 |
| 桌面 4x CPU | 往罗马 | 滚动帧率 / 卡顿帧 | 59.2 / 4 | 54.8 / 11 | 55.8 / 12 |
| 手机 1x | 首页 / 时间·地图 / 往罗马 | 滚动帧率 / 卡顿帧 | ~60 / 0–1 | ~60 / 0 | 60.1–60.3 / 0 |
| 手机 4x CPU | 首页 | 滚动帧率 / 卡顿帧 | 60.3 / 0 | 54.8 / 12 | 60.1 / 0 |
| 手机 4x CPU | 时间·地图 | 滚动帧率 / 卡顿帧 | 60.0 / 1 | 52.9 / 22 | 59.3 / 2 |
| 手机 4x CPU | 往罗马 | 滚动帧率 / 卡顿帧 | 58.5 / 2 | 54.7 / 5 | 58.0 / 2 |
| Lighthouse 往罗马（mobile 4x，v4.0） | | Performance / TBT / LCP | 0.88 / 240ms / 2.9s | 0.92 / 118ms / 3.0s | （同 v4.0 架构，1x 往罗马卡顿已回到 v3.1 水平） |

