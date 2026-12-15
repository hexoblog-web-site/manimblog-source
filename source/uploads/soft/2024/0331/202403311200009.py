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


class ColorGradientDemo(Scene):
    """颜色：fgcolor / bgcolor / gradient 标签，像素级实渲全部生效。"""

    def construct(self):
        title = VGroup(
            Text("颜色与渐变", font=CN, font_size=31, color=BLUE_B),
            Text("  fgcolor / bgcolor / gradient", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        rows = [
            ('<span fgcolor="red">前景色 red</span>',
             MarkupText('<span fgcolor="red">前景色 red</span>', font=CN, font_size=26), 2.0, RED),
            ('<span bgcolor="blue">背景色 blue</span>',
             MarkupText('<span bgcolor="blue">背景色 blue</span>', font=CN, font_size=26), 0.95, BLUE),
            ('<gradient from="green" to="yellow">渐变</gradient>',
             MarkupText('<gradient from="green" to="yellow">渐变文字</gradient>', font=CN, font_size=26), -0.10, GREEN),
        ]
        cards = VGroup()
        for tag, dm, y, col in rows:
            box = RoundedRectangle(corner_radius=0.14, width=11.0, height=0.98,
                                   stroke_color=col, stroke_width=2,
                                   fill_color=col, fill_opacity=0.06)
            tg = mix(tag, size=14, col=col)
            tg.move_to(box.get_left() + RIGHT * 2.35)
            dm.move_to(box.get_center() + RIGHT * 1.6)
            cards.add(VGroup(box, tg, dm).move_to(UP * y))
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in cards],
                              lag_ratio=0.18), run_time=1.3)
        self.wait(1.2)

        note = VGroup(
            Text("fgcolor 也可用 ", font=CN, font_size=16, color=GREY_A),
            Text("foreground", font=MONO, font_size=16, color=GREY_A),
            Text("；bgcolor 对应 ", font=CN, font_size=16, color=GREY_A),
            Text("background", font=MONO, font_size=16, color=GREY_A),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 1.5)
        note2 = VGroup(
            Text("gradient 是 Manim 自己提取的标签，", font=CN, font_size=16, color=YELLOW),
        ).arrange(RIGHT).next_to(note, DOWN, buff=0.16)
        note3 = Text("先用正则取出来，再交给 Pango 渲染", font=CN, font_size=16, color=YELLOW)
        note3.next_to(note2, DOWN, buff=0.12)
        self.play(FadeIn(note, shift=UP * 0.08), FadeIn(note2, shift=UP * 0.08),
                  FadeIn(note3, shift=UP * 0.08), run_time=0.8)
        self.wait(2.6)
