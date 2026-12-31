# 《寄生前夜》PC 版 — 汉化与小地图增强 Mod
# Parasite Eve PC — Simplified Chinese & Minimap Mod

[![Upstream](https://img.shields.io/badge/Upstream-parasite--eve--pc%20v0.18.1-blue)](https://github.com/khasinski/parasite-eve-pc)
[![Release](https://img.shields.io/github/v/release/chenskyt/parasite-eve-pc-zh-minimap?label=Download)](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest)
[![Language](https://img.shields.io/badge/Language-简体中文%20%2F%20English-green)]()

> **下载 / Download:** [Releases 下载 Win64 成品包](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest) · [简体中文](#-简体中文) · [English](#-english)

---

## 🇨🇳 简体中文

基于 [khasinski/parasite-eve-pc](https://github.com/khasinski/parasite-eve-pc)（`v0.18.1`）制作的简体中文汉化与全房间小地图增强版。

> 目前只做了初步的简单汉化与功能完善工作，**尚未通关，仅实机游玩了第一章**。遇到任何 Bug 或问题欢迎在 [Issues](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/issues) 留言。

### 主要功能
- **中文菜单与界面**：汉化 `Esc` / `F1` 全部菜单（`lang/menu_zh.tsv`，默认微软雅黑）、威恩工室全套界面、怪物图录、存档电话彩蛋（57 通）以及纽约大地图抵达地名与开场/结局旁白；补齐 51 个缺失汉字并统一对齐原版 `11×11` 基线与阴影。
- **全房间 Walkmesh 实时小地图**：右上角 1:1 高清俯视小地图，随镜头旋转，手柄 `R3` / 键盘 `M` 切换大小或隐藏；自动标注门、隐藏入口、存档电话、宝箱/隐藏道具/机关标点与房间收集计数（唐人街下水道与克莱斯勒大厦保留官方地图）。
- **其他优化**：智能互动判定范围辅助（默认 `+90`，`F1` 可调）、修复 2K 下怪物图录/换装 3D 预览透明闪烁。

### 安装方法（解压即用）
1. 前往 [Releases](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest) 下载 `parasite-eve-pc-zh-minimap-v0.18.1-zh1-win64.zip`。
2. 备份原本的 `parasite-eve-pc.exe`，将压缩包解压覆盖到游戏目录即可（游戏本身无硬编码路径，放任何盘都能跑）。
3. 自备美版双光盘与社区基础包 `Parasite-Eve-Chinese-Simplified.pelang`（[GameBanana #752330](https://gamebanana.com/mods/752330)）放到 `lang/`，再运行一次 `python lang\tools\patch_pelang_mod_ui.py --apply`（如游戏不在 `D:\ParasiteEve`，改一下脚本顶部路径即可），补全原生 Mod 界面、图录、威恩工室、大地图旁白与 51 个精修字形。

### 声明与致谢
- 不含游戏 ROM、存档与第三方基础 `.pelang`；仓库仅保留 `patches/` 源码补丁作透明核验参考，Releases 提供免编译 Win64 成品包（附 `SHA256SUMS.txt`）。如上游作者有异议将随时撤下二进制附件。
- 上游项目：[khasinski/parasite-eve-pc](https://github.com/khasinski/parasite-eve-pc)；基础剧情汉化：施珂昱 (2000)、wiiiii (2011) 及 [GameBanana](https://gamebanana.com/mods/752330) 社区 `.pelang` 包。

---

## 🇺🇸 English

Simplified Chinese localization & full-room Walkmesh minimap build based on [khasinski/parasite-eve-pc](https://github.com/khasinski/parasite-eve-pc) (`v0.18.1`).

> Early localization & QoL pass—**only Chapter 1 / Day 1 has been playtested so far**. Please report any bugs or issues in [Issues](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/issues).

### Features
- **Simplified Chinese UI & Text**: Translates `Esc` / `F1` overlay menus (`lang/menu_zh.tsv`), Wayne's Workshop, Bestiary, 57 save-phone calls, and NYC city map titles/narration, with 51 added `11×11`-aligned Hanzi glyphs.
- **Full-Room Walkmesh Minimap**: Real-time top-right HUD minimap rotating with the camera (`R3` / `M` to cycle size or hide), marking exits, hidden entrances, save phones, chests/hidden pickups, mechanisms, and room completion status (Chinatown Sewers & Chrysler Building keep the official minimap).
- **QoL & Fixes**: Smart interact-range assist (default `+90`, configurable in `F1`) and 2K Bestiary/Wardrobe 3D preview flicker fix.

### Quick Install
1. Download `parasite-eve-pc-zh-minimap-v0.18.1-zh1-win64.zip` from [Releases](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest).
2. Back up your original `parasite-eve-pc.exe` and extract the archive into your game folder (relative paths—works in any folder).
3. Supply your own USA Disc 1 & 2 and base `Parasite-Eve-Chinese-Simplified.pelang` ([GameBanana #752330](https://gamebanana.com/mods/752330)) in `lang/`, then run `python lang\tools\patch_pelang_mod_ui.py --apply` once (adjust the path at the top of the script if not in `D:\ParasiteEve`).

### Notes & Credits
- Contains **no** ROMs, saves, or third-party base `.pelang`. Source patches remain in `patches/` for transparency; `SHA256SUMS.txt` is attached to the Release. Binary asset will be removed promptly if upstream objects.
- Credits: [khasinski/parasite-eve-pc](https://github.com/khasinski/parasite-eve-pc), 施珂昱 (2000), wiiiii (2011), and the [GameBanana](https://gamebanana.com/mods/752330) `.pelang` pack.
