# 《寄生前夜》PC 原生重编译版 — 全套汉化 & 全房间 Walkmesh 小地图增强 Mod
# Parasite Eve PC Recomp — Simplified Chinese Localization & Full-Room Walkmesh Minimap Mod

[![Upstream](https://img.shields.io/badge/Upstream-parasite--eve--pc%20v0.18.1-blue)](https://github.com/khasinski/parasite-eve-pc)
[![Base Commit](https://img.shields.io/badge/Commit-adea150-informational)](https://github.com/khasinski/parasite-eve-pc/commit/adea1506920c9aa46a9f2ba63d8bd7f1a0ac7bfb)
[![Platform](https://img.shields.io/badge/Platform-Windows%20(MSYS2%20UCRT64)-0078D6)]()
[![Language](https://img.shields.io/badge/Language-简体中文%20%2F%20English-green)]()
[![Release](https://img.shields.io/github/v/release/chenskyt/parasite-eve-pc-zh-minimap?label=Download)](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest)

> **下载 / Download:** [Releases 下载页（含免编译 Win64 成品包 & 纯补丁包）](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest)
> **语言导航 / Language:** [简体中文说明](#-简体中文) · [English Documentation](#-english)

---

## 🇨🇳 简体中文

### 项目简介
本仓库存放基于 [khasinski/parasite-eve-pc](https://github.com/khasinski/parasite-eve-pc)（`v0.18.1` / `adea150`）制作的**个人自用增强源码补丁与汉化资源包**，采用 **「极简源码挂钩 + 外置词典 + 可复现注入脚本」** 设计，方便上游版本升级时一键重编复用。

> [!NOTE]
> 目前只做了初步的简单汉化与功能完善工作，**尚未通关，仅实机游玩了第一章**。如果在使用中遇到任何 Bug 或其他问题，欢迎在 [Issues](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/issues) 留言反馈。

> [!IMPORTANT]
> **版权与合规声明**：本仓库源码树**不包含**任何《寄生前夜》官方游戏 ROM、存档、可执行文件（`.exe`）或第三方汉化 `.pelang` 语言包本体。为方便普通玩家，[Releases](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest) 中额外提供了由上游 `adea150` 源码叠加本仓库公开补丁自编的 Windows 可执行程序（不含 ROM / 存档 / 基础 `.pelang`）；所有产物均附带 SHA-256 校验值，使用前请确认来源并自备合法美版双光盘与基础 `.pelang` 语言包。如上游作者对分发编译包有异议，将随时撤下二进制附件、仅保留纯补丁。

### 核心功能一览

1. **三层解耦简体中文体系**（互不冲突、不污染原版 8-bit 文本框缓冲）
   - **PC 外层菜单全汉化（`lang/menu_zh.tsv` + `patches/menu_zh_source.patch`）**：
     - 覆盖 `Esc` 画质/按键/背景包设置、首次向导、存档导入弹窗以及 `F1` 模组总控与全部内置 Mod 面板（含小地图、智能互动判定、战斗流派、存档电话、词条改造库等，**1,182 条**有效词条，免编译热改）。
     - 自动接入高清 TrueType 中文字库（优先 `lang/menu_font.ttf/.otf/.ttc`，默认回退 Windows 微软雅黑）。
   - **游戏内原生 Mod 面板与纽约大地图汉化（`lang/tools/patch_pelang_mod_ui.py`）**：
     - 可复现注入 **702 条 `mod/ui/` 词条**（改装效果库、怪物图录全部 49 种怪与 107 条掉落/偷盗、**威恩工室全套界面**：补给换取/重造/服装/增格许可/装备改名/EX 继承登记/保管库/一览、存档电话弹窗）。
     - 补齐社区原版 `.pelang` 遗漏的 **纽约大地图文本库（`bank/fc4679c2` + `dlg/MAP/001..014`）**，含 10 处抵达地名标题与 4 页开场/结局桥梁旁白（保留 `{fb07 C8}` 定时与居中排版）。
     - 补齐 **51 个**原字库缺失的汉字，全部严格对齐原版 `11×11` 墨迹（`x=0..10, y=0..10`）+ 完整 `(+1,+1)` 右下阴影（零基线错位、零底行裁切），其中 **17 个**高频字为逐像素手绘精修（`HAND_GLYPHS_11`）。
     - 全量 `PELG v4` 二进制校验、printf 参数校验及原版 **2,817** 条剧情/道具 `mismatches = 0` 零错位重映射校验。
   - **存档电话彩蛋全量意译（`pe_calls/lang/zh-Hans/pe1/`）**：
     - 覆盖全部 **57 通电话、321 句对话**（6 天主线、日常闲聊与生化/FF/恐龙危机联动），附带精确 `english = <8位指纹>`，统一对齐施珂昱经典汉化版人名/地名。

2. **全房间 Walkmesh 实时俯视小地图（`patches/room_map_source.patch`）**
   - 直接读取房间实时 3D 行走面三角形（平面/斜坡双模式）投影到右上角 1:1 物理像素高清 HUD（自动适配 16:9 / 4:3；唐人街下水道与克莱斯勒大厦自动让位给官方 `pe_minimap`）。
   - **阿雅实时箭头 + 随 3D 镜头矩阵平滑旋转**（直接读取 `g_ViewMatrixSlot.value`，360° 零倒置、零镜像）。
   - **手柄 `R3` / 键盘 `M`** 循环切换「标准 → 放大 → 隐藏」（菜单/对话/战斗自动屏蔽）。
   - **全自动房间脚本解析**：
     - 自动识别全部普通门、纽约大地图出口（`M0000`）、隐藏/暗门入口（含 `M016` 裂墙同房暗道）与 **24/24** 存档电话（双盘核验零误报零漏报）。
     - 随存档保存已访问房间位图（`pe_qol.map.room_visits`），高亮未访问房间出口。
   - **全房间宝箱 / 隐藏道具 / 钥匙 / 机关标点与实时消点**：
     - 双盘离线核验 **215 个标点**覆盖 **113 个主线含道具房间**（154 宝箱 + 45 隐藏道具/遮挡宝箱 + 16 钥匙/保险丝/门禁卡），剔除原版 `M005 e5` 废案隐形宝箱并加装活体 `FieldActor` 可见/可碰撞双层防线。
     - 收录全部 **6 处房内机关触发宝箱/隐藏道具**（`M016` 裂墙、`M064` 担架、`M097` 药房后屋门、`M126` 医院隔板、`M203` 博物馆展柜、`M334` 下水道水阀），脉冲紫金齿轮标提示。
     - 左下角进度胶囊精确区分：`未拾取: N (+M机关)` / `待触发: M` / `待解锁: M` / `已全清`，杜绝假绿全清。

3. **实用增强与 Bug 修复（已并入 `patches/room_map_source.patch`）**
   - **智能互动判定范围辅助（`pe_interact.c`）**：仅在按确认键当帧生效，精确命中绝对优先 + 单最近目标放宽，绝不误触自动门/相邻柜子/战斗碰撞；`F1 → 移动与操作 → 互动判定范围` 4 档可调（默认 `+90`）。
   - **怪物图录 / 换装 3D 预览闪烁修复**：将 2K 高清预览 `pe_preview_gpu.c` 迁至独立预乘透明 HUD 层（`pe_ui_gpu_show_preview`），16:9 宽屏正确居中无黑底方块，彻底消除双缓冲/插值补帧闪烁。
   - **威恩工室 & 怪物图录原生汉化挂钩补全**：补齐 `pe_bestiary_menu.c`、`pe_main_menu.c`、`pe_workshop_screen.c`、`pe_workshop_model.c`、`pe_permit.c`、`pe_ex_carryover_ui.c`、`pe_ex_carryover.c`、`pe_wayne_menu.c` 的 `pe_l10n_ui()` / `pe_tr_ascii()` 挂钩，并修复 `pe_ws_goods()` 在中文下 `Already unlocked` 状态判断失效问题。

### 目录结构

```text
.
├── README.md                          # 中英文说明主页（本文件）
├── CHANGELOG.md                       # 改动与版本记录
├── .gitignore                         # 屏蔽 ROM / 存档 / EXE / .pelang 等二进制文件
├── patches/
│   ├── menu_zh_source.patch           # 中文菜单源码补丁（6 个文件，UTF-8 无 BOM，必须先打）
│   └── room_map_source.patch          # 小地图 + 智能互动 + 图鉴修复 + 工室汉化补丁（25 个文件）
├── lang/
│   ├── menu_zh.tsv                    # PC 外层菜单中文词典（1,182 条，免编译热改）
│   └── tools/
│       ├── patch_pelang_mod_ui.py     # .pelang 原生 Mod 界面 + 大地图旁白 + 11x11 精修补字注入脚本
│       └── build_pe_calls_zh.py       # pe_phone 存档电话译文生成与字库校验脚本
└── pe_calls/
    └── lang/zh-Hans/pe1/*.txt         # 57 通存档电话彩蛋简体中文译文（10 个文件）
```

### 快速安装（推荐：免编译 Win64 成品包）

1. 前往 [Releases 最新版](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest) 下载 `parasite-eve-pc-zh-minimap-v0.18.1-zh1-win64.zip`（建议核对 `SHA256SUMS.txt`）。
2. 先备份你原本的游戏程序，然后将压缩包内文件**直接解压覆盖**到《寄生前夜》PC 版根目录（即与原本 `parasite-eve-pc.exe` 同级的目录）：
   - `parasite-eve-pc.exe`（已集成中文菜单、全房间小地图、智能互动判定、图鉴 2K 防闪烁与威恩工室汉化挂钩）
   - `lang/menu_zh.tsv`（`Esc` / `F1` 中文菜单词典，免编译随时可改）
   - `userdata/pe_calls/lang/zh-Hans/pe1/*.txt`（57 通存档电话彩蛋译文，需在游戏内 `F1 → 存档电话彩蛋 → 电话触发方式` 开启）
3. 自备美版双光盘（`.bin`/`.cue`）并在 `lang/` 放入社区基础汉化包 `Parasite-Eve-Chinese-Simplified.pelang`（如 [GameBanana #752330](https://gamebanana.com/mods/752330)）。
4. **（必做一次，用于补全原生 Mod 界面 / 怪物图录 / 威恩工室 / 纽约大地图旁白与 51 个精修汉字）**：按脚本顶部路径确认无误后运行：
   ```powershell
   python lang\tools\patch_pelang_mod_ui.py --apply
   ```

> [!TIP]
> 解压后即用、无需安装 MSYS2 或自行编译；如杀毒软件对未签名个人编译的 `.exe` 误报，可对照本仓库 `patches/` 自行从源码编译核验。

### 从源码自行编译（纯补丁包 / 开发者）

> [!WARNING]
> 请按官方 CI 使用 **MSYS2 UCRT64 GCC + Ninja** 编译（勿用 VS MSVC，否则 WAMR 汇编目标会报错）。

```powershell
# 1. 拉取上游源码（v0.18.1 精确提交 adea150）
$src = "C:\temp\pe-src"
$bld = "C:\temp\pe-build"
git clone https://github.com/khasinski/parasite-eve-pc.git $src
git -C $src checkout adea1506920c9aa46a9f2ba63d8bd7f1a0ac7bfb
git -C $src submodule update --init --depth 1 third_party/psyz
git -C "$src\third_party\psyz" submodule update --init --depth 1 external/SDL

# 2. 按顺序应用两份源码补丁（顺序不能反：小地图中文标题依赖中文补丁的字体回退）
git -C $src apply --3way "<本仓库路径>\patches\menu_zh_source.patch"
git -C $src apply --3way "<本仓库路径>\patches\room_map_source.patch"

# 3. 使用 MSYS2 UCRT64 配置并编译 Release
$env:PATH = "C:\msys64\ucrt64\bin;C:\msys64\usr\bin;" + $env:PATH
cmake -S $src -B $bld -G Ninja -DCMAKE_BUILD_TYPE=Release -DPE_MODS=ON -DBUILD_TESTING=OFF
cmake --build $bld --target parasite-eve-pc --parallel 8
```

部署到你的游戏目录（如 `D:\ParasiteEve`）：
1. 备份原版后将 `$bld\parasite-eve-pc.exe` 覆盖到游戏根目录。
2. 复制 `lang/menu_zh.tsv` → `<游戏目录>\lang\menu_zh.tsv`。
3. 复制 `pe_calls/lang/zh-Hans/pe1/*.txt` → `<游戏目录>\userdata\pe_calls\lang\zh-Hans\pe1\`（游戏内 `F1 → 存档电话彩蛋 → 电话触发方式` 开启）。
4. 下载社区版 `Parasite-Eve-Chinese-Simplified.pelang`（如 [GameBanana #752330](https://gamebanana.com/mods/752330)）放到 `<游戏目录>\lang\`，按脚本顶部路径配置运行：
   ```powershell
   python lang\tools\patch_pelang_mod_ui.py --apply
   ```

### 已知限制
- `battle/` 战斗提示词条目前未包含在社区 `.pelang` 中（0 条），尚未汉化。
- 改装效果库里的 `BASE`/`PLUS`/`Attack`/`Range`/`Bullets` 为原版 PS1 图片精灵，非文本。
- 已有老存档启用小地图后，过往已去过的房间初始按“未访问”高亮，再次进入即自动消除。

---

## 🇺🇸 English

### Overview
This repository hosts a personal, reproducible enhancement & Simplified Chinese localization mod built on top of [khasinski/parasite-eve-pc](https://github.com/khasinski/parasite-eve-pc) (`v0.18.1` / commit `adea150`). It uses a clean **"minimal source hooks + external TSV dictionary + reproducible Python patchers"** architecture so changes can be rebased and rebuilt cleanly as upstream updates.

> [!NOTE]
> This is an early, basic localization and enhancement pass—**the full game has not been beaten yet (only Chapter 1 / Day 1 has been playtested so far)**. If you run into any bugs or other issues, please feel free to leave a note in [Issues](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/issues).

> [!IMPORTANT]
> **Copyright Notice:** The repository source tree contains **no** copyrighted game ROMs, save files, executables (`.exe`), or third-party `.pelang` packs. For convenience, [Releases](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest) also provides a Windows binary compiled strictly from upstream `adea150` + the public patches in this repository (still **no** ROMs, saves, or base `.pelang` files), accompanied by `SHA256SUMS.txt`. If upstream raises any objection to redistributing compiled binaries, the binary asset will be removed promptly while keeping the patches available.

### Key Features

1. **Three-Layer Simplified Chinese Localization** (isolated from PS1 8-bit buffers)
   - **PC Overlay Menus (`lang/menu_zh.tsv` + `patches/menu_zh_source.patch`)**:
     - Translates `Esc` settings, setup wizard, save import dialogs, and all `F1` mod panels (**1,182 entries**, hot-editable without recompiling) with UTF-8 decoding and TrueType CJK font fallback (`lang/menu_font.ttf/.otf/.ttc` or Windows Microsoft YaHei).
   - **In-Game Native Mod UI & City Map Narration (`lang/tools/patch_pelang_mod_ui.py`)**:
     - Injects **702 `mod/ui/` entries** covering the Mod Catalog, Bestiary (all 49 creatures & 107 drop/steal combos), full **Wayne's Workshop** UI (Requisition, Rebuild, Wardrobe, Mod Permit Card, Rename Gear, EX Registration/Archive/Summary), and Phone Call prompts.
     - Adds the missing **NYC City Map message bank (`bank/fc4679c2` + `dlg/MAP/001..014`)**: 10 arrival location titles and 4 opening/ending narration pages (preserving original `{fb07 C8}` timings and screen centering).
     - Synthesizes **51 missing Hanzi glyphs** strictly within the original patch font's **`11×11` ink bounds (`x=0..10, y=0..10`)** with full `(+1,+1)` drop shadow (zero baseline shift or clipped bottom rows), including **17 hand-polished glyphs** (`HAND_GLYPHS_11`).
     - Runs full `PELG v4` binary validation, `printf` placeholder checks, and zero-mismatch remapping verification across all **2,817** original entries.
   - **Save-Phone Easter Eggs (`pe_calls/lang/zh-Hans/pe1/`)**:
     - Translates all **57 calls (321 lines)** across Days 1–6, chatter, and crossover calls, with exact `english = <fp8>` fingerprints validated against the `.pelang` glyph table via `build_pe_calls_zh.py`.

2. **Real-Time Full-Room Walkmesh Minimap (`patches/room_map_source.patch`)**
   - Projects each room's live 3D walkmesh triangles (flat & sloped modes) onto a crisp 1:1 physical-pixel HUD overlay in the top-right corner (auto-yields to the official `pe_minimap` inside Chinatown Sewers and the Chrysler Building).
   - Rotates smoothly with the live 3D view matrix (`g_ViewMatrixSlot.value`) with accurate player heading arrow.
   - Cycle **Normal → Large → Hidden** with **`R3`** (controller) or **`M`** (keyboard); auto-suppressed in menus, dialogues, cutscenes, and battles.
   - **Automatic Room Script Parser**: extracts standard doors, NYC world-map exits (`M0000`), hidden entrances (including `M016` cracked wall), and **24/24** save phones (zero false positives/negatives across both discs), plus a persistent visited-room bitmap (`pe_qol.map.room_visits`) to highlight unvisited exits.
   - **Full-Room Collectible & Mechanism Tracking**: **215 verified markers** across **113 main-story rooms** (154 chests + 45 hidden pickups/occluded chests + 16 keys/fuses/keycards), live actor existence checks (filtering out the unreachable `M005 e5` cut chest), **6 pulsing mechanism markers** (`M016`, `M064`, `M097`, `M126`, `M203`, `M334`), and a room completion badge that distinguishes uncollected / untriggered / locked / cleared states.

3. **QoL Enhancements & Bug Fixes (included in `patches/room_map_source.patch`)**
   - **Smart Interact Range Assist (`pe_interact.c`)**: active only on the confirm-button press frame with exact-hit priority and single-nearest-target fallback (4 presets in `F1`, default `+90`).
   - **Bestiary / Wardrobe 3D Preview Flicker Fix**: moves `pe_preview_gpu.c` onto a dedicated premultiplied-alpha HUD overlay (`pe_ui_gpu_show_preview`) with proper 16:9 aspect centering, transparent small-box backdrop, and zero double-buffer / interpolation flicker.
   - **Wayne's Workshop & Bestiary l10n Hooks**: wires `pe_l10n_ui()` / `pe_tr_ascii()` into `pe_bestiary_menu.c`, `pe_main_menu.c`, `pe_workshop_screen.c`, `pe_workshop_model.c`, `pe_permit.c`, `pe_ex_carryover_ui.c`, `pe_ex_carryover.c`, and `pe_wayne_menu.c`, fixing `pe_ws_goods()`'s localized `"Already unlocked"` check.

### Repository Layout

```text
.
├── README.md                          # Bilingual homepage (this file)
├── CHANGELOG.md                       # Bilingual changelog
├── .gitignore                         # Ignores ROMs, saves, EXEs, .pelang, etc.
├── patches/
│   ├── menu_zh_source.patch           # PC menu CJK patch (6 files, UTF-8, apply FIRST)
│   └── room_map_source.patch          # Minimap + interact + preview fix + Workshop l10n (25 files)
├── lang/
│   ├── menu_zh.tsv                    # PC overlay menu Chinese dictionary (1,182 entries)
│   └── tools/
│       ├── patch_pelang_mod_ui.py     # .pelang Mod UI + city map + 11x11 glyph patcher
│       └── build_pe_calls_zh.py       # pe_phone translation builder & glyph validator
└── pe_calls/
    └── lang/zh-Hans/pe1/*.txt         # 57 translated save-phone calls (10 files)
```

### Quick Install (Recommended: Prebuilt Win64 Package)

1. Download `parasite-eve-pc-zh-minimap-v0.18.1-zh1-win64.zip` from [Releases](https://github.com/chenskyt/parasite-eve-pc-zh-minimap/releases/latest) (verify against `SHA256SUMS.txt`).
2. Back up your existing `parasite-eve-pc.exe`, then extract the archive directly into your Parasite Eve PC folder (merging `lang/` and `userdata/pe_calls/`).
3. Supply your own USA Disc 1 & 2 images and place the base `Parasite-Eve-Chinese-Simplified.pelang` (e.g. [GameBanana #752330](https://gamebanana.com/mods/752330)) in `lang/`.
4. Run `python lang\tools\patch_pelang_mod_ui.py --apply` once (adjust paths at the top of the script if needed) to inject the 702 `mod/ui/` entries, 15 NYC city map entries, and 51 aligned `11×11` Hanzi glyphs.

### Build from Source (Patch-Only / Developers)

```powershell
# 1. Clone upstream at v0.18.1 (commit adea150)
$src = "C:\temp\pe-src"
$bld = "C:\temp\pe-build"
git clone https://github.com/khasinski/parasite-eve-pc.git $src
git -C $src checkout adea1506920c9aa46a9f2ba63d8bd7f1a0ac7bfb
git -C $src submodule update --init --depth 1 third_party/psyz
git -C "$src\third_party\psyz" submodule update --init --depth 1 external/SDL

# 2. Apply both patches in order (room_map relies on menu_zh's CJK font fallback)
git -C $src apply --3way "<repo>\patches\menu_zh_source.patch"
git -C $src apply --3way "<repo>\patches\room_map_source.patch"

# 3. Configure & build Release via MSYS2 UCRT64 GCC + Ninja
$env:PATH = "C:\msys64\ucrt64\bin;C:\msys64\usr\bin;" + $env:PATH
cmake -S $src -B $bld -G Ninja -DCMAKE_BUILD_TYPE=Release -DPE_MODS=ON -DBUILD_TESTING=OFF
cmake --build $bld --target parasite-eve-pc --parallel 8
```

Then copy `parasite-eve-pc.exe`, `lang/menu_zh.tsv`, and `pe_calls/lang/zh-Hans/pe1/*.txt` into your game folder, place your base `Parasite-Eve-Chinese-Simplified.pelang` in `lang/`, adjust paths at the top of `lang/tools/patch_pelang_mod_ui.py` if needed, and run `python lang/tools/patch_pelang_mod_ui.py --apply`.

### Known Limitations
- Battle toast messages (`battle/`) are currently absent from the base community `.pelang` (0 entries).
- `BASE` / `PLUS` / `Attack` / `Range` / `Bullets` headers inside Mod Catalog are original PS1 image sprites, not text.
- Pre-existing saves start with an empty visited-room bitmap and mark rooms visited as you enter them.

---

### Credits / 致谢
- Upstream PC port: [khasinski/parasite-eve-pc](https://github.com/khasinski/parasite-eve-pc)
- Classic Simplified Chinese base translation: 施珂昱 (2000), wiiiii (2011), community `.pelang` on [GameBanana](https://gamebanana.com/mods/752330)
- *Parasite Eve* belongs to Square Enix. All custom patches and scripts in this repository are provided as-is for personal/educational use; upstream retains its own license terms (see upstream `LICENSE.md`).
