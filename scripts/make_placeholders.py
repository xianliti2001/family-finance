"""Generate lightweight landing-page screenshots for the static site."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "images"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 1200, 760
BG = "#f4f0e6"
PAPER = "#fffdf7"
GREEN = "#123b32"
GREEN_SOFT = "#2d5a4b"
GOLD = "#c9a151"
ORANGE = "#f47c20"
INK = "#2f382f"
MUTED = "#8b9288"
LINE = "#e8e1d3"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = "msyhbd.ttc" if bold else "msyh.ttc"
    return ImageFont.truetype(str(Path("C:/Windows/Fonts") / name), size)


def text(draw, xy, value, size=24, color=INK, bold=False, anchor=None):
    draw.text(xy, value, font=font(size, bold), fill=color, anchor=anchor)


def round_rect(draw, box, radius=20, fill=PAPER, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def base(title: str, subtitle: str, accent: str):
    image = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(image)
    round_rect(draw, (34, 30, W - 34, H - 30), 28, PAPER)
    draw.rounded_rectangle((34, 30, W - 34, 118), radius=28, fill=GREEN)
    draw.rectangle((34, 88, W - 34, 118), fill=GREEN)
    draw.ellipse((64, 58, 92, 86), fill=accent)
    text(draw, (108, 55), "家财万事通", 26, "#f9f5e8", True)
    text(draw, (108, 87), "家庭记账与事务管理", 12, "#b8cabc")
    text(draw, (W - 66, 57), title, 26, "#f9f5e8", True, "ra")
    text(draw, (W - 66, 91), subtitle, 12, "#b8cabc", False, "ra")
    return image, draw


def pill(draw, box, label, fill, color=INK, size=12):
    draw.rounded_rectangle(box, radius=999, fill=fill)
    text(draw, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2 - 1), label, size, color, True, "mm")


def sidebar(draw):
    draw.rounded_rectangle((62, 146, 260, 700), 18, "#f4eee1")
    text(draw, (86, 172), "我的家庭", 18, GREEN, True)
    nav = ["首页", "账本", "资产负债", "家庭事务", "积分成绩", "系统"]
    for index, item in enumerate(nav):
        y = 222 + index * 48
        if index == 0:
            draw.rounded_rectangle((76, y - 9, 246, y + 27), 9, "#e2eadf")
        text(draw, (96, y), item, 14, GREEN if index == 0 else "#758276", index == 0)
    draw.rounded_rectangle((78, 630, 244, 674), 10, "#e9e1cf")
    text(draw, (96, 643), "本月预算 · 还剩 42%", 11, "#8b7040")


def screenshot_dashboard():
    image, draw = base("首页", "本月家庭概览", ORANGE)
    sidebar(draw)
    text(draw, (292, 156), "早上好，刘家的家庭", 25, GREEN, True)
    text(draw, (292, 192), "把每一笔收支，都放进清楚的数字里。", 12, MUTED)
    cards = [
        ("本月收入", "¥ 18,600", "#43855b"),
        ("本月支出", "¥ 9,240", "#b85b3f"),
        ("结余", "¥ 9,360", GREEN),
    ]
    for i, (label, value, color) in enumerate(cards):
        x = 292 + i * 276
        round_rect(draw, (x, 232, x + 250, 334), 16, "#faf6eb")
        text(draw, (x + 18, 252), label, 12, MUTED)
        text(draw, (x + 18, 276), value, 26, color, True)
        draw.line((x + 18, 316, x + 80, 316), fill=LINE, width=3)
    round_rect(draw, (292, 360, 812, 682), 18, "#faf6eb")
    text(draw, (316, 382), "近 6 个月收支趋势", 17, GREEN, True)
    text(draw, (316, 409), "单位：元", 10, MUTED)
    points = [560, 510, 555, 450, 490, 405]
    points2 = [585, 535, 570, 500, 525, 470]
    for i in range(len(points) - 1):
        x1, x2 = 336 + i * 78, 336 + (i + 1) * 78
        draw.line((x1, points[i], x2, points[i + 1]), fill=GREEN_SOFT, width=4)
        draw.line((x1, points2[i], x2, points2[i + 1]), fill=GOLD, width=4)
    for i, (y1, y2) in enumerate(zip(points, points2)):
        x = 336 + i * 78
        draw.ellipse((x - 4, y1 - 4, x + 4, y1 + 4), fill=GREEN)
        draw.ellipse((x - 4, y2 - 4, x + 4, y2 + 4), fill=GOLD)
    for i, label in enumerate(["6月", "7月", "8月", "9月", "10月", "11月"]):
        text(draw, (336 + i * 78, 640), label, 10, MUTED, anchor="ma")
    round_rect(draw, (836, 360, 1132, 682), 18, "#f4eee1")
    text(draw, (860, 382), "家庭动态", 17, GREEN, True)
    items = [
        ("刘", "本月工资已入账", "+ 12,000"),
        ("谢", "家庭任务已完成", "+ 20 积分"),
        ("AI", "票据识别完成", "1 笔"),
    ]
    for i, (mark, label, value) in enumerate(items):
        y = 430 + i * 74
        draw.ellipse((860, y, 898, y + 38), fill="#dfe9db")
        text(draw, (879, y + 19), mark, 12, GREEN, True, "mm")
        text(draw, (914, y + 2), label, 12, INK)
        text(draw, (1114, y + 2), value, 12, GREEN if i != 1 else GOLD, True, "ra")
    text(draw, (860, 636), "本地数据已加密存储", 10, "#5c8267", True)
    image.save(OUT / "screenshot-1.png", optimize=True)


def screenshot_ai():
    image, draw = base("AI 拍照记账", "识别结果核对后入账", GOLD)
    round_rect(draw, (72, 156, 520, 660), 20, "#f4eee1")
    text(draw, (96, 180), "票据图片", 17, GREEN, True)
    round_rect(draw, (96, 220, 496, 608), 10, "#fffaf0", "#e4d8bd", 2)
    text(draw, (132, 260), "餐饮服务发票", 24, INK, True)
    draw.line((132, 306, 460, 306), fill=LINE, width=2)
    for i, label in enumerate(["交易日期", "金额", "商户", "分类"]):
        text(draw, (132, 342 + i * 58), label, 13, MUTED)
        text(draw, (300, 342 + i * 58), ["2026-11-30", "¥ 128.00", "江南小馆", "餐饮食品"][i], 14, INK, True)
    text(draw, (132, 574), "原始图片仅用于本次识别", 11, MUTED)
    round_rect(draw, (552, 156, 1128, 660), 20, "#faf6eb")
    text(draw, (578, 180), "识别结果", 17, GREEN, True)
    pill(draw, (1008, 174, 1100, 204), "可编辑", "#e4eddf", GREEN)
    fields = [
        ("交易类型", "支出"),
        ("金额", "¥ 128.00"),
        ("日期", "2026-11-30"),
        ("商户", "江南小馆"),
        ("建议分类", "餐饮食品 / 三餐"),
        ("账户", "招商银行 · 尾号 8866"),
    ]
    for i, (label, value) in enumerate(fields):
        y = 236 + i * 58
        text(draw, (578, y), label, 12, MUTED)
        draw.rounded_rectangle((760, y - 8, 1100, y + 34), 8, "#fffdf8", "#eee5d4", 1)
        text(draw, (778, y + 5), value, 13, INK)
    round_rect(draw, (578, 596, 758, 636), 999, ORANGE)
    text(draw, (668, 616), "确认入账", 12, "white", True, "mm")
    round_rect(draw, (772, 596, 916, 636), 999, "#fffdf8", "#d9d1c0", 1)
    text(draw, (844, 616), "修改", 12, GREEN, True, "mm")
    text(draw, (930, 613), "云端识别 1 次", 10, MUTED)
    image.save(OUT / "screenshot-2.png", optimize=True)


def screenshot_family():
    image, draw = base("家庭协作", "成员、任务与积分", GREEN_SOFT)
    text(draw, (70, 152), "家庭成员", 25, GREEN, True)
    text(draw, (70, 188), "每个人都有自己的角色和位置。", 12, MUTED)
    members = [
        ("刘", "刘先生", "管理员 · 户主", "2,680 积分"),
        ("谢", "谢女士", "成员 · 配偶", "1,940 积分"),
        ("小", "小满", "儿童 · 子女", "860 积分"),
    ]
    for i, (mark, name, role, points) in enumerate(members):
        x = 70 + i * 356
        round_rect(draw, (x, 224, x + 326, 382), 18, "#faf6eb")
        draw.ellipse((x + 22, 248, x + 74, 300), fill="#dfe9db")
        text(draw, (x + 48, 274), mark, 20, GREEN, True, "mm")
        text(draw, (x + 88, 252), name, 17, GREEN, True)
        text(draw, (x + 88, 278), role, 11, MUTED)
        pill(draw, (x + 22, 324, x + 150, 356), points, "#e4eddf", GREEN, 11)
    text(draw, (70, 426), "本周家庭任务", 21, GREEN, True)
    tasks = [
        ("整理本周家庭账本", "刘先生", "已完成", "#43855b"),
        ("采购周末食材", "谢女士", "待完成", "#b58a33"),
        ("英语阅读 30 分钟", "小满", "已完成", "#43855b"),
    ]
    for i, (task, person, status, color) in enumerate(tasks):
        y = 468 + i * 62
        round_rect(draw, (70, y, 770, y + 48), 10, "#faf6eb")
        draw.ellipse((88, y + 17, 102, y + 31), fill=color)
        text(draw, (116, y + 14), task, 13, INK)
        text(draw, (500, y + 14), person, 12, MUTED)
        text(draw, (732, y + 14), status, 11, color, True, "ra")
    round_rect(draw, (810, 426, 1128, 660), 18, "#123b32")
    text(draw, (838, 452), "家庭积分榜", 18, "#f8f3e6", True)
    text(draw, (838, 480), "把家务与成长变成正向循环", 10, "#aabdb1")
    for i, (name, points) in enumerate([("刘先生", "2,680"), ("谢女士", "1,940"), ("小满", "860")]):
        y = 520 + i * 42
        text(draw, (838, y), f"{i + 1}. {name}", 13, "#f8f3e6")
        text(draw, (1098, y), points, 13, GOLD, True, "ra")
    image.save(OUT / "screenshot-3.png", optimize=True)


def screenshot_categories():
    image, draw = base("新版分类", "12 个支出一级 + 8 个收入一级", ORANGE)
    text(draw, (70, 152), "分类管理", 25, GREEN, True)
    text(draw, (70, 188), "按生活场景归类，账本更清楚。", 12, MUTED)
    round_rect(draw, (70, 228, 402, 664), 18, "#f4eee1")
    parents = ["餐饮食品", "居住物业", "交通出行", "服饰美容", "教育学习", "子女养育"]
    for i, item in enumerate(parents):
        y = 256 + i * 58
        if i == 0:
            draw.rounded_rectangle((86, y - 10, 386, y + 30), 9, "#e2eadf")
        text(draw, (108, y), item, 14, GREEN if i == 0 else "#69766b", i == 0)
    round_rect(draw, (430, 228, 1128, 664), 18, "#faf6eb")
    text(draw, (456, 254), "餐饮食品", 19, GREEN, True)
    pill(draw, (992, 250, 1100, 280), "支出一级", "#e4eddf", GREEN, 10)
    children = ["三餐", "外卖", "食材采购", "零食饮料", "聚餐请客"]
    for i, item in enumerate(children):
        y = 310 + i * 55
        draw.rounded_rectangle((456, y, 1100, y + 40), 9, "#fffdf8", "#eee5d4", 1)
        text(draw, (476, y + 10), f"{i + 1:02d}  {item}", 13, INK)
        text(draw, (1070, y + 10), "启用", 11, "#5c8267", True, "ra")
    text(draw, (456, 604), "系统分类支持停用；历史流水保留原分类。", 11, MUTED)
    image.save(OUT / "screenshot-4.png", optimize=True)


screenshot_dashboard()
screenshot_ai()
screenshot_family()
screenshot_categories()
for path in sorted(OUT.glob("screenshot-*.png")):
    print(path, path.stat().st_size)
