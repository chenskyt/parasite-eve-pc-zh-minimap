# -*- coding: utf-8 -*-
"""Inject idiomatic zh-Hans mod/ui/<fnv1a> entries into Parasite-Eve-Chinese-Simplified.pelang
and verify 100% glyph compatibility + exact pe_lang_pack_parse() binary validity."""
from __future__ import annotations
import argparse
import os
import re
import shutil
import struct
import zipfile
from pathlib import Path


def _default_game_dir() -> Path:
    env = os.environ.get("PE_GAME_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parents[2]

# Exact kPeTextUnicode[241] ASCII subset from mods/pe_lang/pe_lang_text_data.h
PE_TEXT_UNICODE = [
    0x30, 0x31, 0x32, 0x33, 0x34, 0x35, 0x36, 0x37, 0x38, 0x39, 0x2B, 0x2D,
    0x0, 0x0, 0x25, 0x20, 0x41, 0x42, 0x43, 0x44, 0x45, 0x46, 0x47, 0x48,
    0x49, 0x4A, 0x4B, 0x4C, 0x4D, 0x4E, 0x4F, 0x50, 0x51, 0x52, 0x53, 0x54,
    0x55, 0x56, 0x57, 0x58, 0x59, 0x5A, 0x26, 0x21, 0x3F, 0x22, 0x27, 0x2E,
    0x61, 0x62, 0x63, 0x64, 0x65, 0x66, 0x67, 0x68, 0x69, 0x6A, 0x6B, 0x6C,
    0x6D, 0x6E, 0x6F, 0x70, 0x71, 0x72, 0x73, 0x74, 0x75, 0x76, 0x77, 0x78,
    0x79, 0x7A, 0x3A, 0x2C, 0x2F,
]
ASCII_TO_CODE = {chr(cp): idx for idx, cp in enumerate(PE_TEXT_UNICODE) if cp != 0}

# Exact g_TextboxGlyphSpacing[0..77] with BOX_ADVANCE[0x0F] = 14 - 7 = 7 for English box mode
BOX_ADVANCE = [
    7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 6, 6, 8, 11, 7, 9, 8, 7, 8, 7, 7, 8, 9,
    6, 7, 9, 8, 11, 9, 7, 8, 7, 9, 7, 7, 9, 9, 11, 7, 9, 7, 9, 4, 7, 6, 4, 4,
    8, 8, 7, 7, 7, 7, 8, 9, 5, 4, 8, 5, 11, 9, 7, 8, 8, 7, 6, 5, 9, 9, 11, 7,
    9, 6, 4, 4, 7,
]

# City map message bank (PE.IMG entry 76, part 1, CRC32 = 0xfc4679c2, same on USA Disc 1 & Disc 2).
# Official community .pelang omits bank/fc4679c2 and dlg/MAP/001..014, leaving arrival place titles
# and the opening/ending bridge narration in English.
MAP_BANK_CRC = 0xFC4679C2
MAP_TEXT_ZH: dict[str, tuple[list[str], bytes]] = {
    # Place arrival titles (pages 1..10, bottom-aligned to line 3 and horizontally centered at x=160)
    "dlg/MAP/001": (["", "", "卡内基音乐厅"], b""),
    "dlg/MAP/002": (["", "纽约市警察局", "第17警署"], b""),
    "dlg/MAP/003": (["", "", "美国自然历史博物馆"], b""),
    "dlg/MAP/004": (["", "", "中心公园"], b""),
    "dlg/MAP/005": (["", "", "苏荷区"], b""),
    "dlg/MAP/006": (["", "", "圣弗朗西斯医院"], b""),
    "dlg/MAP/007": (["", "", "唐人街"], b""),
    "dlg/MAP/008": (["", "", "3号码头仓库"], b""),
    "dlg/MAP/009": (["", "", "地铁"], b""),
    "dlg/MAP/010": (["", "", "克莱斯勒大厦"], b""),
    # Opening/ending city map narration (pages 11..14, preserving original {fb07 C8} delay command)
    "dlg/MAP/011": (["一切都从这起事件开始。", "那是将令所有人", "陷入噩梦的6天……"], b"\xFB\x07\xC8"),
    "dlg/MAP/012": (["人们终将遗忘这一切，", "继续各自的生活。"], b"\xFB\x07\xC8"),
    "dlg/MAP/013": (["但我永远不会忘记。", "那是纯粹的恐惧……然而"], b"\xFB\x07\xC8"),
    "dlg/MAP/014": (["那也是充满熟悉回忆的6天……"], b"\xFB\x07\xC8"),
}

# Idiomatic Chinese translations for native in-game Mod UI screens (missing glyphs synthesized in 11x11 + shadow)
MOD_UI_ZH: dict[str, str] = {
    # --- Main Menu extra rows & titles ---
    "Mod Catalog": "改装效果库",
    "Key items": "重要物品",
    "Bestiary": "怪物图录",
    "Wardrobe": "服装更换",
    "Combine": "合成",
    "Dismantle": "拆解",
    "Rebuild": "重造",
    "Requisition": "补给换取",
    "Workshop": "威恩工室",
    "    Workshop": "    威恩工室",
    "Mod Permit Card": "增格许可",

    # --- Mod Catalog native screen (exact strings from user's screenshot & pe_catalog_menu.c / pe_catalog_menu_view.c) ---
    "Choose Weapon or Armor / X select": "选择武器或防具 / X 确认",
    "Weapon": "武器",
    "Armor": "防具",
    "Gun": "枪械",
    "Remove": "取下效果",
    "Remove effect": "取下当前效果",
    "No Junk cost": "不消耗废铁",
    "Stays unlocked": "效果保留已解锁",
    "X: review removal": "X: 确认取下",
    "X: review changes": "X: 确认改动",
    "Review changes": "确认改造详情",
    "X: Yes / No": "X: 确认/取消",
    "O: back": "O: 返回",
    "O: slots": "O: 返回效果格",
    "X yes/no  O back": "X 确认  O 返回",
    "Install effect?": "确认装配该效果？",
    "Remove effect?": "确认取下该效果？",
    "Junk: %u": "废铁: %u",
    "After: %u": "余额: %u",
    "Tool / Kit needed": "需改造工具/工具箱",
    "No Tool needed": "无需改造工具",
    "Removes:": "将被替换:",
    "Nothing": "无",
    "No mod slots": "无改造格位",
    "Slot %d: %s": "格位 %d: %s",
    "%s / Junk %u": "%s / 废铁 %u",
    "BASE": "基础",
    "PLUS": "强化",
    "Attack": "攻击",
    "Range": "射程",
    "Bullets": "装弹",
    "Defense": "防御",
    "PEnergy": "PE能",
    "Critical": "爆击",

    # --- Mod Catalog results & error messages ---
    "Load a game first": "请先载入存档",
    "Equip it first": "请先装备该物品",
    "This item has no mod slots": "该装备无改造格",
    "Effect not unlocked": "该效果还未解锁",
    "Already in this slot": "该格已装此效果",
    "Free bag slots first": "请先腾出背包空位",
    "Not enough Junk": "废铁数量不足",
    "Needs a Tool or Tool Kit": "需要工具或工具箱",
    "This slot is empty": "该格位为空",
    "Junk economy is off": "废铁模式未开启",
    "Cannot do that now": "当前无法进行",
    "Installed. Effects stay unlocked": "已装配，效果保持解锁",
    "Removed. Effect stays unlocked": "已取下，效果保持解锁",
    "Equipment or price changed. Review again": "装备或价格已变，请重查",
    "Cannot prepare review": "无法生成确认单",
    "Close other screens before opening the Catalog": "请先关闭其他画面",

    # --- Gun effects (full names) ---
    "Empty": "空",
    "Rate of Fire 2": "2连发",
    "Rate of Fire 3": "3连发",
    "Rate of Fire 5": "5连发",
    "Rate of Fire 7": "7连发",
    "Rate of Fire 10": "10连发",
    "Random Fire": "随机连射",
    "Burst Spray": "连发扫射",
    "Attack All": "全体攻击",
    "Heat Bullets": "火焰弹",
    "Frost Bullets": "冷气弹",
    "Cyanide Bullets": "剧毒弹",
    "Acid Bullets": "酸液弹",
    "Tranquilizer": "催眠弹",
    "Counterattack": "反击",
    "Quickdraw": "先制攻击",
    "Steal, half attack": "偷盗（半伤）",
    "Steal on Attack": "攻击偷盗",
    "Critical Up": "爆击提升",
    "2 Commands": "2次行动",
    "3 Commands": "3次行动",

    # --- Gun effects (short names) ---
    "ROF 2": "2连发",
    "ROF 3": "3连发",
    "ROF 5": "5连发",
    "ROF 7": "7连发",
    "ROF 10": "10连发",
    "RND ROF": "随机射",
    "BURST": "扫射",
    "ATK ALL": "全攻击",
    "HEAT": "火焰",
    "FROST": "冷气",
    "CYANIDE": "剧毒",
    "ACID": "酸液",
    "TRANQ": "催眠",
    "COUNTER": "反击",
    "QUICK": "先制",
    "STEAL": "偷盗",
    "STL ATK": "攻偷",
    "CRIT UP": "爆击",
    "2 CMDS": "2指令",
    "3 CMDS": "3指令",

    # --- Armor & economy effects (full names) ---
    "Resist Poison": "防毒",
    "Resist Stiffness": "防僵硬",
    "Resist Darkness": "防暗黑",
    "Less Stolen": "防偷盗",
    "Resist Confusion": "防混乱",
    "Auto Medicine": "自动回复",
    "Auto Cure": "自动解状态",
    "Bag +1": "背包+1",
    "Bag +2": "背包+2",
    "Bag +4": "背包+4",
    "Max HP Up": "最大HP提升",
    "Attack Up": "攻击提升",
    "Slower Active Time": "AT条变慢",
    "PE Burden Down": "PE消耗减轻",
    "Attack Down": "攻击下降",
    "Bargain": "工室减价",
    "Scavenger": "废铁增产",
    "Lucky Find": "珍品掉落提升",
    "Salvager": "拆解返铁增加",

    # --- Armor & economy effects (short names) ---
    "POISON": "防毒",
    "STIFF": "防僵",
    "DARK": "防暗",
    "STL DN": "防偷",
    "CONFUSE": "防乱",
    "AUTOMED": "自回血",
    "AUTOCUR": "自解毒",
    "BAG +1": "包+1",
    "BAG +2": "包+2",
    "BAG +4": "包+4",
    "MAX HP": "加血",
    "ATK UP": "加攻",
    "SLOW AT": "缓AT",
    "PE BRDN": "减PE",
    "ATK DN": "减攻",
    "BARGAIN": "减价",
    "SCAVENG": "增铁",
    "LUCKY": "好运",
    "SALVAGE": "高拆",

    # --- Wayne Workshop / Dismantle / Rebuild / Requisition / Mod Permit / EX Carryover ---
    # IMPORTANT: preserve exact printf argument order!
    "Buy %s for %u Junk?": "购买 %s（需 %u 废铁）？",
    "Rebuild %s for %u Junk?": "重造 %s（需 %u 废铁）？",
    "Nothing to buy there": "暂无可购商品",
    "Nothing to rebuild": "暂无可重造装备",
    "Already unlocked": "已解锁",
    "Already owned": "已拥有",
    "Mod Catalog is off": "改装效果库未开",
    "Medicine, ammo, Tools and Mod Catalog effects for Junk": "用废铁换药品弹药工具与效果",
    "Buy back dismantled guns and armor": "用废铁重造已拆解装备",
    "Outfits to buy or wear": "用废铁购买或更换服装",
    "Add a mod slot to a gun or armor": "为武器防具增加改造格",
    "Discard junk": "交废铁",
    "Hold equipment": "寄存装备",
    "Store equipment": "寄存装备",
    "Store item": "寄存物品",
    "Bag full": "背包已满",
    "UNKNOWN": "未知",

    # Wayne's menu additions
    " bag full": " 包已满",
    " Day 4": " 第4天",

    # Workshop screen & list labels
    "Workshop   X: Open   O: Back to Wayne": "威恩工室  X:进入  O:返回",
    "Requisition   Junk %u   X: Buy   O: Back": "补给  废铁 %u  X:购买 O:返回",
    "Rebuild   Junk %u   X: Rebuild   O: Back": "重造  废铁 %u  X:重造 O:返回",
    "Mod Permits %u   X: Add a slot   O: Back": "许可 %u  X:增格 O:返回",
    "Wardrobe   Junk %u   X: Buy or wear   O: Back": "服装  废铁 %u  X:买/换 O:返回",
    "Junk %u": "废铁 %u",
    "owned": "已有",
    "worn": "穿戴中",
    "Worn": "穿戴中",
    "Owned   X: Wear": "已拥有  X:穿戴",
    "%u Junk   Not enough Junk": "%u 废铁  废铁不足",
    "%u Junk   X: Buy and wear": "%u 废铁  X:购买并穿戴",
    "Triangle: Full view": "三角键: 全屏预览",
    "Nothing dismantled yet": "暂无已拆解装备",
    "No guns or armor in the bag": "背包内无武器或防具",
    "No preview": "无预览",
    "Nothing for sale now": "暂无可购商品",
    "Dismantle gear to rebuild it here": "拆解后的装备可在此重造",
    "Mod Permits: %u": "增格许可: %u",
    "Slots %u   %s": "格位 %u  %s",
    "Slots %u (+%u)   %s": "格位 %u（+%u）  %s",
    "Slots %u/%u   %s": "格位 %u/%u  %s",
    "X: Buy": "X:购买",
    "X: Rebuild": "X:重造",
    "X: Add a slot": "X:增格",
    "X: Reclaim": "X:取回",
    "Opens Day 2": "第2天开放",
    "Already wearing it": "已经穿着该服装",
    "Add a slot to %s?": "为 %s 增加一个改造格？",
    "Not a gun or armor": "不是武器或防具",
    "It has all its slots": "改造格已达上限",
    "No Mod Permit": "无增格许可",
    "Slot added, now %u": "已增格，当前共 %u 格",
    "Gone": "商品已失效",
    "Done": "已完成",
    "Couldn't do that": "无法执行操作",
    "Service unavailable": "该服务暂不可用",

    # Requisition messages & F1 page
    "%s - %u Junk": "%s - %u 废铁",
    "%u Junk: unlocks in Mod Catalog": "%u 废铁: 解锁效果库词条",
    "%u Junk; ammo %u/%d; bag %d/%d": "%u 废铁，弹药 %u/%d，包 %d/%d",
    "%u Junk; carrying %d; bag %d/%d": "%u 废铁，携带 %d，包 %d/%d",
    "A Tool Kit already covers Tools": "已有工具箱，无需买工具",
    "Ammo is full": "该弹药已满",
    "Aya cannot attack: F1 / Economy / Requisition has a spare Club": "无武器可用: 可在F1补给领警棍",
    "Bought %s: %u Junk": "已购 %s（%u 废铁）",
    "Choose goods, then press Buy twice": "选好商品后连按两次购买",
    "Item data unavailable": "道具数据不可用",
    "Load a game first": "请先载入存档",
    "No such goods": "无此商品",
    "Press Buy again: %s for %u Junk": "再按购买确认: %s（%u 废铁）",
    "Ready to buy": "可购买",
    "Requisition is closed in this game": "当前模式未开放补给",
    "Spare Club issued": "已领取备用警棍",
    "Use Requisition in the field, outside battle and game menus": "请在非战斗和菜单时使用补给",

    # Equipment Rename & EX Carryover / Archive (pe_ex_carryover*)
    "Rename Gear": "装备改名",
    "Rename gear for 8 Junk": "花8废铁给装备取昵称",
    "EX Registration": "EX继承登记",
    "Keep gear for EX: 150 Junk": "花150废铁保留到EX周目",
    "EX Archive": "EX保管库",
    "Reclaim EX/CB gear on Day 2": "第2天取回EX与大厦装备",
    "EX Summary": "EX继承一览",
    "Preview gear kept for EX": "查看可带入EX周目的装备",
    "Rename Gear   Junk %u   X: Edit (8 J)   O: Back": "改名 废铁%u X:编辑（8） O:返回",
    "EX Registration   Junk %u   X: Register (150 J)   O: Back": "EX登记 废铁%u X:登记 O:返回",
    "EX Archive (%d/%d)   X: Reclaim   O: Back": "EX保管（%d/%d） X:取回 O:返回",
    "EX Carryover Summary   O: Back": "EX继承清单  O:返回",
    "No weapons or armor owned": "暂无武器或防具",
    "Wayne's EX Archive is empty": "EX保管库目前为空",
    "No items queued for EX carryover": "暂无待继承的装备",
    "Day 1 Free": "第1天免费",
    "Day 2 EX": "第2天EX",
    "Day 2 CB": "第2天大厦",
    "In Archive": "保管库中",
    "CB Free": "大厦免费",
    "EX": "EX已登",
    "Free (EX)": "免费（EX）",
    "Free (CB)": "免费（大厦）",
    "Bag": "背包",
    "Storage": "仓库",
    "bag": "背包",
    "Wayne storage": "威恩仓库",
    "Base: %s (%s)": "基础: %s（%s）",
    "Rename any owned weapon or armor": "可为任意武器或防具改名",
    "8 J to rename. Blank resets free.": "改名需8废铁，留空免费重置",
    "Archive: %d/%d   Junk: %u": "保管库:%d/%d  废铁:%u",
    "150 J + rename. Reclaim Day 2": "150废铁送改名，第2天取回",
    "Archived: %d/%d   %s": "已保管:%d/%d  %s",
    "Unclaimed gear stays across EX.": "未取回装备可跨EX周目保留",
    "Archive after EX: %d/%d slots": "继承后保管库: %d/%d 格",
    "Free: Day 1. Reg & CB: Day 2.": "免费组第1天，其余第2天领",
    "Save new name for %u Junk?": "花 %u 废铁保存新名称？",
    "Reset name to default (free)?": "免费恢复为默认名称？",
    "Add a free nickname now?": "现在要免费取个昵称吗？",
    "Register %s for EX (%u Junk)?": "登记 %s 供EX继承（%u废铁）？",
    "Reclaim %s for free?": "免费取回 %s？",
    "Rename canceled (0 Junk)": "已取消改名（未扣费）",
    "Registered for EX": "已登记供EX继承",
    "Could not register": "无法登记",
    "Already registered for EX": "该装备已登记EX继承",
    "Wayne Archive full (64/64)": "保管库已满（64/64）",
    "Not enough Junk (need 150)": "废铁不足（需要150）",
    "Archive is empty": "保管库为空",
    "Opens on Day 2 with Wayne's storage": "第2天威恩仓库开放后可取",
    "Item not found": "未找到该装备",
    "Already using default name": "已是默认名称",
    "Name reset to default (free)": "已免费恢复默认名称",
    "Name unchanged (0 Junk)": "名称未变（未扣费）",
    "Nickname limit reached (%d)": "昵称数已达上限（%d）",
    "Need %u Junk to rename": "改名需 %u 废铁",
    "Nickname table full": "昵称记录已满",
    "Renamed for %u Junk": "已改名（消耗 %u 废铁）",
    "Renamed (free)": "已免费改名",
    "Already registered for EX (0 Junk)": "已登记EX继承（未扣费）",
    "Chrysler gear is already protected free": "大厦装备已默认免费保留",
    "Wayne Archive full (%d/%d)": "保管库已满（%d/%d）",
    "Need %u Junk to register": "登记需 %u 废铁",
    "Registered for EX (%u Junk)": "已登记EX（消耗 %u 废铁）",
    "Archive entry not found": "未找到保管记录",
    "Available on Day 2 when Wayne opens storage": "第2天仓库开放后可取回",
    "Equipment table full (128/128)": "装备栏数据已满（128/128）",
    "Bag and Wayne storage are full": "背包与威恩仓库都已满",
    "Reclaimed to %s (free)": "已免费取回至%s",

    # --- Phone Calls native prompt ---
    "Stay on the line?": "要继续听电话吗？",
    "Yes": "是",
    "No": "否",

    # --- Bestiary & 3D Viewer native UI (pe_collection / pe_viewer) ---
    "%s   %d / %d   Junk %u": "%s  %d/%d  废铁 %u",
    "%s  HP %u  Def %u  Kills %u": "%s HP %u 防 %u 击杀 %u",
    "5 kills": "击杀5只",
    "defeat": "击败",
    "Animation": "动作",
    "Form": "形态",
    "Front view": "正面视角",
    "Paused": "已暂停",
    "Playing": "播放中",
    "Drop: %s": "掉落: %s",
    "Steal: %s": "偷盗: %s",
    "Loot": "掉落",
    "loot": "掉落",
    "weaknesses": "弱点",
    "Weak: %s   Strong: %s": "弱点: %s  抗性: %s",
    "Weaknesses: Scan, %s or %u Junk": "弱点: 侦查/%s 或 %u 废铁",
    "Loot: %u Junk": "掉落: %u 废铁",
    "Loot: 15 kills or %u Junk": "掉落: 击杀15只或 %u 废铁",
    "Need %u Junk (have %u)": "需 %u 废铁（现有 %u）",
    "Learn its %s for %u Junk?": "查%s需 %u 废铁，确认？",
    "Learned its %s   Junk %u": "已解锁%s  废铁 %u",
    "None": "无",
    "none": "无",
    "nothing": "无",
    "Not met yet": "尚未遭遇",
    "Not met yet: defeat one to learn about it": "尚未遭遇：击败一次即可收录",
    "Not observed yet: encounter this mutation in EX or Chrysler combat": "尚未目击：在EX或大厦战斗中遭遇",
    "Up Down: Pick   L1 R1: Area": "上下:选择  L1 R1:区域",
    "Left Right: Turn   Triangle: View": "左右:旋转  三角:全屏",
    "Left Right: Turn   Triangle: Back": "左右:旋转  三角:返回",
    "Square: Pause   Start: Front view": "方块:暂停  Start:正面",
    "L2 R2: Animation": "L2 R2:切换动作",
    "L2 R2: Info   %u / %u": "L2 R2:翻页  %u / %u",
    "Select: Form": "Select:切形态",
    "X: Buy   Select: Form": "X:购买情报  Select:形态",
    "Meet it first": "请先遭遇该怪物",
    "Everything about it is known": "全部情报已解锁",
    "Load a game first (Junk comes from it)": "请先载入存档",
    "Turn on Junk economy to buy": "请先开启废铁模式",
    "heat": "火",
    "frost": "冰",
    "cyanide": "毒",
    "acid": "酸",
    "tranq": "眠",

    # --- Bestiary sections ---
    "Day 1": "第1天",
    "Day 2": "第2天",
    "Day 3": "第3天",
    "Day 4": "第4天",
    "Days 4-5": "第4-5天",
    "late addition": "终章",
    "Chrysler (EX)": "克莱斯勒大厦",

    # --- Bestiary creature names (49 unique) ---
    "Eve (stage)": "夏娃（舞台）",
    "Eve": "夏娃",
    "Rat": "变异鼠",
    "Yellow Rat": "黄鼠",
    "Grey Rat": "灰鼠",
    "Gold Rat": "金鼠",
    "Giant Rat": "巨鼠",
    "Ratman": "鼠人",
    "Parrot": "变异鹦鹉",
    "Bird": "变异鸟",
    "Blackbird": "乌鸦",
    "Frog": "变异蛙",
    "Alligator": "巨鳄",
    "Snake": "变异蛇",
    "Green Snake": "绿蛇",
    "Red Snake": "红蛇",
    "Monkey": "变异猴",
    "Plant": "食人花",
    "Bear": "变异熊",
    "Worm": "巨虫",
    "Spider": "变异蜘蛛",
    "Gold Spider": "金蜘蛛",
    "Giant Spider": "巨蜘蛛",
    "Dogman": "犬人",
    "Giant Dogman": "巨犬人",
    "Sheeva": "席娃",
    "Slime": "粘液怪",
    "Giant Slime": "巨粘液怪",
    "Fly": "变异蝇",
    "Spawn": "幼体",
    "Cat": "变异猫",
    "Bat": "变异蝙蝠",
    "Mole": "变异鼹鼠",
    "Centipede": "巨蜈蚣",
    "Lizard": "变异蜥蜴",
    "Armadillo": "穿山甲",
    "Dinosaur": "恐龙",
    "Pterodactyl": "翼龙",
    "Scorpion": "巨蝎",
    "Triceratops": "三角龙",
    "Tyrannosaur": "暴龙",
    "Crab": "巨蟹",
    "Ultimate Being": "究极生命体",
    "Monster Box": "宝箱怪",
    "Cockroach": "巨蟑螂",
    "Squirrel": "松鼠",
    "Small Bee": "小蜂",
    "Large Bee": "大蜂",
    "Queen Bee": "蜂后",
}

# Bestiary drop & steal item-rate strings (auto-translated from pe_collection_data.h)
_BESTIARY_ITEMS_ZH = {
    "nothing": "无",
    "Revive": "复活药",
    "Medicine 1": "回复药1",
    "Medicine 2": "回复药2",
    "Medicine 3": "回复药3",
    "Medicine 4": "回复药4",
    "Full Cure": "全回复",
    "Ammo 6": "弹药+6",
    "Ammo 15": "弹药+15",
    "Ammo 30": "弹药+30",
    "Rocket": "火箭弹",
    "Cure P": "解毒药",
    "Cure M": "解麻药",
    "Cure D": "解暗药",
    "Cure C": "解乱药",
    "Junk": "废铁",
    "Tool": "工具",
    "Super Tool": "超级工具",
    "Offense 1": "攻击+1",
    "Offense 2": "攻击+2",
    "Defense 1 29": "防御+1",
    "Defense 2": "防御+2",
    "Range 1": "射程+1",
    "Range 2": "射程+2",
    "Bullet Cap 1": "装弹+1",
    "Cr Evade 1": "爆防+1",
    "Pe 1": "PE+1",
    "Pe 3": "PE+3",
    "Kv Vest 1": "Kv防弹衣1",
    "B Vest 1": "B防弹衣1",
    "Sg550": "SG550",
    "M9 2": "M9-2",
    "M8000": "M8000",
    "At4": "AT4",
    "Chrysler Key1": "大厦钥匙1",
    "Chrysler Key2": "大厦钥匙2",
    "Chrysler Key3": "大厦钥匙3",
    "Chrysler Key5": "大厦钥匙5",
    "Chrysler Key6": "大厦钥匙6",
    "Chrysler Key7": "大厦钥匙7",
}


def _tr_drop_part(part: str) -> str:
    m = re.fullmatch(r"(.+?)\s+(\d+%)", part.strip())
    if m:
        item, pct = m.group(1), m.group(2)
        return f"{_BESTIARY_ITEMS_ZH[item]} {pct}"
    return _BESTIARY_ITEMS_ZH[part.strip()]


for _raw_loot in [
    "Ammo 15 50%, Ammo 30 50%", "Ammo 15 80%, Tool 20%", "Ammo 15 90%, Ammo 30 10%",
    "Ammo 15 90%, Cure M 10%", "Ammo 15 90%, Medicine 1 10%", "Ammo 15 90%, Medicine 2 10%",
    "Ammo 15 90%, Medicine 3 10%", "Ammo 30", "Ammo 30 66%, Revive 34%",
    "Ammo 30 80%, Medicine 4 20%", "Ammo 30 90%, Offense 1 10%", "Ammo 30 90%, Revive 10%",
    "Ammo 6", "Ammo 6 50%, Ammo 15 50%", "Ammo 6 50%, Cure M 50%", "Ammo 6 50%, Medicine 1 50%",
    "Ammo 6 50%, Medicine 2 50%", "Ammo 6 80%, Cure P 20%", "Ammo 6 80%, nothing 20%",
    "Ammo 6 90%, Ammo 15 10%", "Ammo 6 90%, Ammo 30 10%", "Ammo 6 90%, Cure P 10%",
    "Ammo 6 90%, Medicine 1 10%", "Ammo 6 90%, nothing 10%", "Ammo 6 99%, Offense 1 1%",
    "At4", "B Vest 1", "Bullet Cap 1 50%, Cr Evade 1 50%",
    "Chrysler Key1", "Chrysler Key2 50%, Revive 50%", "Chrysler Key3",
    "Chrysler Key5", "Chrysler Key6", "Chrysler Key7",
    "Cure C 80%, Revive 20%", "Cure D 90%, Ammo 6 10%", "Cure D 95%, Medicine 3 5%",
    "Cure M", "Cure M 90%, Ammo 15 10%", "Cure M 90%, Medicine 1 10%",
    "Cure M 90%, Medicine 3 10%", "Cure M 95%, Revive 5%", "Cure P",
    "Cure P 80%, Medicine 1 20%", "Cure P 80%, Medicine 2 20%", "Cure P 90%, Ammo 6 10%",
    "Defense 1 29 66%, Ammo 15 34%", "Defense 1 29 80%, Defense 2 20%",
    "Defense 1 29 90%, Tool 10%", "Junk 66%, Medicine 2 34%", "Junk 80%, Medicine 3 20%",
    "Junk 90%, Medicine 1 10%", "Junk 90%, Medicine 2 10%", "Junk 90%, Medicine 4 10%",
    "Kv Vest 1", "M8000", "M9 2", "Medicine 1 80%, Medicine 2 20%",
    "Medicine 1 90%, Cure D 10%", "Medicine 1 90%, Medicine 3 10%",
    "Medicine 1 90%, nothing 10%", "Medicine 1 99%, Offense 2 1%",
    "Medicine 2 66%, nothing 34%", "Medicine 2 80%, Cure D 20%",
    "Medicine 2 80%, Cure M 20%", "Medicine 2 80%, nothing 20%",
    "Medicine 2 90%, Ammo 15 10%", "Medicine 2 90%, Cure M 10%",
    "Medicine 2 90%, Cure P 10%", "Medicine 2 90%, Junk 10%",
    "Medicine 2 90%, Medicine 4 10%", "Medicine 2 95%, Revive 5%",
    "Medicine 3 90%, Cure M 10%", "Medicine 3 90%, Medicine 4 10%",
    "Medicine 3 90%, Range 2 10%", "Medicine 3 95%, Revive 5%",
    "Medicine 4", "Medicine 4 80%, Ammo 30 20%", "Medicine 4 80%, Revive 20%",
    "Medicine 4 90%, Full Cure 10%", "Medicine 4 90%, Revive 10%",
    "Offense 1 50%, Cr Evade 1 50%", "Offense 1 50%, Defense 1 29 50%",
    "Pe 1 80%, Pe 3 20%", "Range 1 80%, Bullet Cap 1 20%",
    "Revive 90%, Medicine 1 10%", "Sg550", "Super Tool", "Tool",
    "nothing 66%, Medicine 4 34%", "nothing 80%, Ammo 15 20%",
    "nothing 80%, Ammo 30 20%", "nothing 80%, Medicine 2 20%",
    "nothing 80%, Medicine 3 20%", "nothing 80%, Medicine 4 20%",
    "nothing 80%, Range 2 20%", "nothing 80%, Rocket 20%",
    "nothing 90%, Ammo 30 10%", "nothing 90%, Cure M 10%",
    "nothing 90%, Revive 10%", "nothing 95%, Defense 1 29 5%",
    "nothing 95%, Medicine 3 5%", "nothing 95%, Medicine 4 5%",
    "nothing 95%, Revive 5%", "nothing 99%, Offense 1 1%", "nothing 99%, Revive 1%",
]:
    MOD_UI_ZH[_raw_loot] = ", ".join(_tr_drop_part(p) for p in _raw_loot.split(","))

# Pre-formatted strings emitted directly via snprintf before pe_catalog_view_text():
# 1) "Effects a-b/c" for c in 0..10
MOD_UI_ZH["Effects 0-0/0"] = "效果格 0-0/0"
for total in range(1, 11):
    for top in range(1, total + 1):
        last = min(total, top + 3)
        MOD_UI_ZH[f"Effects {top}-{last}/{total}"] = f"效果格 {top}-{last}/{total}"
        if last > top:
            for l2 in range(top, last):
                MOD_UI_ZH[f"Effects {top}-{l2}/{total}"] = f"效果格 {top}-{l2}/{total}"

# 2) Common formatted prices "<N> Junk" and "<N> Junk +Tool"
for price in [0, 5, 7, 8, 9, 10, 12, 15, 20, 21, 22, 24, 25, 27, 30, 40, 50, 56, 60, 64, 70, 72, 80, 100]:
    MOD_UI_ZH[f"{price} Junk"] = f"{price} 废铁"
    MOD_UI_ZH[f"{price} Junk +Tool"] = f"{price} 废铁 +工具"


def fnv1a(s: str) -> int:
    h = 0x811C9DC5
    for b in s.encode("utf-8"):
        h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return h


def printf_specs(s: str) -> list[str]:
    return re.findall(r"%(?:%|[+\- #0]*\d*(?:\.\d*)?[hljztL]*[diuoxXfFeEgGaAcspn])", s)


def encode_ps1(text: str, cjk_map: dict[str, int]) -> tuple[bytes, list[str]]:
    out = bytearray()
    missing = []
    for ch in text:
        if ch in ASCII_TO_CODE:
            out.append(ASCII_TO_CODE[ch])
        elif ch in cjk_map:
            idx = cjk_map[ch]
            out.extend((0xF1, 0xC5, idx // 240, idx % 240))
        else:
            missing.append(ch)
    out.append(0xFF)
    return bytes(out), missing


def measure_ps1_line(line: str) -> int:
    width = 0
    for ch in line:
        if ch in ASCII_TO_CODE:
            code = ASCII_TO_CODE[ch]
            width += BOX_ADVANCE[code]
        else:
            width += 12
    return width


def encode_map_page(lines: list[str], tail: bytes, cjk_map: dict[str, int], centre: int = 140) -> tuple[bytes, list[str]]:
    """Center each line with 7px spaces (0x0F) relative to pen start x=20 (screen middle x=160 -> 140)."""
    out = bytearray()
    missing: list[str] = []
    step = BOX_ADVANCE[0x0F]
    for li, line in enumerate(lines):
        if li:
            out.append(0xF7)
        if not line:
            continue
        drawn = measure_ps1_line(line)
        pad_spaces = max(0, (2 * centre - drawn + step) // (2 * step))
        out.extend(b"\x0F" * pad_spaces)
        for ch in line:
            if ch in ASCII_TO_CODE:
                out.append(ASCII_TO_CODE[ch])
            elif ch in cjk_map:
                idx = cjk_map[ch]
                out.extend((0xF1, 0xC5, idx // 240, idx % 240))
            else:
                missing.append(ch)
    out.extend(tail)
    out.append(0xFF)
    return bytes(out), missing


def validate_pelg_v4(data: bytes) -> None:
    """Faithful Python replica of pe_lang_pack_parse() in mods/pe_lang/pe_lang_pack.c."""
    size = len(data)
    assert size >= 112 and data[:4] == b"PELG"
    ver, count, text_off = struct.unpack_from("<III", data, 4)
    assert ver == 4
    text_end, glyphs, rec_sz, zero = struct.unpack_from("<IIII", data, 64)
    assert rec_sz == 76 and zero == 0
    letters_at, letters = struct.unpack_from("<II", data, 80)
    stretches_at, stretches, pool, widths_at, names_at, names = struct.unpack_from("<IIIIII", data, 88)

    assert stretches <= 57600 and stretches_at <= size and stretches_at % 4 == 0
    after = stretches_at + (stretches + 1) * 4 + pool * 4
    widths_end = after + (glyphs if widths_at else 0)
    assert after <= size and (not widths_at or widths_at == after)
    assert widths_end <= size and names_at >= widths_end and names_at - widths_end <= 3 and names_at % 4 == 0
    assert size - names_at == names * 4

    # Check letter table
    PE_LANG_LETTER_SIZE = 80
    table_end = letters_at + letters * PE_LANG_LETTER_SIZE
    assert letters_at <= stretches_at and table_end <= stretches_at and stretches_at - table_end <= 3

    # Check CJK table
    assert text_end <= letters_at and letters_at - text_end == glyphs * 76

    # Check entry table & every text entry
    assert text_off >= 112 + count * 8 and text_off <= text_end
    prev_h = -1
    for i in range(count):
        h, at = struct.unpack_from("<II", data, 112 + i * 8)
        assert i == 0 or h > prev_h, f"Unsorted/dup hash at {i}"
        prev_h = h
        end = struct.unpack_from("<II", data, 112 + (i + 1) * 8)[1] if i + 1 < count else (text_end - text_off)
        assert (i != 0 or at == 0) and at < end and end <= text_end - text_off
        p = data[text_off + at : text_off + end]
        # valid_text()
        j = 0
        n = len(p)
        ok = False
        while j < n:
            c = p[j]; j += 1
            if c == 0xFF:
                ok = (j == n); break
            if c == 0xF9:
                ok = (j + 1 == n and p[j] == 0xFF); break
            if c < 0xF1 or c in (0xF7, 0xF8, 0xFA):
                continue
            if c == 0xF1:
                assert n - j >= 3 and p[j] in (0xC5, 0xC6) and p[j+1] < 240 and p[j+2] < 240
                idx = p[j+1] * 240 + p[j+2]
                assert idx < (glyphs if p[j] == 0xC5 else stretches)
                j += 3
            elif c == 0xFB:
                assert j < n and p[j] <= 9
                sub = p[j]; j += 1
                if sub in (7, 9):
                    assert j < n
                    if sub == 9:
                        assert 1 <= p[j] <= 7
                    j += 1
            elif c in (0xFC, 0xFD):
                assert j < n
                j += 1
            else:
                raise AssertionError(f"Invalid opcode 0x{c:02X} in entry {i}")
        assert ok, f"Entry {i} (hash 0x{h:08X}) failed valid_text"
    print(f"PELG v4 VALIDATION PASSED: {count} entries, {size} bytes, 100% compliant!")


# Hand-crafted 11x11 (ink strictly in x=0..10, y=0..10; (+1,+1) drop shadow fills col/row 11)
# to match the 1,364/1,387 original patch font glyphs with zero baseline mismatch or clipped shadow.
HAND_GLYPHS_11: dict[str, list[str]] = {
    "悉": [
        "     ####  ",
        " ####      ",
        "  #  #  #  ",
        "   # # #   ",
        "###########",
        "  #  #  #  ",
        " #   #   # ",
        "     #     ",
        " # # #   # ",
        " # #    # #",
        "#   ##### #",
    ],
    "惧": [
        " #  ###### ",
        " #  #    # ",
        " #  ###### ",
        "# ###    # ",
        "# # ###### ",
        "# # #    # ",
        "# # ###### ",
        "  # #    # ",
        "  #########",
        "  #  #   # ",
        "  # #     #",
    ],
    "熟": [
        "  #    #   ",
        "#####  #   ",
        " # #  #### ",
        " ###   # # ",
        "  #   ## # ",
        "##### #  # ",
        "  #  ##  ##",
        "  #  #   # ",
        " #   #     ",
        "# # #  #  #",
        "#  #   #  #",
    ],
    "陷": [
        "     #     ",
        "####  #### ",
        "#  # #   # ",
        "# #   # #  ",
        "#  #  #### ",
        "#  # #   # ",
        "#  # # ### ",
        "# #  #   # ",
        "###  # ### ",
        "#    #   # ",
        "#    ##### ",
    ],
    "舞": [
        "  #        ",
        " ######### ",
        "# # # # #  ",
        " ######### ",
        "  # # # #  ",
        "###########",
        " #### #### ",
        "#  #  #  # ",
        " ###  ###  ",
        "  #  ##### ",
        "##     #   ",
    ],
    "厦": [
        "###########",
        " #    #    ",
        " # ####### ",
        " # #     # ",
        " # ####### ",
        " # #     # ",
        " # ####### ",
        " # ####### ",
        " #  #   #  ",
        "#  ### #   ",
        "# ##  ###  ",
    ],
    "蝎": [
        "  #  ##### ",
        "  #  #   # ",
        "  #  ##### ",
        "#### #   # ",
        "# # # #### ",
        "# # #  #   ",
        "#### ##### ",
        "  #  # # # ",
        "  # #  # # ",
        "#### # # # ",
        "#  # ### # ",
    ],
    "戴": [
        "   #   #  #",
        " ##### # # ",
        "   #   #   ",
        "###########",
        " ####  #   ",
        " #  #  # # ",
        " ####   ## ",
        " #  #   #  ",
        "###### ##  ",
        "  # # #  ##",
        " #   #   ##",
    ],
    "扣": [
        "  #        ",
        "  #  ##### ",
        "#### #   # ",
        "  #  #   # ",
        "  #  #   # ",
        "  ## #   # ",
        "###  #   # ",
        "  #  #   # ",
        "  #  #   # ",
        "  #  ##### ",
        " ##  #   # ",
    ],
    "操": [
        "  #   ###  ",
        "  #   # #  ",
        "####  ###  ",
        "  #  ## ## ",
        "  #  #   # ",
        "  ## ## ## ",
        "###   ###  ",
        "  #  ##### ",
        "  #   # #  ",
        "  #  # # # ",
        " ## #  #  #",
    ],
    "昵": [
        "     ##### ",
        "###  #   # ",
        "# #  ##### ",
        "# #  #   # ",
        "# #  #  ## ",
        "# #  # #   ",
        "###  ###   ",
        "     #  # #",
        "     #  # #",
        "    #   # #",
        "    #    ##",
    ],
    "栏": [
        "  #  #   # ",
        "  #   # #  ",
        "#####  #   ",
        "  #  ##### ",
        " ###   #   ",
        " ## #  #   ",
        "# #  ##### ",
        "# #    #   ",
        "  #  ##### ",
        "  #  #   # ",
        "  # #######",
    ],
    "览": [
        "  # # #  # ",
        "  # # #### ",
        "  # #   #  ",
        "  # # #  # ",
        "  # #  ##  ",
        " ######### ",
        " #       # ",
        " #  # #  # ",
        "    # #    ",
        "   #   #  #",
        " ##     ###",
    ],
    "词": [
        " #  ###### ",
        "  #      # ",
        "         # ",
        "### #####  ",
        "  #      # ",
        "  # #### # ",
        "  # #  # # ",
        "  # #  # # ",
        "  # #### # ",
        "  ##     # ",
        "  #    ### ",
    ],
    "跨": [
        "####   #   ",
        "#  # ##### ",
        "####  # #  ",
        "  #  ##### ",
        "# # ##   ##",
        "# #  ##### ",
        "###   #    ",
        "  #  ##### ",
        "  #     #  ",
        " ###  ###  ",
        "## #    ## ",
    ],
    "辑": [
        "  #  ##### ",
        "##### #  # ",
        " # # ##### ",
        "#  #  #  # ",
        "##### #### ",
        "  #   #  # ",
        "  ##  #### ",
        "####  #  # ",
        "  #  ######",
        "  #      # ",
        "  #      # ",
    ],
    "领": [
        "  #  ######",
        " # #    #  ",
        "#   # #####",
        " ###  #   #",
        "  #   # # #",
        "##### # # #",
        "   #  # # #",
        "  #   # # #",
        " # #   # # ",
        "  #   #   #",
        "     #    #",
    ],
}


def synthesize_glyph_76(ch: str) -> bytes:
    """Build an 11x11 ink + (+1,+1) drop-shadow 12x12 glyph matching the 1,364/1,387 original patch glyphs.
    Uses HAND_GLYPHS_11 where available; otherwise collapses SimSun 12px EBDT from 12 rows to 11 rows
    (dropping an identical adjacent row if present, else the minimum-difference interior row) so ink
    strictly stays within x=0..10, y=0..10 and row/col 11 always hold the full drop shadow."""
    grid = [[0] * 12 for _ in range(12)]
    if ch in HAND_GLYPHS_11:
        rows_s = HAND_GLYPHS_11[ch]
        assert len(rows_s) == 11 and all(len(r) == 11 for r in rows_s), f"Invalid HAND_GLYPHS_11 for {ch!r}"
        pts = [(x, y) for y in range(11) for x in range(11) if rows_s[y][x] != " "]
    else:
        from PIL import Image, ImageDraw, ImageFont
        font_path = Path(r"C:\Windows\Fonts\simsun.ttc")
        if not font_path.exists():
            raise RuntimeError(f"Font not found for synthesizing missing glyph {ch!r}: {font_path}")
        font = ImageFont.truetype(str(font_path), 12)
        img = Image.new("L", (16, 16), 0)
        draw = ImageDraw.Draw(img)
        draw.fontmode = "1"
        draw.text((0, 0), ch, fill=255, font=font)
        bbox = img.getbbox()
        if not bbox:
            raise RuntimeError(f"Rendered empty glyph for {ch!r}")
        ox = -bbox[0] if bbox[2] > 11 else 0
        oy = -bbox[1]
        h = bbox[3] - bbox[1]
        raw_rows = [
            [1 if (0 <= x - ox < 16 and 0 <= y - oy < 16 and img.getpixel((x - ox, y - oy)) >= 128) else 0 for x in range(11)]
            for y in range(h)
        ]
        if len(raw_rows) > 11:
            # Prefer exact duplicate adjacent row; else minimum diff interior row (avoiding dense horizontal bars)
            dup = next((r for r in range(len(raw_rows) - 1) if raw_rows[r] == raw_rows[r + 1]), None)
            if dup is not None:
                drop = dup
            else:
                def row_cost(r: int) -> int:
                    c1 = sum(abs(raw_rows[r][x] - raw_rows[r - 1][x]) for x in range(11)) if r > 0 else 999
                    c2 = sum(abs(raw_rows[r][x] - raw_rows[r + 1][x]) for x in range(11)) if r < len(raw_rows) - 1 else 999
                    ink = sum(raw_rows[r])
                    return min(c1, c2) + (2 if ink >= 8 else 0)
                drop = min(range(1, len(raw_rows) - 1), key=row_cost)
            raw_rows.pop(drop)
        pts = [(x, y) for y in range(min(11, len(raw_rows))) for x in range(11) if raw_rows[y][x]]
    if not pts:
        raise RuntimeError(f"Rendered empty glyph for {ch!r}")
    for x, y in pts:
        grid[y][x] = 1
    for x, y in pts:
        if grid[y + 1][x + 1] == 0:
            grid[y + 1][x + 1] = 2
    out = bytearray(76)
    struct.pack_into("<I", out, 0, ord(ch))
    for y in range(12):
        for x in range(12):
            idx = y * 12 + x
            val = grid[y][x]
            if idx & 1:
                out[4 + idx // 2] |= (val << 4)
            else:
                out[4 + idx // 2] |= val
    return bytes(out)


def remap_cjk_indices(raw: bytes, idx_map: dict[int, int]) -> bytes:
    """Remap F1 C5 <hi> <lo> CJK dictionary indices inside a valid PELG v4 text entry."""
    out = bytearray(raw)
    j = 0
    n = len(out)
    while j < n:
        c = out[j]
        j += 1
        if c == 0xFF:
            break
        if c == 0xF9:
            break
        if c < 0xF1 or c in (0xF7, 0xF8, 0xFA):
            continue
        if c == 0xF1:
            kind = out[j]
            if kind == 0xC5:
                old_idx = out[j + 1] * 240 + out[j + 2]
                new_idx = idx_map[old_idx]
                out[j + 1] = new_idx // 240
                out[j + 2] = new_idx % 240
            j += 3
        elif c == 0xFB:
            sub = out[j]
            j += 1
            if sub in (7, 9):
                j += 1
        elif c in (0xFC, 0xFD):
            j += 1
    return bytes(out)


def main() -> int:
    parser = argparse.ArgumentParser(description="Inject zh-Hans mod/ui and dlg/MAP entries into Parasite-Eve-Chinese-Simplified.pelang.")
    parser.add_argument("--apply", action="store_true", help="Write changes to the target .pelang file (otherwise dry-run)")
    parser.add_argument("--game-dir", type=Path, default=_default_game_dir(), help="Parasite Eve PC directory (default: $PE_GAME_DIR or repo/game root)")
    parser.add_argument("--pelang", type=Path, default=None, help="Override target .pelang path")
    parser.add_argument("--backup", type=Path, default=None, help="Override original .pelang backup path")
    args = parser.parse_args()

    dry_run = not args.apply
    pelang_path = args.pelang or (args.game_dir / "lang" / "Parasite-Eve-Chinese-Simplified.pelang")
    backup_path = args.backup or (args.game_dir / "rom" / "Parasite-Eve-Chinese-Simplified.pelang.orig.bak")
    src_path = backup_path if backup_path.exists() else pelang_path
    with zipfile.ZipFile(src_path, "r") as z:
        tb = z.read("text.bin")
        pictures = z.read("pictures.bin")
        readme = z.read("readme.txt")

    # Parse existing text.bin
    ver, count, text_off = struct.unpack_from("<III", tb, 4)
    cjk_off, glyphs, rec_sz, zero = struct.unpack_from("<IIII", tb, 64)
    let_off, let_cnt = struct.unpack_from("<II", tb, 80)
    str_off, str_cnt, pool, wid_off, nam_off, nam_cnt = struct.unpack_from("<IIIIII", tb, 88)

    # Validate existing first
    validate_pelg_v4(tb)

    # Extract existing CJK records keyed by character
    old_cjk_recs: dict[str, tuple[int, bytes]] = {}
    for i in range(glyphs):
        rec = tb[cjk_off + i * 76 : cjk_off + (i + 1) * 76]
        cp = struct.unpack_from("<I", rec, 0)[0]
        old_cjk_recs[chr(cp)] = (i, rec)

    # Check if any MOD_UI_ZH or MAP_TEXT_ZH strings need new CJK glyphs synthesized
    need_chars: set[str] = set()
    for en, zh in MOD_UI_ZH.items():
        if printf_specs(en) != printf_specs(zh):
            raise RuntimeError(f"Printf mismatch: {en!r} vs {zh!r}")
        for ch in zh:
            if ch not in ASCII_TO_CODE and ch not in old_cjk_recs:
                need_chars.add(ch)
    for key, (lines, _tail) in MAP_TEXT_ZH.items():
        for line in lines:
            for ch in line:
                if ch not in ASCII_TO_CODE and ch not in old_cjk_recs:
                    need_chars.add(ch)

    added_recs: dict[str, bytes] = {}
    for ch in sorted(need_chars):
        added_recs[ch] = synthesize_glyph_76(ch)
    if added_recs:
        print(f"Synthesizing {len(added_recs)} missing 12x12 SimSun glyphs: {''.join(sorted(added_recs))}")

    # Build final sorted CJK table & old->new index map
    all_chars = sorted(set(old_cjk_recs.keys()) | set(added_recs.keys()), key=ord)
    cjk_map: dict[str, int] = {}
    old_to_new: dict[int, int] = {}
    cjk_blob = bytearray()
    new_wid_blob = bytearray()
    for new_idx, ch in enumerate(all_chars):
        cjk_map[ch] = new_idx
        if ch in old_cjk_recs:
            old_idx, rec = old_cjk_recs[ch]
            old_to_new[old_idx] = new_idx
            cjk_blob.extend(rec)
            if wid_off:
                new_wid_blob.append(tb[wid_off + old_idx])
        else:
            cjk_blob.extend(added_recs[ch])
            if wid_off:
                new_wid_blob.append(12)
    new_glyphs = len(all_chars)

    # Encode all MOD_UI_ZH entries against the expanded CJK table
    missing_all = {}
    new_entries: dict[int, bytes] = {}
    for en, zh in MOD_UI_ZH.items():
        raw, miss = encode_ps1(zh, cjk_map)
        if miss:
            missing_all[en] = (zh, miss)
        else:
            key = f"mod/ui/{fnv1a(en):08x}"
            kh = fnv1a(key)
            if kh in new_entries:
                raise RuntimeError(f"Internal hash collision on {en!r} ({key})")
            new_entries[kh] = raw

    # Encode all MAP_TEXT_ZH entries + bank/fc4679c2 mapping
    map_bank_key = f"bank/{MAP_BANK_CRC:08x}"
    new_entries[fnv1a(map_bank_key)] = b"MAP\xFF"
    for key, (lines, tail) in MAP_TEXT_ZH.items():
        raw, miss = encode_map_page(lines, tail, cjk_map)
        if miss:
            missing_all[key] = (" / ".join(lines), miss)
        else:
            kh = fnv1a(key)
            if kh in new_entries:
                raise RuntimeError(f"Internal hash collision on {key!r}")
            new_entries[kh] = raw

    if missing_all:
        chars = sorted(set(c for _, m in missing_all.values() for c in m))
        print(f"GLYPH MISMATCHES ({len(chars)} unique): {''.join(chars)}")
        for en, (zh, m) in missing_all.items():
            print(f"  {en!r} -> {zh!r} (missing: {''.join(m)})")
        return 1

    print(f"ALL {len(MOD_UI_ZH)} mod/ui + {len(MAP_TEXT_ZH) + 1} dlg/MAP entries passed 100% glyph & printf validation!")

    # Load existing entries (and remap CJK indices if new glyphs were inserted)
    existing: dict[int, bytes] = {}
    for i in range(count):
        h, at = struct.unpack_from("<II", tb, 112 + i * 8)
        end = struct.unpack_from("<II", tb, 112 + (i + 1) * 8)[1] if i + 1 < count else (cjk_off - text_off)
        raw = tb[text_off + at : text_off + end]
        if added_recs:
            raw = remap_cjk_indices(raw, old_to_new)
        existing[h] = raw

    collisions = set(existing.keys()) & set(new_entries.keys())
    if collisions:
        print(f"Note: updating {len(collisions)} existing mod/ui entries (idempotent re-run).")

    merged = dict(existing)
    merged.update(new_entries)
    sorted_items = sorted(merged.items(), key=lambda kv: kv[0])

    new_count = len(sorted_items)
    new_text_off = 112 + new_count * 8
    idx_blob = bytearray()
    txt_blob = bytearray()
    for h, raw in sorted_items:
        idx_blob.extend(struct.pack("<II", h, len(txt_blob)))
        txt_blob.extend(raw)

    new_cjk_off = new_text_off + len(txt_blob)
    let_blob = tb[let_off : let_off + let_cnt * 80]
    new_let_off = new_cjk_off + len(cjk_blob)
    table_end = new_let_off + len(let_blob)
    pad1 = (4 - (table_end % 4)) % 4
    new_str_off = table_end + pad1

    str_size = (str_cnt + 1) * 4 + pool * 4
    str_blob = tb[str_off : str_off + str_size]
    wid_blob = bytes(new_wid_blob) if wid_off else b""
    new_wid_off = (new_str_off + str_size) if wid_off else 0
    widths_end = new_str_off + str_size + len(wid_blob)
    pad2 = (4 - (widths_end % 4)) % 4
    new_nam_off = widths_end + pad2
    nam_blob = tb[nam_off : nam_off + nam_cnt * 4]

    hdr = bytearray(tb[:112])
    struct.pack_into("<II", hdr, 8, new_count, new_text_off)
    struct.pack_into("<IIII", hdr, 64, new_cjk_off, new_glyphs, 76, 0)
    struct.pack_into("<II", hdr, 80, new_let_off, let_cnt)
    struct.pack_into("<IIIIII", hdr, 88, new_str_off, str_cnt, pool, new_wid_off, new_nam_off, nam_cnt)

    new_tb = bytes(hdr) + bytes(idx_blob) + bytes(txt_blob) + bytes(cjk_blob) + let_blob + (b"\x00" * pad1) + str_blob + wid_blob + (b"\x00" * pad2) + nam_blob
    validate_pelg_v4(new_tb)

    if dry_run:
        print("Dry run complete. Run with --apply to write .pelang.")
        return 0

    if not backup_path.exists():
        backup_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(pelang_path, backup_path)
        print(f"Backed up original .pelang to {backup_path}")

    tmp = pelang_path.with_suffix(".pelang.tmp")
    with zipfile.ZipFile(tmp, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("text.bin", new_tb)
        z.writestr("pictures.bin", pictures)
        z.writestr("readme.txt", readme)
    tmp.replace(pelang_path)
    print(f"Successfully updated {pelang_path} ({pelang_path.stat().st_size} bytes) with {len(MOD_UI_ZH)} mod/ui + {len(MAP_TEXT_ZH) + 1} dlg/MAP Chinese entries and {new_glyphs} glyphs (+{len(added_recs)} synthesized)!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
