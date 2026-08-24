"""Create antfu/skills tech sharing presentation."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_AUTO_SIZE
from pptx.dml.color import RGBColor

# --- Palette ---
DARK_BG = RGBColor(0x1A, 0x1A, 0x2E)      # dark navy
ACCENT = RGBColor(0x00, 0xD2, 0xFF)        # cyan accent
ACCENT2 = RGBColor(0xFF, 0x6B, 0x6B)       # coral accent
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xE8, 0xE8, 0xF0)
MID_GRAY = RGBColor(0xA0, 0xA0, 0xB0)
DARK_TEXT = RGBColor(0x2D, 0x2D, 0x3F)
CARD_BG = RGBColor(0x24, 0x24, 0x3E)
SECTION_BG = RGBColor(0x12, 0x12, 0x22)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def add_bg(slide, color=DARK_BG):
    bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, SLIDE_H
    )
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    spTree = bg._element.getparent()
    spTree.remove(bg._element)
    spTree.insert(2, bg._element)


def add_text_box(slide, text, x, y, w, h,
                 font_size=18, bold=False, color=WHITE, align=PP_ALIGN.LEFT,
                 font_name="Calibri"):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    r = p.runs[0]
    r.font.size = Pt(font_size)
    r.font.bold = bold
    r.font.color.rgb = color
    r.font.name = font_name
    return tb


def add_multi_text(slide, items, x, y, w, h, line_spacing=1.3):
    """Add multiple lines with different formatting.
    items = [(text, font_size, bold, color), ...]
    """
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True

    for i, (text, font_size, bold, color) in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = text
        p.space_after = Pt(font_size * (line_spacing - 1))
        r = p.runs[0]
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.color.rgb = color
        r.font.name = "Calibri"
    return tb


def add_card(slide, x, y, w, h, color=CARD_BG):
    card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    card.fill.solid()
    card.fill.fore_color.rgb = color
    card.line.fill.background()
    return card


def add_accent_bar(slide, x, y, h, color=ACCENT):
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(0.06), Inches(h)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()
    return bar


def add_table(slide, data, x, y, w, col_widths, header_color=ACCENT, font_size=14):
    rows = len(data)
    cols = len(data[0])
    tbl_shape = slide.shapes.add_table(rows, cols, Inches(x), Inches(y),
                                        Inches(w), Inches(rows * 0.55))
    tbl = tbl_shape.table

    for i, cw in enumerate(col_widths):
        tbl.columns[i].width = Inches(cw)

    for r, row_data in enumerate(data):
        for c, cell_text in enumerate(row_data):
            cell = tbl.cell(r, c)
            cell.text = cell_text
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            cell.vertical_anchor = 1  # middle
            for run in p.runs:
                run.font.size = Pt(font_size)
                run.font.name = "Calibri"
                if r == 0:
                    run.font.bold = True
                    run.font.color.rgb = WHITE
                else:
                    run.font.color.rgb = DARK_TEXT
            if r == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = header_color
            elif r % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(0xF0, 0xF0, 0xF5)
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = WHITE
            # remove borders
            from pptx.oxml.ns import qn
            tc = cell._tc
            tcPr = tc.get_or_add_tcPr()
            for border_tag in ['a:lnL', 'a:lnR', 'a:lnT', 'a:lnB']:
                ln = tcPr.find(qn(border_tag))
                if ln is not None:
                    tcPr.remove(ln)


def add_notes(slide, text):
    notes_tf = slide.notes_slide.notes_text_frame
    notes_tf.text = text


# ========================================
# Slide 1: Title
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s, SECTION_BG)
add_text_box(s, "antfu/skills", 1.5, 1.8, 10, 1.2,
             font_size=54, bold=True, color=ACCENT)
add_text_box(s, "为 AI 代理打造的前端生态知识库", 1.5, 3.2, 10, 0.8,
             font_size=28, color=WHITE)
add_text_box(s, "技术分享", 1.5, 4.3, 10, 0.6,
             font_size=20, color=MID_GRAY)
# decorative line
bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                          Inches(1.5), Inches(3.05), Inches(2.5), Inches(0.04))
bar.fill.solid()
bar.fill.fore_color.rgb = ACCENT
bar.line.fill.background()
add_notes(s, "开场白：今天分享 Anthony Fu 的 antfu/skills 项目，这是一个为 AI 代码助手提供前端生态最佳实践的知识库。")

# ========================================
# Slide 2: Who is Anthony Fu?
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "Who is Anthony Fu?", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

# Left column - bio
add_accent_bar(s, 0.8, 1.6, 1.6)
add_multi_text(s, [
    ("Open Sourceror & Design Engineer", 20, True, WHITE),
    ("Vue / Vite / Nuxt 核心团队成员", 16, False, LIGHT_GRAY),
    ("全职开源开发者，通过社区赞助支持工作", 16, False, LIGHT_GRAY),
    ("创立了 AntFu Fund 资金中转站", 16, False, LIGHT_GRAY),
], 1.1, 1.6, 5.5, 2.0)

# Right column - projects
add_card(s, 7.2, 1.6, 5.3, 2.0)
add_multi_text(s, [
    ("代表项目", 18, True, ACCENT),
    ("UnoCSS / Vitest / VueUse", 15, False, WHITE),
    ("Slidev / Type Challenges", 15, False, WHITE),
    ("Vitesse / antfu/skills", 15, False, WHITE),
], 7.5, 1.7, 4.8, 1.8)

# Bottom quote
add_card(s, 0.8, 4.0, 11.7, 1.5, RGBColor(0x1E, 0x1E, 0x36))
add_text_box(s, '"直到六年级还认不全 26 个英文字母，但凭借对编程的热爱与坚持，最终成为了全球瞩目的前端开源明星。"',
             1.2, 4.2, 11, 1.1,
             font_size=18, color=MID_GRAY, align=PP_ALIGN.CENTER)
add_notes(s, "Anthony Fu 是前端开源领域最活跃的开发者之一，自称为 Open Sourceror。他是 Vue、Vite、Nuxt 核心团队成员，创造了 UnoCSS、Vitest、VueUse 等知名项目。")

# ========================================
# Slide 3: Why Skills?
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "为什么需要 Skills？", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

# Problem card
add_card(s, 0.8, 1.6, 5.5, 4.5, RGBColor(0x3A, 0x1A, 0x1A))
add_text_box(s, "传统方式的问题", 0.8, 1.6, 5.5, 0.6,
             font_size=22, bold=True, color=ACCENT2, align=PP_ALIGN.CENTER)
add_multi_text(s, [
    ("每次都要向 AI 描述项目技术栈", 16, False, LIGHT_GRAY),
    ("AGENTS.md 全量加载，易超出上下文", 16, False, LIGHT_GRAY),
    ("团队无法共享同一套最佳实践", 16, False, LIGHT_GRAY),
    ("维护成本高，易与文档脱节", 16, False, LIGHT_GRAY),
], 1.2, 2.4, 4.8, 3.0)

# Arrow
arrow = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW,
                            Inches(6.5), Inches(3.4), Inches(0.8), Inches(0.6))
arrow.fill.solid()
arrow.fill.fore_color.rgb = ACCENT
arrow.line.fill.background()

# Solution card
add_card(s, 7.5, 1.6, 5.0, 4.5, RGBColor(0x0A, 0x3A, 0x2A))
add_text_box(s, "Skills 方式", 7.5, 1.6, 5.0, 0.6,
             font_size=22, bold=True, color=RGBColor(0x00, 0xFF, 0x88), align=PP_ALIGN.CENTER)
add_multi_text(s, [
    ("按需加载：只加载当前任务需要的知识", 16, False, WHITE),
    ("可分享：团队可以共享同一套 skills", 16, False, WHITE),
    ("可维护：与官方文档保持同步", 16, False, WHITE),
    ("结构化：专门为 AI 代理设计", 16, False, WHITE),
], 7.8, 2.4, 4.5, 3.0)
add_notes(s, "传统方式每次都要向 AI 描述项目技术栈，AGENTS.md 会加载所有内容可能超出上下文窗口。Skills 方式按需加载、可分享、可维护。")

# ========================================
# Slide 4: What is Agent Skill?
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "什么是 Agent Skill？", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

add_text_box(s, "Agent Skill 是专门为 AI 代理设计的结构化知识文档", 0.8, 1.5, 11, 0.6,
             font_size=20, color=LIGHT_GRAY)

# Three cards
cards = [
    ("项目概述", "使用场景说明\n技术栈描述\n最佳实践总结", ACCENT),
    ("代码示例", "可工作的代码片段\n常见使用模式\n配置参考", ACCENT2),
    ("参考链接", "官方文档引用\n相关资源链接\n版本信息", RGBColor(0x00, 0xFF, 0x88)),
]
for i, (title, desc, color) in enumerate(cards):
    cx = 0.8 + i * 4.1
    add_card(s, cx, 2.4, 3.7, 3.5)
    add_accent_bar(s, cx + 0.2, 2.8, 0.6, color)
    add_text_box(s, title, cx + 0.5, 2.8, 3.0, 0.6,
                 font_size=22, bold=True, color=color)
    add_multi_text(s, [(line, 15, False, LIGHT_GRAY) for line in desc.split('\n')],
                   cx + 0.4, 3.6, 3.0, 2.0)
add_notes(s, "Agent Skill 包含三部分：项目概述和使用场景、代码示例和最佳实践、参考文档链接。")

# ========================================
# Slide 5: Skills vs AGENTS.md vs llms.txt
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "Skills vs AGENTS.md vs llms.txt", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

table_data = [
    ["特性", "Skills", "AGENTS.md", "llms.txt"],
    ["加载方式", "按需", "全量", "全量"],
    ["可分享性", "高", "低", "中"],
    ["维护成本", "中", "低", "低"],
    ["适用场景", "大型项目", "小型项目", "简单项目"],
    ["结构化程度", "高", "中", "低"],
    ["版本控制", "支持", "手动", "手动"],
]
add_table(s, table_data, 1.5, 1.6, 10.3, [2.0, 2.7, 2.8, 2.8], font_size=16)

# Highlight card
add_card(s, 1.5, 5.6, 10.3, 1.0, RGBColor(0x1E, 0x3A, 0x5F))
add_text_box(s, "Skills 的核心优势：按需加载 + 可分享 + 与文档同步", 1.8, 5.7, 9.7, 0.8,
             font_size=18, bold=True, color=ACCENT, align=PP_ALIGN.CENTER)
add_notes(s, "对比三种方式：Skills 按需加载、可分享性高；AGENTS.md 和 llms.txt 都是全量加载。")

# ========================================
# Slide 6: Three Types of Skills
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "Skills 的三种类型", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

types = [
    ("1. 手工维护", "Hand-maintained",
     "Anthony Fu 手工编写\n反映个人偏好和最佳实践\n如：antfu skill", ACCENT),
    ("2. 从文档生成", "Generated",
     "从官方文档自动生成\n保持与上游同步\n如：vue, nuxt, vite", ACCENT2),
    ("3. 外部仓库同步", "Vendored",
     "从已维护 skills 的外部仓库同步\n如：slidev, vueuse", RGBColor(0x00, 0xFF, 0x88)),
]
for i, (title, subtitle, desc, color) in enumerate(types):
    cx = 0.8 + i * 4.1
    add_card(s, cx, 1.6, 3.7, 4.8)
    add_accent_bar(s, cx + 0.2, 2.0, 0.5, color)
    add_text_box(s, title, cx + 0.5, 1.9, 3.0, 0.5,
                 font_size=22, bold=True, color=color)
    add_text_box(s, subtitle, cx + 0.5, 2.5, 3.0, 0.4,
                 font_size=14, color=MID_GRAY)
    add_multi_text(s, [(line, 15, False, LIGHT_GRAY) for line in desc.split('\n')],
                   cx + 0.4, 3.2, 3.0, 2.5)
add_notes(s, "三种类型：手工维护（antfu 个人偏好）、从文档生成（vue/nuxt/vite 等）、外部仓库同步（slidev/vueuse 等）。")

# ========================================
# Slide 7: Project Structure
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "项目结构", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

structure = """antfu/skills/
├── meta.ts              # 仓库和 URL 配置
├── instructions/        # 生成 skills 的指令
├── sources/             # 从文档生成的 skills
├── vendor/              # 从外部仓库同步的 skills
└── skills/              # 输出目录
    ├── antfu/           # 手工维护的 skills
    ├── vue/             # 从文档生成
    ├── slidev/          # 从外部同步
    └── ..."""

add_card(s, 0.8, 1.5, 11.7, 5.0)
tb = s.shapes.add_textbox(Inches(1.2), Inches(1.8), Inches(11), Inches(4.5))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = structure
for run in p.runs:
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(0x00, 0xD2, 0xFF)
    run.font.name = "Consolas"
add_notes(s, "项目结构包含 meta.ts 配置、instructions 指令、sources 文档生成、vendor 外部同步、skills 输出目录。")

# ========================================
# Slide 8: Tech Stack Coverage
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "覆盖的技术栈", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

# Hand-maintained
add_card(s, 0.8, 1.5, 3.7, 2.0)
add_text_box(s, "手工维护", 0.8, 1.5, 3.7, 0.5,
             font_size=20, bold=True, color=ACCENT, align=PP_ALIGN.CENTER)
add_multi_text(s, [
    ("antfu", 16, False, WHITE),
    ("antfu-design", 16, False, WHITE),
], 1.2, 2.2, 3.0, 1.0)

# Generated
add_card(s, 4.8, 1.5, 3.7, 4.8)
add_text_box(s, "从文档生成", 4.8, 1.5, 3.7, 0.5,
             font_size=20, bold=True, color=ACCENT2, align=PP_ALIGN.CENTER)
add_multi_text(s, [
    ("vue / nuxt / vite", 15, False, WHITE),
    ("vitest / pinia", 15, False, WHITE),
    ("unocss / pnpm", 15, False, WHITE),
    ("vitepress", 15, False, WHITE),
], 5.1, 2.2, 3.2, 2.0)

# Vendored
add_card(s, 8.8, 1.5, 3.7, 4.8)
add_text_box(s, "从外部同步", 8.8, 1.5, 3.7, 0.5,
             font_size=20, bold=True, color=RGBColor(0x00, 0xFF, 0x88), align=PP_ALIGN.CENTER)
add_multi_text(s, [
    ("slidev / vueuse", 15, False, WHITE),
    ("turborepo", 15, False, WHITE),
    ("vue-best-practices", 15, False, WHITE),
    ("web-design-guidelines", 15, False, WHITE),
], 9.1, 2.2, 3.2, 2.0)

add_notes(s, "覆盖了 Vue/Vite/Nuxt 生态、UnoCSS、Vitest、Slidev、VueUse 等前端主流工具。")

# ========================================
# Slide 9: Installation & Usage
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "安装与使用", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

# Install commands
add_card(s, 0.8, 1.5, 11.7, 2.5)
add_text_box(s, "安装", 0.8, 1.5, 11.7, 0.5,
             font_size=22, bold=True, color=ACCENT, align=PP_ALIGN.CENTER)

commands = [
    "# 安装所有 skills",
    "pnpx skills add antfu/skills --skill='*'",
    "",
    "# 安装特定 skill",
    "pnpx skills add antfu/skills --skill='vue'",
]
tb = s.shapes.add_textbox(Inches(1.5), Inches(2.2), Inches(10.3), Inches(1.6))
tf = tb.text_frame
tf.word_wrap = True
for i, cmd in enumerate(commands):
    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
    p.text = cmd
    for run in p.runs:
        run.font.size = Pt(16)
        run.font.name = "Consolas"
        if cmd.startswith("#"):
            run.font.color.rgb = MID_GRAY
        else:
            run.font.color.rgb = RGBColor(0x00, 0xFF, 0x88)

# Usage note
add_card(s, 0.8, 4.3, 11.7, 2.0, RGBColor(0x1E, 0x3A, 0x5F))
add_multi_text(s, [
    ("使用方式", 20, True, ACCENT),
    ("Skills 会被自动检测和加载，当你的任务涉及相关技术时，AI 代理会自动加载对应的 skills。", 16, False, WHITE),
], 1.2, 4.5, 11.0, 1.5)
add_notes(s, "通过 pnpx skills add 安装，Skills 会被自动检测和加载。")

# ========================================
# Slide 10: Skill File Format
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "Skill 文件格式", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

# Left - SKILL.md
add_card(s, 0.8, 1.5, 5.5, 5.0)
add_text_box(s, "SKILL.md（索引文件）", 0.8, 1.5, 5.5, 0.5,
             font_size=20, bold=True, color=ACCENT, align=PP_ALIGN.CENTER)
skill_format = """---
name: skill-name
description: 简短描述
metadata:
  author: 作者
  source: 来源 URL
