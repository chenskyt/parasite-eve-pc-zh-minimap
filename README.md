# 《寄生前夜》PC 版 — 全房间小地图与 QoL 增强 Mod（支持中文 / 英文）
# Parasite Eve PC — Full-Room Minimap & QoL Mod (English / 中文)

[![Upstream](https://img.shields.io/badge/Upstream-parasite--eve--pc%20v0.18.1-blue)](https://github.com/khasinski/parasite-eve-pc)
[![Release](https://img.shields.io/github/v/release/chenskyt/parasite-eve-pc-zh-minimap?label=Download)](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest)
[![Language](https://img.shields.io/badge/Language-简体中文%20%2F%20English-green)]()

> **下载 / Download:** [Releases 下载 Win64 成品包](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest) · [简体中文](#-简体中文) · [English](#-english)

### 实机截图 / Screenshots

| 标准尺寸（M043 第17警署） | 放大模式（全房俯视） |
| :---: | :---: |
| ![小地图标准尺寸](assets/minimap-normal.jpg) | ![小地图放大模式](assets/minimap-large.jpg) |
| **存档电话与未访问出口（M195 自然博物馆）** | **宝箱标点与未拾取计数（M334 歌剧院下水道）** |
| ![自然博物馆存档电话与未访问出口](assets/minimap-museum-phone.jpg) | ![歌剧院下水道宝箱标点与未拾取计数](assets/minimap-chest.jpg) |

**树后遮挡宝箱、存档电话与未拾取计数（M059 中心公园）**

![中心公园遮挡宝箱与存档电话小地图](assets/minimap-park-hidden.jpg)

---

## 🇨🇳 简体中文

基于 [khasinski/parasite-eve-pc](https://github.com/khasinski/parasite-eve-pc)（`v0.18.1`）制作的简体中文汉化与全房间小地图增强版。

> 目前只做了初步的简单汉化与功能完善工作，**尚未通关，仅实机游玩了第一章**。遇到任何 Bug 或问题欢迎在 [Issues](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/issues) 留言。

### 功能简介

1. **三层简体中文汉化**（互不冲突、不污染原版 8-bit 文本框缓冲）
   - **PC 外层菜单全汉化（`lang/menu_zh.tsv`）**：覆盖 `Esc` 画质/按键/背景包设置、首次向导、存档导入弹窗，以及 `F1` 模组总控与全部内置 Mod 面板（**1,194 条**，免编译随时可改，默认使用微软雅黑高清字体）。
   - **游戏内原生 Mod 面板与大地图文本（`patch_pelang_mod_ui.py`）**：可一键向基础 `.pelang` 注入 **702 条 `mod/ui/` 词条**（改装效果库、怪物图录全部 49 种怪与 107 条掉落/偷盗、**威恩工室全套界面**：补给换取/重造/服装/增格许可/装备改名/EX 继承登记与保管库等）以及原社区包遗漏的 **纽约大地图 10 处抵达地名与 4 页开场/结局旁白**（`bank/fc4679c2` + `dlg/MAP/001..014`）；补齐 **51 个**缺失汉字，全部严格对齐原版 `11×11` 基线与完整 `(+1,+1)` 阴影（17 个高频字逐像素手绘精修）。
   - **存档电话彩蛋意译（`userdata/pe_calls/lang/zh-Hans/pe1/`）**：覆盖全部 **57 通电话、321 句对话**（6 天主线、日常闲聊与联动彩蛋），人名/地名对齐经典汉化版。

2. **全房间 Walkmesh 实时俯视小地图**
   - 直接读取房间实时 3D 行走面（平面/斜坡双模式）投影到右上角 1:1 高清 HUD，随实时镜头矩阵平滑旋转，带北向罗盘与阿雅金色朝向箭头。
   - 手柄 **`R3`** / 键盘 **`M`** 循环切换「**标准尺寸 → 放大模式 → 隐藏**」（菜单、对话、战斗自动屏蔽；唐人街下水道与克莱斯勒大厦保留官方楼层小地图）。
   - **全自动房间脚本解析**：标注普通门、纽约大地图出口（`M0000`）、隐藏/暗门入口（含 `M016` 裂墙）与 **24 处存档电话**（绿色电话徽章）；随存档记录已访问房间，高亮未访问出口。
   - **宝箱 / 隐藏道具 / 钥匙 / 机关实时追踪**：双盘核验 **215 个标点**覆盖 **113 个主线含道具房间**（154 宝箱 + 45 隐藏道具/遮挡宝箱 + 16 钥匙/保险丝/门禁卡），拿完自动消点；新增 **6 处房内机关触发宝箱/隐藏道具**的脉冲紫金齿轮标（`M016` / `M064` / `M097` / `M126` / `M203` / `M334`），左下角进度胶囊精确区分「未拾取 / 待触发 / 待解锁 / 已全清」。

3. **其他实用优化与修复**
   - **智能互动判定范围辅助**：仅在按确认键当帧生效，精确命中绝对优先 + 单最近目标放宽，不误触自动门/相邻柜子/战斗碰撞；`F1 → 移动与操作 → 互动判定范围` 4 档可调（默认 `+90`）。
   - **2K 怪物图录 / 换装 3D 预览防闪烁修复**：改用独立预乘透明 HUD 预览层，16:9 宽屏居中无黑底方块，彻底消除双缓冲与补帧闪烁。

### 安装方法（解压即用）
1. 前往 [Releases](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest) 下载中文整合包 `parasite-eve-pc-minimap-v0.18.1-zh2-win64.zip`（纯英文玩家请下载 `parasite-eve-pc-minimap-v0.18.1-en-win64.zip`）。
2. 备份原本的 `parasite-eve-pc.exe`，将压缩包解压覆盖到游戏目录即可（游戏本身无硬编码路径，放任何盘都能跑）。
3. 自备美版双光盘与社区基础包 `Parasite-Eve-Chinese-Simplified.pelang`（[GameBanana #752330](https://gamebanana.com/mods/752330)）放到 `lang/`，再运行一次 `python lang\tools\patch_pelang_mod_ui.py --apply`（默认自动定位当前游戏目录，也可传 `--game-dir <路径>` 或设置 `PE_GAME_DIR`），补全原生 Mod 界面、图录、威恩工室、大地图旁白与 51 个精修字形。

> 常用快捷键：`Esc` 画质与按键设置 · `F1` 模组总控 · `R3` / `M` 切换小地图 · `F10` / `F11` / `F12` 即时存档/读档/切换槽位。
>
> **英文模式**：小地图区域名与状态角标已改为英文基准并经 `lang/menu_zh.tsv` 映射。保留该文件即全中文；直接下载 `en` 包或删除 `lang/menu_zh.tsv`（且不放 `.pelang`），即可得到纯英文界面与小地图。

### 声明与致谢
- 不含游戏 ROM、存档与第三方基础 `.pelang`；仓库保留 `patches/` 源码补丁作透明核验参考，Releases 提供免编译 Win64 成品包（附 `SHA256SUMS.txt`）。如上游作者有异议将随时撤下二进制附件。
- 上游项目：[khasinski/parasite-eve-pc](https://github.com/khasinski/parasite-eve-pc)；基础剧情汉化：施珂昱 (2000)、wiiiii (2011) 及 [GameBanana](https://gamebanana.com/mods/752330) 社区 `.pelang` 包。

---

## 🇺🇸 English

Full-room Walkmesh minimap, QoL fixes, and optional Simplified Chinese localization based on [khasinski/parasite-eve-pc](https://github.com/khasinski/parasite-eve-pc) (`v0.18.1`).

**Full English support out of the box** via the `en` release package — all menus, minimap area labels, pickup badges, and save-phone calls run in pure English with zero CJK font requirement. Simplified Chinese localization is completely optional.

> **Note:** Only Chapter 1 / Day 1 has been playtested so far. Please report any bugs or issues in [Issues](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/issues).

### Features

1. **Real-Time Full-Room Walkmesh Minimap**
   - Top-right 1:1 physical-pixel HUD minimap projected from live 3D walkmesh triangles, rotating smoothly with the camera matrix, with north compass and player arrow.
   - Toggle **Normal → Large → Hidden** with **`R3`** / **`M`** (auto-suppressed in menus, dialogues, and battles; Chinatown Sewers & Chrysler Building keep the official minimap).
   - **Automatic Room Script Parser**: Marks standard doors, NYC world-map exits (`M0000`), hidden entrances (`M016`, etc.), and **24/24 save phones** (green badge), with persistent visited-room highlights.
   - **Collectible & Mechanism Tracking**: **215 verified markers** across **113 main-story rooms** (154 chests + 45 hidden pickups + 16 keys/fuses/keycards), live actor checks, **6 pulsing mechanism markers** (`M016` / `M064` / `M097` / `M126` / `M203` / `M334`), and an accurate room completion badge (`Left: N`, `Trigger: N`, `Locked: N`, `All clear`).
   - **Optimized Rendering**: Cached static base layer and corner badge keep moving smooth with full 60fps pulse rings.

2. **QoL & Fixes**
   - **Smart Interact-Range Assist**: Active only on the confirm press frame with exact-hit priority and single-nearest-target fallback (4 presets in `F1`, default `+90`).
   - **2K Bestiary / Wardrobe 3D Preview Fix**: Moves previews onto a dedicated premultiplied-alpha HUD overlay with proper 16:9 aspect centering and zero flicker.

3. **Three-Layer Simplified Chinese Localization *(Optional)*** (isolated from PS1 8-bit buffers)
   - **PC Overlay Menus (`lang/menu_zh.tsv`)**: Translates `Esc` settings, wizards, all `F1` mod panels, and minimap labels/badges (**1,194 entries**, hot-editable, Microsoft YaHei CJK fallback).
   - **Native In-Game Mod UI & City Map (`patch_pelang_mod_ui.py`)**: Injects **702 `mod/ui/` entries** (Mod Catalog, full Bestiary with 49 creatures & 107 drop/steal combos, full **Wayne's Workshop** UI) plus the missing **NYC City Map bank (`bank/fc4679c2` + `dlg/MAP/001..014`: 10 arrival titles & 4 narration pages)** and **51 missing Hanzi glyphs** strictly aligned to the original `11×11` ink bounds with full `(+1,+1)` drop shadow (17 hand-polished).
   - **Save-Phone Easter Eggs (`userdata/pe_calls/lang/zh-Hans/pe1/`)**: All **57 calls / 321 lines** translated with exact `english = <fp8>` fingerprints (loaded only when using a `zh-Hans` `.pelang`).

### Quick Install
1. Download from [Releases](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest): `parasite-eve-pc-minimap-v0.18.1-en-win64.zip` (pure English) or `parasite-eve-pc-minimap-v0.18.1-zh2-win64.zip` (Chinese/bilingual).
2. Back up your original `parasite-eve-pc.exe` and extract the archive into your game folder (relative paths—works in any folder).
3. *(Optional, Chinese only)* Supply your own USA Disc 1 & 2 and base `Parasite-Eve-Chinese-Simplified.pelang` ([GameBanana #752330](https://gamebanana.com/mods/752330)) in `lang/`, then run `python lang\tools\patch_pelang_mod_ui.py --apply` once (auto-detects the game folder; also accepts `--game-dir <path>` or `PE_GAME_DIR`).

> Controls: `Esc` Settings · `F1` Mods · `R3` / `M` Minimap · `F10` / `F11` / `F12` Quick save / load / cycle slot.
>
> **English Mode**: Both `parasite-eve-pc-minimap-v0.18.1-en-win64.zip` and the latest source patches use English base strings for all minimap area labels and pickup badges. Omit `lang/menu_zh.tsv` and `.pelang` for a pure English experience — keep them for Chinese.

### Notes & Credits
- Contains **no** ROMs, saves, or third-party base `.pelang`. Source patches remain in `patches/` for transparency; `SHA256SUMS.txt` is attached to the Release. Binary asset will be removed promptly if upstream objects.
- Credits: [khasinski/parasite-eve-pc](https://github.com/khasinski/parasite-eve-pc), 施珂昱 (2000), wiiiii (2011), and the [GameBanana](https://gamebanana.com/mods/752330) `.pelang` pack.
