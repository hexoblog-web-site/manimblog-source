from manim import *
import re

CN = "STLiti"
MONO = "Consolas"


def mix(txt, size=14, col=WHITE):
    parts = re.findall(r"[\u4e00-\u9fff]+|[^\u4e00-\u9fff]+", txt)
    g = VGroup()
    for part in parts:
        is_cn = bool(re.match(r"[\u4e00-\u9fff]", part))
        g.add(Text(part, font=CN if is_cn else MONO, font_size=size, color=col))
    return g.arrange(RIGHT, buff=0.02)


class MarkupVsText(Scene):
    """MarkupText 不是 Text：继承 SVGMobject，t2c/t2g 会 TypeError。"""

    def construct(self):
        title = VGroup(
            Text("MarkupText", font=MONO, font_size=30, color=BLUE_B),
            Text(" 与 ", font=CN, font_size=26, color=BLUE_B),
            Text("Text", font=MONO, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        mro = VGroup(
            Text("MRO 实测：", font=CN, font_size=16, color=GREY_A),
            Text("MarkupText → SVGMobject → VMobject → Mobject", font=MONO, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.06).move_to(UP * 2.45)
        self.play(FadeIn(mro, shift=UP * 0.08), run_time=0.6)

        def side(head_cn, head_mono, lines, x, col):
            box = RoundedRectangle(corner_radius=0.16, width=5.6, height=3.7,
                                   stroke_color=col, stroke_width=2,
                                   fill_color=col, fill_opacity=0.06)
            head = VGroup(Text(head_cn, font=CN, font_size=17, color=col),
                          Text(head_mono, font=MONO, font_size=15, color=GREY_A)
                          ).arrange(DOWN, buff=0.08)
            head.move_to(box.get_top() + DOWN * 0.42)
            body = VGroup(*[mix(ln, size=14, col=WHITE)
                            for ln in lines]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            body.move_to(box.get_center() + DOWN * 0.32)
            return VGroup(box, head, body).move_to(RIGHT * x + DOWN * 0.15)

        left = side("MarkupText 支持", "font / slant / weight / gradient",
                    ["b 粗体    i 斜体", "sup 上标  sub 下标", "fgcolor 前景色",
                     "bgcolor 背景色", "gradient 渐变", "overline / underline"], -3.0, TEAL)
        right = side("Text 独有参数", "MarkupText 传进去会报错",
                     ["t2c={...}", "t2g={...}", "t2f / t2s / t2w", "→ TypeError:",
                      "unexpected keyword", "argument 't2c'"], 3.0, RED)
        self.play(FadeIn(left, shift=UP * 0.12), FadeIn(right, shift=UP * 0.12), run_time=0.9)
        self.wait(1.0)

        tip = VGroup(
            Text("要按子串改色，用 ", font=CN, font_size=16, color=YELLOW),
            Text('fgcolor="red"', font=MONO, font_size=16, color=YELLOW),
            Text("，不是 t2c", font=CN, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.95)
        self.play(FadeIn(tip, shift=UP * 0.08), run_time=0.6)
        self.wait(2.6)
