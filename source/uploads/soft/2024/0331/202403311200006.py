from manim import *

CN = "STLiti"
MONO = "Consolas"


class FontFamilyDemo(Scene):
    """字体：<tt> 与 span font_family；warn_missing_font 控制缺失告警。"""

    def construct(self):
        title = VGroup(
            Text("字体怎么设", font=CN, font_size=31, color=BLUE_B),
            Text("  <tt> / font_family", font=MONO, font_size=23, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        def card(tag, dm, col, y):
            box = RoundedRectangle(corner_radius=0.14, width=10.6, height=1.0,
                                   stroke_color=col, stroke_width=2,
                                   fill_color=col, fill_opacity=0.07)
            tg = Text(tag, font=MONO, font_size=16, color=col)
            tg.move_to(box.get_left() + RIGHT * 1.85)
            dm.move_to(box.get_center() + RIGHT * 1.2)
            return VGroup(box, tg, dm).move_to(UP * y)

        rows = [
            card("<tt>...</tt>", MarkupText("<tt>Hello Manim</tt>", font=MONO, font_size=25), TEAL, 2.0),
            card('font_family="Consolas"',
                 MarkupText('<span font_family="Consolas">Hello Manim</span>', font=MONO, font_size=25), BLUE, 0.95),
            card('font_family="STLiti"',
                 MarkupText('<span font_family="STLiti">中文测试</span>', font=CN, font_size=25), PURPLE, -0.10),
        ]
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows],
                              lag_ratio=0.18), run_time=1.3)
        self.wait(1.2)

        note = VGroup(
            Text("英文代码串用 ", font=CN, font_size=17, color=GREY_A),
            Text("Consolas", font=MONO, font_size=17, color=GREY_A),
            Text("，中文用 ", font=CN, font_size=17, color=GREY_A),
            Text("STLiti", font=MONO, font_size=17, color=GREY_A),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 1.55)
        warn = VGroup(
            Text("缺失字体时 ", font=CN, font_size=17, color=YELLOW),
            Text("warn_missing_font=False", font=MONO, font_size=16, color=YELLOW),
            Text(" 可关掉告警", font=CN, font_size=17, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).next_to(note, DOWN, buff=0.18)
        block = VGroup(
            Text("中英混排不要塞进同一个 ", font=CN, font_size=16, color=RED),
            Text("Text", font=MONO, font_size=16, color=RED),
            Text("，拆开再 ", font=CN, font_size=16, color=RED),
            Text("VGroup.arrange(RIGHT)", font=MONO, font_size=15, color=RED),
        ).arrange(RIGHT, buff=0.04).next_to(warn, DOWN, buff=0.18)
        self.play(FadeIn(note, shift=UP * 0.08), FadeIn(warn, shift=UP * 0.08),
                  FadeIn(block, shift=UP * 0.08), run_time=0.8)
        self.wait(2.6)
