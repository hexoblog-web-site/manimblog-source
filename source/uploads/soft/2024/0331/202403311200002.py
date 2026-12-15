from manim import *
import re

CN = "STLiti"
MONO = "Consolas"


def mix(txt, size=16, col=WHITE):
    """中英混排拆成 VGroup：中文用 STLiti，英文/符号用 Consolas。"""
    parts = re.findall(r"[\u4e00-\u9fff]+|[^\u4e00-\u9fff]+", txt)
    g = VGroup()
    for part in parts:
        is_cn = bool(re.match(r"[\u4e00-\u9fff]", part))
        g.add(Text(part, font=CN if is_cn else MONO, font_size=size, color=col))
    return g.arrange(RIGHT, buff=0.02)


class MarkupOverview(Scene):
    """富文本总览：b / i / sup / sub 四个样式标签。"""

    def construct(self):
        title = VGroup(
            Text("MarkupText", font=MONO, font_size=34, color=BLUE_B),
            Text(" 富文本样式", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        sig = Text("MarkupText(text, font, ...)", font=MONO, font_size=18, color=YELLOW)
        sig.move_to(UP * 2.55)
        lab = Text("它是 SVGMobject，不是 Text", font=CN, font_size=16, color=GREY_A)
        lab.next_to(sig, UP, buff=0.12)
        self.play(FadeIn(lab), FadeIn(sig, shift=UP * 0.1), run_time=0.6)

        def row(tag, dm, col, y):
            box = RoundedRectangle(corner_radius=0.12, width=10.4, height=0.92,
                                   stroke_color=col, stroke_width=2,
                                   fill_color=col, fill_opacity=0.07)
            tg = mix(tag, size=19, col=col)
            tg.move_to(box.get_left() + RIGHT * 1.5)
            dm.move_to(box.get_center() + RIGHT * 1.1)
            g = VGroup(box, tg, dm).move_to(UP * y)
            return g

        rows = [
            row("<b>粗体 bold</b>", MarkupText("<b>粗体 bold</b>", font=CN, font_size=26), TEAL, 1.62),
            row("<i>斜体 italic</i>", MarkupText("<i>斜体 italic</i>", font=CN, font_size=26), BLUE, 0.62),
            row("中文<sup>说明</sup>", MarkupText("中文<sup>说明</sup>", font=CN, font_size=38), PURPLE, -0.38),
            row("中文<sub>附件</sub>", MarkupText("中文<sub>附件</sub>", font=CN, font_size=38), ORANGE, -1.38),
        ]
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows],
                              lag_ratio=0.15), run_time=1.4)
        self.wait(1.2)

        note = VGroup(
            Text("上标 / 下标是 MarkupText 独有的；", font=CN, font_size=17, color=GREY_A),
        ).arrange(RIGHT).move_to(DOWN * 2.55)
        note2 = Text("Text 和 Paragraph 都做不到", font=CN, font_size=18, color=YELLOW)
        note2.next_to(note, DOWN, buff=0.16)
        self.play(FadeIn(note, shift=UP * 0.08), FadeIn(note2, shift=UP * 0.08), run_time=0.6)
        self.wait(2.6)
