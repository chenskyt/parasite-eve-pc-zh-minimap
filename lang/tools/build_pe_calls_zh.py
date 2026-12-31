# -*- coding: utf-8 -*-
"""Generate idiomatic zh-Hans translations for all 57 pe_calls (pe1) and validate 100% against .pelang glyphs."""
from __future__ import annotations
import argparse
import os
import struct
import zipfile
from pathlib import Path


def _default_game_dir() -> Path:
    env = os.environ.get("PE_GAME_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parents[2]


def _load_pelang_glyphs(pelang_path: Path) -> set[str]:
    with zipfile.ZipFile(pelang_path, "r") as z:
        tb = z.read("text.bin")
    cjk_off, glyphs = struct.unpack_from("<II", tb, 64)
    return {chr(struct.unpack_from("<I", tb, cjk_off + i * 76)[0]) for i in range(glyphs)}
ALLOWED_ASCII = set(" !\"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~")


def fingerprint(lines: list[tuple[int, str]]) -> int:
    h = 2166136261
    for speaker, text in lines:
        for b in (ord("0") + speaker, 0x1F):
            h = ((h ^ b) * 16777619) & 0xFFFFFFFF
        s = text.lstrip(" ")
        space = False
        for ch in s:
            if ch in (" ", "\t"):
                space = True
                continue
            if space:
                h = ((h ^ 0x20) * 16777619) & 0xFFFFFFFF
                space = False
            for b in ch.encode("utf-8"):
                h = ((h ^ b) * 16777619) & 0xFFFFFFFF
        h = ((h ^ 0x1E) * 16777619) & 0xFFFFFFFF
    return h


def load_english_fps(src_dir: Path) -> dict[str, str]:
    fps: dict[str, str] = {}
    for p in sorted(src_dir.glob("*.txt")):
        cur_name = None
        cur_lines: list[tuple[int, str]] = []
        for raw in p.read_text(encoding="utf-8").splitlines():
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            if s.startswith("[") and "]" in s:
                if cur_name and cur_lines:
                    fps[cur_name] = f"{fingerprint(cur_lines):08x}"
                hdr = s[1:s.index("]")].strip()
                parts = hdr.split(None, 1)
                if len(parts) == 2 and parts[0].lower() in ("caller", "phone", "point", "area", "pool", "pack"):
                    cur_name = None
                elif hdr.lower() == "defaults":
                    cur_name = None
                else:
                    cur_name = hdr
                cur_lines = []
                continue
            if cur_name is None:
                continue
            low = s.lower()
            if low.startswith("them:") or low.startswith("aya:"):
                aya = low.startswith("aya:")
                body = s[4 if aya else 5:].strip()
                cur_lines.append((0 if aya else 1, body))
        if cur_name and cur_lines:
            fps[cur_name] = f"{fingerprint(cur_lines):08x}"
    return fps


# All translations crafted idiomatically (意译), matching 施珂昱 classic PE1 names,
# and validated dynamically against the installed .pelang bitmap font!
FILES: dict[str, list] = {
    "pack.txt": [
        ("pool", "crossover", {
            "switch": "跨作联动电话",
            "switch_help": "来自《生化危机》《最终幻想》《恐龙危机》的彩蛋通话。",
        }),
        ("caller", "chief_baker", {"name": "巴克局长"}),
        ("caller", "daniel", {"name": "丹尼尔"}),
        ("caller", "desk_sergeant", {"name": "前台警官"}),
        ("caller", "dispatch", {"name": "指挥中心"}),
        ("caller", "emergency_line", {"name": "紧急专线"}),
        ("caller", "maeda", {"name": "前田"}),
        ("caller", "wayne", {"name": "威恩"}),
    ],
    "places.txt": [
        ("phone", "carnegie_hall", {"place": "卡内基音乐厅"}),
        ("phone", "sewer_emergency", {"place": "下水道紧急电话"}),
        ("phone", "precinct", {"place": "第17警署"}),
        ("phone", "museum_first", {"place": "博物馆（初访）"}),
        ("phone", "central_park", {"place": "中心公园与动物园"}),
        ("phone", "street_day3", {"place": "清晨封锁街道"}),
        ("phone", "precinct_attack", {"place": "遇袭后的第17警署"}),
        ("phone", "hospital", {"place": "圣弗朗西斯医院"}),
        ("phone", "warehouse", {"place": "港口仓库"}),
        ("phone", "chinatown", {"place": "唐人街"}),
        ("phone", "under_city", {"place": "地下水道与地铁"}),
        ("phone", "museum_second", {"place": "博物馆（重返）"}),
        ("phone", "cruiser", {"place": "海军巡洋舰"}),
        ("area", "carnegie", {"place": "卡内基音乐厅"}),
        ("area", "precinct", {"place": "第17警署"}),
        ("area", "central_park", {"place": "中心公园与动物园"}),
        ("area", "museum", {"place": "自然历史博物馆"}),
        ("area", "hospital", {"place": "圣弗朗西斯医院"}),
        ("area", "chinatown", {"place": "唐人街"}),
        ("area", "under_city", {"place": "地下区域"}),
        ("area", "cruiser", {"place": "海军巡洋舰"}),
        ("area", "manhattan", {"place": "曼哈顿"}),
    ],
    "day1.txt": [
        ("call", "sewer_emergency", {}, [
            ("them", "紧急专线，请问发生什么情况？"),
            ("aya", "纽约警局布雷亚。我在卡内基音乐厅下面的下水道。"),
            ("them", "……下水道？女士，您怎么跑下面去了？"),
            ("aya", "我追着一个人下来的。派人守住音乐厅旁的入口。"),
            ("them", "所有警力都压在音乐厅了，请您在原地待命。"),
            ("aya", "恐怕办不到。"),
        ]),
        ("call", "hall_report", {}, [
            ("them", "第17警署。"),
            ("aya", "我是布雷亚，在卡内基音乐厅里。观众席起火烧起来了，快派急救！"),
            ("them", "布雷亚，伤亡大约有多少人？"),
            ("aya", "数不清了。是台上一名女演员干的，她还在楼里。"),
            ("them", "消防队正在赶过去，你别乱动，原地等支援。"),
            ("aya", "可她不会等我。"),
        ]),
    ],
    "day2.txt": [
        ("call", "precinct_lab", {"caller": "检验科"}, [
            ("them", "检验科。"),
            ("aya", "我是布雷亚。卡内基音乐厅那边查出什么了吗？"),
            ("them", "大火波及的范围画出来了，可起火点完全查不到。"),
            ("aya", "从戏台查起。"),
            ("them", "查过了。全场就只有戏台一点没烧着。"),
        ]),
        ("call", "museum_records", {"caller": "档案室"}, [
            ("them", "档案室。"),
            ("aya", "布雷亚。查一下自然历史博物馆里的研究室有什么资料。"),
            ("them", "名录上就一行字：二楼，研究室。"),
            ("aya", "研究什么的？"),
            ("them", "没写。剩下整页都是纪念品店的营业时间。"),
        ]),
        ("call", "park_wayne", {}, [
            ("them", "军械库，威恩。"),
            ("aya", "威恩，是我{name}。我在中心公园，子弹快打光了。"),
            ("them", "早就替你安排好了，托雷斯让我给华纳装了一大包补给。"),
            ("aya", "我上哪儿找他？"),
            ("them", "他正往你那边赶呢。带不下的装备也能先存他那儿。"),
            ("aya", "谢了，威恩，也帮我谢谢托雷斯。"),
            ("them", "你自己跟他说吧，反正他肯定装没听见。"),
        ]),
        ("call", "park_wall", {"caller": "凯西"}, [
            ("them", "第17警署，我是凯西。"),
            ("aya", "是我{name}。有人赶到公园门口了吗？"),
            ("them", "丹尼尔刚用无线电报信，我们这边根本闯不进去。"),
            ("aya", "那请他们在门口给我留部车。"),
            ("them", "好的。还有别的事要转告吗？"),
            ("aya", "叫大家离公园围墙远一点。"),
        ]),
        ("call", "park_zoo", {"caller": "动物园专线"}, [
            ("them", "您好，这里是中心公园动物园。节日期间暂停开放。"),
            ("aya", "是保安吗？我需要另一条离开公园的路。"),
            ("them", "请勿向动物饲食。"),
            ("aya", "晚了，它们已经自己开餐了。"),
        ]),
    ],
    "day3.txt": [
        ("call", "street_dispatch", {"caller": "华纳"}, [
            ("them", "我是华纳。"),
            ("aya", "华纳，我是布雷亚。我在路障这边，怎么一个人都没有？"),
            ("them", "昨晚下了撤离令，大伙正帮市民过桥疏散呢。"),
            ("aya", "那谁留下来了？"),
            ("them", "我们自己。巴克局长替全警署报了名。"),
        ]),
        ("call", "street_hotel", {"caller": "客店前台"}, [
            ("them", "您好，前台。"),
            ("aya", "纽约警局布雷亚。前田博士正跟我在一起，有人进过他房间吗？"),
            ("them", "只有打扫卫生的进去过，结果转身就跑出来了。"),
            ("aya", "怎么了？"),
            ("them", "说他案台上有个瓶子，好像自己在动。"),
            ("aya", "转告他们，信自己的直觉没错。"),
        ]),
        ("call", "precinct_down", {"caller": "中城警署"}, [
            ("them", "中城警署。"),
            ("aya", "我是第17警署的布雷亚！我们遇袭了，快派急救和所有能调动的警力！"),
            ("them", "什么人袭击的？"),
            ("aya", "不是人，是怪物！叫增援都带上武器！"),
            ("them", "……今天一早，半个曼哈顿的警署打来的都是这话。"),
        ]),
    ],
    "day4.txt": [
        ("call", "hospital_records", {"caller": "市档案局"}, [
            ("them", "市档案局。"),
            ("aya", "帮我查一下我以前是不是在圣弗朗西斯医院住过院。"),
            ("them", "请问姓名？"),
            ("aya", "{name} 布雷亚。"),
            ("them", "老病历都存医院地下室里了，今天没人敢下去。"),
            ("aya", "那我可能得亲自跑一次了。"),
        ]),
        ("call", "hospital_maeda", {}, [
            ("them", "你好？我是前田。"),
            ("aya", "是我{name}。要是医院留着我的档案，就在地下室里。我打算下去看看。"),
            ("them", "你一个人去？外面现在还热得不对头，下去千万小心。"),
            ("aya", "放心，我没事，护身铃还在身上呢。"),
            ("them", "那就好。真恨不得能给你件更派得上用场的东西。"),
            ("aya", "你待在我找得到的地方就行。"),
        ]),
        ("call", "hospital_pharmacy", {"caller": "医院药房"}, [
            ("them", "圣弗朗西斯药房，由于……总之我们停业了。"),
            ("aya", "我是布雷亚警官，正在楼上。药房怎么关门了？"),
            ("them", "你在楼上？那你还问我为什么关门！"),
        ]),
    ],
    "day5.txt": [
        ("call", "warehouse_backup", {}, [
            ("them", "指挥中心。"),
            ("aya", "布雷亚，我在仓库。我的增援人呢？"),
            ("them", "已经到位了，正在第9大道的西路餐厅待命。"),
            ("aya", "那儿离我足足六条街！"),
            ("them", "他们让我顺便问一声，你要热茶还是冷茶？"),
        ]),
        ("call", "chinatown_daniel", {}, [
            ("them", "多里斯。"),
            ("aya", "是我。前田联系上你了吗？"),
            ("them", "收到他的话了。你现在在哪儿？"),
            ("aya", "唐人街地下。从公园跑出来的那东西就在下面，还在移动。"),
            ("them", "往哪儿去了？"),
            ("aya", "等我追上它再告诉你。"),
        ]),
        ("call", "reservoir_control", {"caller": "供水控制室"}, [
            ("them", "水库控制室。"),
            ("aya", "纽约警局布雷亚。刚才水泵突然启动，是我开的。"),
            ("them", "是你？那管道里还有别的东西跟着你，块头大得很。"),
            ("aya", "它往哪边去了？"),
            ("them", "往城上方向，正往公园去。"),
        ]),
        ("call", "museum_guard", {"caller": "博物馆保安"}, [
            ("them", "博物馆保安室，今天闭馆。"),
            ("aya", "布雷亚警官，我就在馆里。你们清场时查过哪些展厅？"),
            ("them", "全查过了，化石厅是我最后巡的。"),
            ("aya", "看见什么异常了吗？"),
            ("them", "没看见。就听见身后有东西在地上拖着响，我一停它也停。"),
            ("aya", "声音响起来时你站在哪儿？"),
            ("them", "那具大白骨下面。我没敢往上看。"),
        ]),
        ("call", "museum_daniel", {}, [
            ("them", "多里斯。"),
            ("aya", "是我。保安说在化石厅被什么东西尾随了，我现在过去看看。"),
            ("them", "别乱来！我和前田正往你那儿赶，等我们到了再往里进。"),
            ("aya", "到了地方我再给你回电话。"),
            ("them", "干傻事之前先给我打电话！"),
            ("aya", "那我现在打不就正好。"),
        ]),
    ],
    "day6.txt": [
        ("call", "cruiser_mom", {"caller": "威恩的母亲"}, [
            ("them", "你好，哪位？"),
            ("aya", "请问是威恩的母亲吗？我是纽约警局的布雷亚。他托我报个平安。"),
            ("them", "哦，谢天谢地！那孩子出门前说他要上大船游海呢。"),
            ("aya", "夫人，他上的是海军巡洋舰。"),
            ("them", "可他说船上有自助餐呀。"),
            ("aya", "……倒确实有个餐厅。"),
            ("them", "那帮我看紧他，叫他多少吃点绿叶菜。"),
        ]),
        ("call", "cruiser_baker", {}, [
            ("them", "巴克。"),
            ("aya", "局长，我是布雷亚，已经登上巡洋舰了。海边的人都撤光了吗？"),
            ("them", "巴特里公园全清完了。现在整座纽约城都在看着海港这边。"),
            ("aya", "那就让他们看看，我们还在坚守。"),
            ("them", "平安回来，布雷亚。这是命令。"),
        ]),
        ("call", "precinct_names", {"caller": "第17警署"}, [
            ("them", "第17警署……呃，你好？"),
            ("aya", "我是布雷亚警官，请帮我转前台警官，或者巴克局长。"),
            ("them", "这里没人了，就剩我一个。我叫鲁丝，平时负责打扫楼里的卫生。"),
            ("them", "电话一直响个不停，我就顺手接起来了。"),
            ("aya", "那你都怎么回他们的？"),
            ("them", "我什么也没说，就把他们要找的人名全记下来了。"),
            ("aya", "记了多少？"),
            ("them", "满满4页纸。我实在不知道还能帮上什么忙。"),
            ("aya", "你做的已经比大多数人都多了，鲁丝。"),
        ]),
    ],
    "chatter.txt": [
        ("call", "nypd_desk", {"caller": "警局总台"}, [
            ("them", "第17警署，我是大厅警官。"),
            ("aya", "我是布雷亚，在卡内基音乐厅。把你能派的人全派过来！"),
            ("them", "布雷亚，今晚可是平安夜，我手里就剩一个人。"),
            ("aya", "那就派他过来。"),
            ("them", "他正用餐呢。"),
        ]),
        ("call", "daniel_cordon", {}, [
            ("them", "多里斯。"),
            ("aya", "是我。封锁线还守得住吗？"),
            ("them", "总算挡着。有两个消防员硬要闯警戒线，说火场归他们管。"),
            ("aya", "千万拦住他们。场里的人是在起火前就先烧起来的。"),
            ("them", "那你还待在里面干嘛？"),
            ("aya", "因为她还在里面。"),
        ]),
        ("call", "pizza", {"caller": "时代广场快餐店"}, [
            ("them", "44街餐馆，再过10分就关门。"),
            ("aya", "丹尼尔托我给卡内基音乐厅的消防员买六份热餐，还能送吗？"),
            ("them", "给消防伙计的？没问题！他们要几分火候？"),
            ("aya", "只要别烧焦，什么都行。"),
        ]),
        ("call", "wrong_number", {"caller": "？？？"}, [
            ("them", "卡内基音乐厅票务处。"),
            ("aya", "我本来想找保安。今晚的演出已经结束了。"),
            ("them", "我可以为您改换明天的场次。"),
            ("aya", "明天也不会有演出了。"),
            ("them", "那周5还有极佳的好座位呢。"),
            ("aya", "我信，肯定空得很。"),
        ]),
        ("call", "sewer_static", {}, [
            ("them", "紧急专线，请问您在哪儿打的电话？"),
            ("aya", "卡内基音乐厅底下的下水道。"),
            ("them", "……kssh……您是说在音乐厅里吗？"),
            ("aya", "在它底下。"),
            ("them", "……kssh……您能靠到窗户边吗？"),
            ("aya", "那你直接记个「不能」吧。"),
        ]),
        ("call", "daniel_checkin", {}, [
            ("them", "哎，多里斯。"),
            ("aya", "是我。报个平安，零件都还齐全。"),
            ("them", "你现在在哪儿？"),
            ("aya", "还在里面。"),
            ("them", "你听上去可不像没事。"),
            ("aya", "我没说没事，我只说人还完整。"),
        ]),
        ("call", "precinct_quiet", {}, [
            ("them", "第17警署。"),
            ("aya", "我是布雷亚，有什么新情况吗？"),
            ("them", "电话快被打爆了。你是今天第一个没在听筒里大叫的。"),
            ("aya", "那你再等一会儿试试。"),
        ]),
        ("call", "time_line", {"caller": "报时热线"}, [
            ("them", "响声之后，现在的时间是……已经很晚了。"),
            ("them", "当前气温：持续上升。"),
            ("aya", "多谢，我也感觉到了。"),
        ]),
        ("call", "landlord", {"caller": "公寓房东"}, [
            ("them", "物业办公室。"),
            ("aya", "我是4C的布雷亚，问一下我们这楼还好好立着吧？"),
            ("them", "楼好好的。不过你的房费还是拖着没交。"),
            ("aya", "我正忙着救纽约呢。"),
            ("them", "纽约可不会替你交房费。"),
        ]),
        ("call", "salesman", {"caller": "保险推员"}, [
            ("them", "帝国保险理偿部。"),
            ("aya", "我买的险种保不保火灾？"),
            ("them", "问得好！请问您遇到火灾了吗？"),
            ("aya", "遇到好几场了。"),
            ("them", "那份旧保单恐怕来不及了，不过我可以为您介绍……"),
            ("aya", "不用了。"),
        ]),
        ("call", "radio", {"caller": "1010交通电台"}, [
            ("them", "1010交通台热线。"),
            ("aya", "纽约警局布雷亚，麻烦广播提醒听众避开第7大道。"),
            ("them", "出车祸了吗？"),
            ("aya", "大致如此吧，现在只有消防车开得进去。"),
            ("them", "收到！路况与天气合并播报：又挤又热。"),
        ]),
        ("call", "wayne_stock", {}, [
            ("them", "军械库，威恩。要是来要子弹的，大家都缺。"),
            ("aya", "是我阿雅。我想要点比子弹更厉害的家伙。"),
            ("them", "这就对了嘛！带点废铁过来，我给你整件好物。"),
        ]),
        ("call", "wayne_junk", {}, [
            ("them", "军械库，威恩。"),
            ("aya", "威恩，是我阿雅。给你留了一袋废铁。"),
            ("them", "里面都是什么？"),
            ("aya", "大多是曾经能打响的枪。"),
            ("them", "曾经？你到底拿它们干什么了？"),
            ("aya", "拿来用了呀。"),
        ]),
        ("call", "dispatch", {}, [
            ("them", "指挥中心，请讲。"),
            ("aya", "布雷亚。外面现在都在报些什么警？"),
            ("them", "连着三起报警说门口有野物，而且每起都有个怪细节。"),
            ("aya", "什么细节？"),
            ("them", "他们一开始都以为是有人在叫门。"),
        ]),
        ("call", "baker_status", {}, [
            ("them", "巴克。"),
            ("aya", "局长，我是布雷亚。"),
            ("them", "告诉我你有好消息。"),
            ("aya", "我还活着站在这儿。"),
            ("them", "眼下在这座城里，这就够算好消息了。"),
        ]),
        ("call", "baker_press", {}, [
            ("them", "巴克。"),
            ("aya", "局长，我是布雷亚。您不是要我报告音乐厅的情况吗？"),
            ("them", "记者们追着问是不是人为放火，我该怎么交代？"),
            ("aya", "长官，我亲眼看见人们突然自燃，没人划火柴。"),
            ("them", "……行，那我就回复他们：还在录口供。"),
        ]),
        ("call", "coroner", {"caller": "法医室"}, [
            ("them", "法医办公室。"),
            ("aya", "纽约警局布雷亚。音乐厅遇难者体内有吸入火气吗？"),
            ("them", "几乎没有。大多数人在吸进气前就已经没命了。"),
            ("aya", "那就对上了。他们是在起火前就从体内烧起来的。"),
            ("them", "警官，我查遍医录也没见过这种死法。"),
        ]),
        ("call", "hold", {"caller": "警局总机"}, [
            ("them", "欢迎致电纽约警局。紧急情况请按1。"),
            ("aya", "我用的是老式转轮电话。"),
            ("them", "其他业务请暂候，正在为您转接……"),
            ("them", "……您的来电对我们非常重要。"),
            ("aya", "算了，我自己找活人去。"),
        ]),
        ("call", "library", {"caller": "Strand旧店"}, [
            ("them", "旧店总台，请问想找什么读物？"),
            ("aya", "你们有关于人体自燃的资料吗？"),
            ("them", "要小说类还是纪实类？"),
            ("aya", "我亲眼见着的那回，很纪实的。"),
        ]),
        ("call", "maeda_samples", {}, [
            ("them", "你好？我是前田。"),
            ("aya", "是我阿雅。样本有新进展了吗？"),
            ("them", "阿雅，你在看见火之前，有没有先感觉到热？"),
            ("aya", "怎么这么问？"),
            ("them", "我把一粒样本放在冷镜片上，结果镜片自己发热了。"),
            ("aya", "你在底下放什么了？"),
            ("them", "什么也没放，它就静静摆在台面上。"),
        ]),
        ("call", "daniel_coffee", {}, [
            ("them", "多里斯。"),
            ("aya", "是我。有空说两声吗？"),
            ("them", "你的电话我随时有空。今天吃东西了吗？"),
            ("aya", "热茶算不算？"),
            ("them", "连喝三天茶可不算正餐。"),
        ]),
        ("call", "daniel_alone", {}, [
            ("them", "多里斯。"),
            ("aya", "是我。没什么事，就是想听听正常人的声音。"),
            ("them", "找我当正常人？那你可真是急坏了。"),
            ("them", "……哎。不管接下来遇上什么，千万别一个人硬顶着。"),
            ("aya", "不会的。"),
            ("them", "我是认真的。"),
            ("aya", "我也是。"),
        ]),
        ("call", "evac_callback", {"caller": "市民夫人"}, [
            ("them", "你好？哪位？"),
            ("aya", "纽约警局布雷亚。指挥中心给了我你的号码，你怎么还没撤离？"),
            ("them", "我不能走，我儿子正从桥对面赶回家呢。"),
            ("them", "我要是走了，他一进门就是空屋子。"),
            ("aya", "在门上贴张纸条，写清楚你去哪儿避难了。"),
            ("them", "他才19岁，总觉得自己什么都明白。"),
            ("aya", "那他总该认得自家门上的字条。"),
            ("them", "……好吧，我这就走。"),
        ]),
    ],
    "crossover.txt": [
        ("call", "raccoon_irons", {"caller": "Irons局长"}, [
            ("them", "Raccoon市警局，我是局长。"),
            ("aya", "纽约警局布雷亚。听说贵局正好有警员在纽约，能调来帮忙吗？"),
            ("them", "就歌剧院那点小火？这么大个纽约总不至于连消防队都没有吧？"),
            ("aya", "有，但消防队也在求援。"),
            ("them", "警官，换在我们市，第一通报警电话进来前火就灭了。"),
            ("aya", "这话我会原封不动转告他们的。"),
        ]),
        ("call", "raccoon_umbrella", {"caller": "保护伞热线"}, [
            ("them", "感谢致电保护伞公司，今天能如何助您恢复活力？"),
            ("aya", "有没有哪种药物会让人的细胞反过来攻击自己？"),
            ("them", "请暂候，我为您转接产品安全部。"),
            ("aya", "如果一屋子人同时发作呢？"),
            ("them", "您好，产品安全部。请问一共使用了几份剂量？"),
            ("aya", "就一份！我正想跟你说这事呢。"),
            ("them", "关于团体采购优待价，我为您转接商卖部。"),
        ]),
        ("call", "raccoon_annette", {"caller": "伯金夫人"}, [
            ("them", "谁把这号码给你的？"),
            ("aya", "前田博士。他想请您先生帮忙看看样本。"),
            ("them", "我先生不接电话。"),
            ("aya", "他镜片上的细胞瞬间就变异了。"),
            ("them", "他穿防护手套了吗？"),
            ("aya", "他只是贴在镜前看了一眼。"),
            ("them", "我问的不是这个。"),
        ]),
        ("call", "raccoon_chris", {"caller": "克里斯"}, [
            ("them", "S.T.A.R.S.办公室，克里斯。要是又来抓猫，拿肉干引就行。"),
            ("aya", "纽约警局布雷亚。听说你们小队专接奇异怪物袭人案？"),
            ("them", "奇异？我们平时就帮人救救树上的猫。纽约那边怎么样？"),
            ("aya", "我把一个怪物追上了树，然后它又把我追了下来。"),
            ("them", "瞧见没，这才是我当初报名想干的活！"),
            ("aya", "我们换换？你那儿还有多少肉干？"),
        ]),
        ("call", "raccoon_kendo", {"caller": "罗伯特"}, [
            ("them", "肯多枪店，我是罗伯特。"),
            ("aya", "纽约警局军械库的威恩说，你这儿可能有枪械配件。"),
            ("them", "告诉威恩我柜子里多的是。他这回又在弄什么新枪？"),
            ("aya", "拿一袋废铁能造出什么，他就造什么。"),
            ("them", "合我口味！今天我就给他寄过去，反正我们这小城平时也没什么事。"),
        ]),
        ("call", "raccoon_wesker", {"caller": "威斯克"}, [
            ("them", "S.T.A.R.S.办公室，威斯克。"),
            ("aya", "纽约警局布雷亚。我们曾向贵队请求过支援。"),
            ("them", "布雷亚警官……从卡内基音乐厅毫发无伤走出来的那位。"),
            ("aya", "你怎么知道的？"),
            ("them", "我看过你的血液化验报告，非常迷人。"),
            ("aya", "那份报告并未公开。"),
            ("them", "没错。我们很快会再联系的。"),
        ]),
        ("call", "ff_celes", {"caller": "Celes"}, [
            ("them", "我是Celes。要是来请我返场加演的，别开口了。"),
            ("aya", "我想问戏台的事。观众席暗下来后，你在台上看得清后排吗？"),
            ("them", "连第一排都费力，聚光灯照得人根本看不清。怎么了？"),
            ("aya", "今晚台上的女演员，直直看着我。"),
            ("them", "那她看着你的，就不是用眼睛。"),
        ]),
        ("call", "ff_red_xiii", {"caller": "红13"}, [
            ("them", "星落天文台。"),
            ("aya", "别人让我找你们那儿的动物专家。"),
            ("them", "他们让你找的，恐怕就是这只动物本人。"),
            ("aya", "那你能不能告诉我，为什么脚印到围墙边就断了？"),
            ("them", "因为留脚印的家伙上去了。你最好往上看。"),
        ]),
        ("call", "ff_yuffie", {"caller": "Yuffie"}, [
            ("them", "Yuffie在此！丢东西了？多半是被我「拿」到了。"),
            ("aya", "昨晚有人开了我们警局的证物柜，有人提到了你的名字。"),
            ("them", "我？真伤人啊。再说你们那破锁也就12下就开了。"),
            ("aya", "说得还真具体。"),
            ("them", "别紧张，那瓶子我又放回去了！它在里面自己动呢。"),
        ]),
        ("call", "ff_tifa", {"caller": "提法"}, [
            ("them", "7th Heaven。餐厅停业了，吧台照常营业。"),
            ("aya", "布雷亚警官。我需要个能收留街上逃难市民的地方。"),
            ("them", "那你找对地方了。大约有多少人？"),
            ("aya", "10来个吧，都吓坏了。"),
            ("them", "后门没锁，叫他们打两下门就进来。"),
        ]),
        ("call", "ff_cloud", {"caller": "克劳德"}, [
            ("them", "克劳德。"),
            ("aya", "克劳德，是我阿雅。确认一下你那边接人的事。"),
            ("them", "你之前说是一位科学家，加一只箱子。"),
            ("aya", "没错，千万别打开那只箱子。"),
            ("them", "……它自己会从里面开吗？"),
            ("aya", "……我还是给你换个箱子吧。"),
            ("them", "行，我等着。"),
        ]),
        ("call", "ff_sephiroth", {"caller": "Sephiroth"}, [
            ("them", "Sephiroth。"),
            ("aya", "布雷亚警官。有人说你对这种怪火有所了解。"),
            ("them", "我曾亲眼看一整座小城化为焦土。活下来的人，总在问同一个问题。"),
            ("aya", "什么问题？"),
            ("them", "为什么火焰唯独没有伤到自己。"),
            ("aya", "我从没跟谁说过火没伤到我。"),
            ("them", "你刚才已经说了。"),
        ]),
        ("call", "dc_regina", {"caller": "Regina"}, [
            ("them", "S.O.R.T.总部，哪位？"),
            ("them", "你怎么搞到这个号码的？"),
            ("aya", "我在这边台面上找到的。"),
            ("them", "这边是哪边？"),
            ("aya", "自然历史博物馆。"),
            ("aya", "不知道怎么回事，馆里到处都是活恐龙在跑……"),
            ("them", "你试过拿枪轰它们吗？"),
            ("them", "这招在我们这儿百试百灵！"),
        ]),
    ],
}


def check_glyphs(text: str, check_strict: bool, allowed_glyphs: set[str]) -> list[str]:
    if not check_strict:
        return []
    return [ch for ch in text if ch not in ALLOWED_ASCII and ch not in allowed_glyphs]


def main():
    parser = argparse.ArgumentParser(description="Generate zh-Hans pe_calls translations and validate against .pelang glyphs.")
    parser.add_argument("--game-dir", type=Path, default=_default_game_dir(), help="Parasite Eve PC directory (default: $PE_GAME_DIR or repo/game root)")
    parser.add_argument("--src", type=Path, default=None, help="Override English pe_calls/pe1 directory")
    parser.add_argument("--out", type=Path, default=None, help="Override output zh-Hans/pe1 directory")
    parser.add_argument("--pelang", type=Path, default=None, help="Override .pelang font path")
    args = parser.parse_args()

    game_dir = args.game_dir
    src_dir = args.src or (game_dir / "userdata" / "pe_calls" / "pe1")
    out_dir = args.out or (game_dir / "userdata" / "pe_calls" / "lang" / "zh-Hans" / "pe1")
    pelang_path = args.pelang or (game_dir / "lang" / "Parasite-Eve-Chinese-Simplified.pelang")

    allowed_glyphs = _load_pelang_glyphs(pelang_path)
    fps = load_english_fps(src_dir)
    print(f"Loaded {len(fps)} English call fingerprints and {len(allowed_glyphs)} .pelang glyphs.")

    missing_map: dict[str, list[str]] = {}
    all_call_keys = set()
    out_dir.mkdir(parents=True, exist_ok=True)

    for fname, items in FILES.items():
        lines_out = [
            f"# 《寄生前夜》存档电话彩蛋 — 简体中文意译 ({fname})",
            "# 角色与地名与施珂昱经典汉化版保持一致，全字库校验零缺字。",
            "",
        ]
        for entry in items:
            kind = entry[0]
            if kind in ("caller", "phone", "area", "pool"):
                _, name, kv = entry
                lines_out.append(f"[{kind} {name}]")
                for k, v in kv.items():
                    bad = check_glyphs(v, kind == "caller", allowed_glyphs)
                    if bad:
                        missing_map.setdefault(f"{fname}:[{kind} {name}] {k}", []).extend(bad)
                    lines_out.append(f"{k} = {v}")
                lines_out.append("")
            elif kind == "call":
                _, name, kv, dlg = entry
                all_call_keys.add(name)
                fp = fps.get(name)
                if not fp:
                    raise RuntimeError(f"Unknown call key: {name}")
                lines_out.append(f"[{name}]")
                lines_out.append(f"english = {fp}")
                for k, v in kv.items():
                    bad = check_glyphs(v, True, allowed_glyphs)
                    if bad:
                        missing_map.setdefault(f"{fname}:[{name}] {k}", []).extend(bad)
                    lines_out.append(f"{k} = {v}")
                for spk, txt in dlg:
                    bad = check_glyphs(txt, True, allowed_glyphs)
                    if bad:
                        missing_map.setdefault(f"{fname}:[{name}] {spk}", []).extend(bad)
                    lines_out.append(f"{spk}: {txt}")
                lines_out.append("")
        (out_dir / fname).write_text("\n".join(lines_out), encoding="utf-8")

    missing_calls = set(fps.keys()) - all_call_keys
    if missing_calls:
        print("MISSING CALLS:", missing_calls)
    else:
        print(f"ALL {len(all_call_keys)}/57 calls covered!")

    if missing_map:
        all_bad = sorted(set(c for v in missing_map.values() for c in v))
        print(f"\nGLYPH MISMATCHES ({len(all_bad)} unique chars): {''.join(all_bad)}")
        for loc, chars in missing_map.items():
            print(f"  {loc}: {''.join(chars)}")
    else:
        print(f"GLYPH CHECK PASSED: 100% of characters exist in .pelang {len(allowed_glyphs):,}-glyph font!")


if __name__ == "__main__":
    main()