---

# Core References
| Topic | Reference |
|-------|-----------|
| ... | [链接](references/) |

## Features
| Feature | Usage |
|---------|-------|
| ... | ... |"""
tb = s.shapes.add_textbox(Inches(1.2), Inches(2.2), Inches(5.0), Inches(4.0))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = skill_format
for run in p.runs:
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor(0x00, 0xFF, 0x88)
    run.font.name = "Consolas"

# Right - references/*.md
add_card(s, 7.0, 1.5, 5.5, 5.0)
add_text_box(s, "references/*.md（技能文件）", 7.0, 1.5, 5.5, 0.5,
             font_size=20, bold=True, color=ACCENT2, align=PP_ALIGN.CENTER)
ref_format = """---
name: skill-name
description: 简短描述
---

# 技能名称
简要描述

## Usage
代码示例和使用模式

## Key Points
- 要点 1
- 要点 2"""
tb = s.shapes.add_textbox(Inches(7.4), Inches(2.2), Inches(5.0), Inches(4.0))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = ref_format
for run in p.runs:
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor(0xFF, 0x6B, 0x6B)
    run.font.name = "Consolas"
add_notes(s, "SKILL.md 是索引文件，包含元数据和功能引用表；references/*.md 是具体的技能文件，包含代码示例和使用要点。")

# ========================================
# Slide 11: Creating Your Own Skills
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "创建自己的 Skills", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

steps = [
    ("1", "Fork / 克隆仓库", "git clone antfu/skills"),
    ("2", "安装依赖", "pnpm install"),
    ("3", "配置 meta.ts", "添加你的项目 URL"),
    ("4", "初始化子模块", "pnpm start init -y"),
    ("5", "同步外部 skills", "pnpm start sync"),
    ("6", "生成 skills", "让 AI 代理生成"),
]
for i, (num, title, desc) in enumerate(steps):
    row = i // 3
    col = i % 3
    cx = 0.8 + col * 4.1
    cy = 1.5 + row * 2.8

    add_card(s, cx, cy, 3.7, 2.2)
    # number circle
    circle = s.shapes.add_shape(MSO_SHAPE.OVAL,
                                 Inches(cx + 0.2), Inches(cy + 0.3),
                                 Inches(0.5), Inches(0.5))
    circle.fill.solid()
    circle.fill.fore_color.rgb = ACCENT
    circle.line.fill.background()
    add_text_box(s, num, cx + 0.2, cy + 0.3, 0.5, 0.5,
                 font_size=18, bold=True, color=DARK_TEXT, align=PP_ALIGN.CENTER)
    add_text_box(s, title, cx + 0.9, cy + 0.3, 2.5, 0.5,
                 font_size=18, bold=True, color=WHITE)
    add_text_box(s, desc, cx + 0.4, cy + 1.1, 3.0, 0.8,
                 font_size=14, color=MID_GRAY)
add_notes(s, "创建步骤：克隆仓库 → 安装依赖 → 配置 meta.ts → 初始化子模块 → 同步 → 生成 skills。")

# ========================================
# Slide 12: Best Practices
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "最佳实践", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

practices = [
    ("为代理重写", "不要直接复制文档，要为 LLM 消费进行综合"),
    ("实用为主", "关注使用模式和代码示例"),
    ("简洁明了", "删除冗余，保留核心信息"),
    ("一个概念一个文件", "将大主题拆分为单独的技能文件"),
    ("包含代码", "始终提供可工作的代码示例"),
    ("解释原因", "不只是如何使用，还要说明何时和为什么使用"),
]
for i, (title, desc) in enumerate(practices):
    row = i // 2
    col = i % 2
    cx = 0.8 + col * 6.2
    cy = 1.5 + row * 1.8

    add_card(s, cx, cy, 5.8, 1.4)
    add_accent_bar(s, cx + 0.2, cy + 0.3, 0.8, ACCENT)
    add_text_box(s, title, cx + 0.5, cy + 0.2, 5.0, 0.4,
                 font_size=18, bold=True, color=ACCENT)
    add_text_box(s, desc, cx + 0.5, cy + 0.7, 5.0, 0.5,
                 font_size=15, color=LIGHT_GRAY)
add_notes(s, "最佳实践：为代理重写、实用为主、简洁明了、一个概念一个文件、包含代码、解释原因。")

# ========================================
# Slide 13: Team Adoption
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "在团队中推广", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

team_items = [
    ("统一团队规范", "将团队的最佳实践整理成 skills\n确保 everyone 遵循相同的编码规范", ACCENT),
    ("项目特定 Skills", "为项目创建专门的 skills\n包含架构说明、常用命令、部署流程", ACCENT2),
    ("持续更新", "当项目文档更新时\n同步更新对应的 skills", RGBColor(0x00, 0xFF, 0x88)),
]
for i, (title, desc, color) in enumerate(team_items):
    cx = 0.8 + i * 4.1
    add_card(s, cx, 1.5, 3.7, 4.5)
    add_accent_bar(s, cx + 0.2, 1.9, 0.5, color)
    add_text_box(s, title, cx + 0.5, 1.8, 3.0, 0.5,
                 font_size=22, bold=True, color=color)
    add_multi_text(s, [(line, 16, False, LIGHT_GRAY) for line in desc.split('\n')],
                   cx + 0.4, 2.8, 3.0, 2.5)
add_notes(s, "团队推广：统一团队规范、创建项目特定 skills、保持持续更新。")

# ========================================
# Slide 14: Summary
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s)
add_text_box(s, "总结", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

benefits = [
    ("提高效率", "AI 代理可以快速获取相关知识"),
    ("统一规范", "团队共享同一套最佳实践"),
    ("保持同步", "与官方文档保持同步"),
    ("按需加载", "避免上下文窗口限制"),
]
for i, (title, desc) in enumerate(benefits):
    row = i // 2
    col = i % 2
    cx = 0.8 + col * 6.2
    cy = 1.5 + row * 1.8

    add_card(s, cx, cy, 5.8, 1.4)
    add_text_box(s, title, cx + 0.4, cy + 0.2, 5.0, 0.5,
                 font_size=22, bold=True, color=ACCENT)
    add_text_box(s, desc, cx + 0.4, cy + 0.7, 5.0, 0.5,
                 font_size=16, color=LIGHT_GRAY)

# Next steps
add_card(s, 0.8, 5.2, 11.7, 1.5, RGBColor(0x1E, 0x3A, 0x5F))
add_multi_text(s, [
    ("下一步", 20, True, ACCENT),
    ("1. 尝试安装和使用 antfu/skills    2. 探索现有的 skills 内容    3. 为项目创建自定义 skills", 15, False, WHITE),
], 1.2, 5.3, 11.0, 1.2)
add_notes(s, "总结：提高效率、统一规范、保持同步、按需加载。下一步：安装使用、探索内容、创建自定义 skills。")

# ========================================
# Slide 15: References
# ========================================
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s, SECTION_BG)
add_text_box(s, "参考资源", 0.8, 0.5, 10, 0.8,
             font_size=36, bold=True, color=ACCENT)

refs = [
    ("GitHub 仓库", "github.com/antfu/skills"),
    ("Agent Skills 规范", "agentskills.io/home"),
    ("Skills CLI", "github.com/vercel-labs/skills"),
    ("Anthony Fu 博客", "antfu.me"),
]
for i, (name, url) in enumerate(refs):
    cy = 1.8 + i * 1.2
    add_card(s, 0.8, cy, 11.7, 0.9)
    add_text_box(s, name, 1.2, cy + 0.15, 4, 0.6,
                 font_size=20, bold=True, color=WHITE)
    add_text_box(s, url, 6, cy + 0.15, 6, 0.6,
                 font_size=18, color=ACCENT)

add_text_box(s, "谢谢！", 0.8, 6.2, 11.7, 0.8,
             font_size=40, bold=True, color=ACCENT, align=PP_ALIGN.CENTER)
add_notes(s, "参考资源：GitHub 仓库、Agent Skills 规范、Skills CLI、Anthony Fu 博客。感谢聆听！")

# ========================================
# Save
# ========================================
output_path = "E:/code/antfuSkills/antfu-skills-技术分享.pptx"
prs.save(output_path)
print(f"Presentation saved to {output_path}")
