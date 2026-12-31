# Changelog / 更新日志

## 2026-12-31 (based on `parasite-eve-pc` v0.18.1 / `adea150`)

### 中文
- **新增 / 修复：威恩工室（Wayne's Workshop）全套汉化**
  - 为 `pe_main_menu.c`、`pe_workshop_screen.c`、`pe_workshop_model.c`、`pe_permit.c`、`pe_ex_carryover_ui.c`、`pe_ex_carryover.c`、`pe_wayne_menu.c` 补齐 `pe_l10n_ui()` / `pe_tr_ascii()` 挂钩，修复 `pe_ws_goods()` 在中文下的 `Already unlocked` 状态判断。
  - 新增并校对全部工室词条（补给换取、重造、服装更换、增格许可、装备改名、EX 继承登记/保管库/一览），总 `mod/ui/` 词条达 **702 条**。
- **新增：纽约大地图文本库汉化（`bank/fc4679c2` + `dlg/MAP/001..014`）**
  - 补齐原版社区 `.pelang` 遗漏的 10 处抵达地名标题与 4 页开场/结局桥梁旁白（保留 `{fb07 C8}` 定时与居中缩进）。
- **修复：补充汉字 `11×11` 基线与右下阴影对齐**
  - 修正原宋体 12px 补字多出 1 像素导致底行阴影丢失、与原版字库不齐的问题；全部 **51 个**新增汉字严格限定在 `x=0..10, y=0..10` 并保留完整 `(+1,+1)` 阴影（17 个高频字逐像素手绘精修 `HAND_GLYPHS_11`），半角括号/分号全部改用原字库自带全角标点。
- **此前已完成并合入本基线**
  - PC 外层 `Esc` / `F1` 菜单中文补丁与 1,182 条外置词典 `lang/menu_zh.tsv`。
  - 57 通存档电话彩蛋简体中文意译（`pe_calls/lang/zh-Hans/pe1/*.txt`）与校验脚本 `build_pe_calls_zh.py`。
  - 怪物图录（Bestiary）全量汉化与 2K 预览防闪烁修复（独立透明 HUD 预览层 `pe_ui_gpu_show_preview`）。
  - 全房间 Walkmesh 实时俯视小地图第 1+2+3 步全功能：随镜头旋转、R3/M 切换、全自动出入口/隐藏门/24/24 存档电话识别、未访问出口高亮、215 个宝箱/隐藏道具/钥匙实时消点、6 处房内机关紫金齿轮标与防假绿进度计数。
  - 智能互动判定范围辅助（`pe_interact.c`，4 档可调，默认 `+90`）。

### English
- **Added / Fixed: Full Wayne's Workshop Localization**
  - Wired `pe_l10n_ui()` / `pe_tr_ascii()` into `pe_main_menu.c`, `pe_workshop_screen.c`, `pe_workshop_model.c`, `pe_permit.c`, `pe_ex_carryover_ui.c`, `pe_ex_carryover.c`, and `pe_wayne_menu.c`; fixed localized `"Already unlocked"` check in `pe_ws_goods()`.
  - Added all missing Workshop strings (Requisition, Rebuild, Wardrobe, Mod Permit Card, Rename Gear, EX Registration/Archive/Summary), bringing `mod/ui/` to **702 entries**.
- **Added: NYC City Map Message Bank (`bank/fc4679c2` + `dlg/MAP/001..014`)**
  - Added the 10 arrival location titles and 4 opening/ending narration pages omitted by the base community `.pelang`, preserving `{fb07 C8}` delay controls and centering.
- **Fixed: Strict `11×11` Ink Bounds & Full Drop Shadow on Synthesized Hanzi**
  - Aligned all **51 synthesized glyphs** strictly to `x=0..10, y=0..10` with full `(+1,+1)` shadows matching the 1,364/1,387 original patch glyphs (17 high-visibility glyphs hand-polished in `HAND_GLYPHS_11`); replaced ASCII parentheses/semicolons with existing full-width glyphs.
- **Included Baseline Features**
  - PC overlay menu CJK patch & 1,182-entry `lang/menu_zh.tsv`.
  - 57 translated `pe_phone` save-phone calls (`pe_calls/lang/zh-Hans/pe1/*.txt`) + `build_pe_calls_zh.py` validator.
  - Full Bestiary localization and 2K 3D preview flicker fix (`pe_ui_gpu_show_preview`).
  - Full-room real-time Walkmesh minimap (steps 1–3): camera-aligned rotation, R3/M toggle, automatic door/hidden-exit/24-of-24 save-phone extraction, persistent visited-room highlights, 215 verified collectible markers with live actor checks, 6 pulsing mechanism markers, and completion badge.
  - Smart interact range assist (`pe_interact.c`, 4 presets, default `+90`).
