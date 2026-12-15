from manim import *

CN = "STLiti"
MONO = "Consolas"


class UnderlineDemo(Scene):
    """划线：overline / underline single|double|error / strikethrough。"""

    def construct(self):
        title = VGroup(
            Text("划线样式", font=CN, font_size=31, color=BLUE_B),
            Text("  Text 做不到的功能", font=CN, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        rows = [
            ('overline="single"',
             MarkupText('<span overline="single" overline_color="green">上划线</span>', font=CN, font_size=25), 2.02, GREEN),
            ('underline="single"',
             MarkupText('<span underline="single" underline_color="blue">单下划线</span>', font=CN, font_size=25), 1.00, BLUE),
            ('underline="double"',
             MarkupText('<span underline="double" underline_color="blue">双下划线</span>', font=CN, font_size=25), -0.02, BLUE),
            ('strikethrough="true"',
             MarkupText('<span strikethrough="true" strikethrough_color="red">删除线</span>', font=CN, font_size=25), -1.04, RED),
            ('underline="error"',
             MarkupText('<span underline="error" underline_color="yellow">波浪线</span>', font=CN, font_size=25), -2.06, YELLOW),
        ]
        cards = VGroup()
        for tag, dm, y, col in rows:
            box = RoundedRectangle(corner_radius=0.12, width=11.2, height=0.9,
                                   stroke_color=col, stroke_width=2,
                                   fill_color=col, fill_opacity=0.06)
            tg = Text(tag, font=MONO, font_size=14, color=col)
            tg.move_to(box.get_left() + RIGHT * 1.85)
            dm.move_to(box.get_center() + RIGHT * 1.35)
            cards.add(VGroup(box, tg, dm).move_to(UP * y))
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.15) for c in cards],
                              lag_ratio=0.12), run_time=1.5)
        self.wait(1.2)

        self.play(*[Indicate(c[1]) for c in cards[1:3]], run_time=0.9)
        tip = VGroup(
            Text("underline 有 ", font=CN, font_size=16, color=YELLOW),
            Text("none / single / double / error", font=MONO, font_size=15, color=YELLOW),
            Text(" 四档，error 画波浪线", font=CN, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.05)
        self.play(FadeIn(tip, shift=UP * 0.08), run_time=0.6)
        self.wait(2.6)
