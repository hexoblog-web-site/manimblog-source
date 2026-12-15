from manim import *

CN = "STLiti"
MONO = "Consolas"


class PolyFillBasics(Scene):
    """0.22.1 实跑：Polygon/RegularPolygon 默认 fill_opacity=0，fill_color 要配合透明度。"""

    def construct(self):
        title = VGroup(
            Text("填充三要素：", font=CN, font_size=32, color=BLUE_B),
            Text("fill_color + fill_opacity", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        # 三个正多边形：默认 / 半透明 / 不透明
        shapes = VGroup(
            RegularPolygon(n=3, fill_color=YELLOW, fill_opacity=0,
                           stroke_color=YELLOW, stroke_width=3)
            .scale(1.15).shift(LEFT * 4.2),
            RegularPolygon(n=4, fill_color=YELLOW, fill_opacity=0.4,
                           stroke_color=YELLOW, stroke_width=3)
            .scale(1.15),
            RegularPolygon(n=6, fill_color=YELLOW, fill_opacity=1.0,
                           stroke_color=YELLOW, stroke_width=3)
            .scale(1.15).shift(RIGHT * 4.2),
        )
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.3) for s in shapes],
                              lag_ratio=0.25), run_time=1.2)

        labels = VGroup(
            Text("默认 0", font=CN, font_size=19, color=GREY_B),
            Text("0.4", font=MONO, font_size=19, color=GREY_B),
            Text("1.0", font=MONO, font_size=19, color=GREY_B),
        )
        for lab, s in zip(labels, shapes):
            lab.next_to(s, DOWN, buff=0.35)
        self.play(FadeIn(labels), run_time=0.5)
        self.wait(0.6)

        # 第一个：只给 fill_color 仍不可见；补上 fill_opacity 才显色
        hint = Text("只给 fill_color 不够，还要 fill_opacity > 0",
                    font=CN, font_size=20, color=GOLD)
        hint.next_to(title, DOWN, buff=0.45)
        self.play(FadeIn(hint), run_time=0.5)
        self.play(shapes[0].animate.set_fill(YELLOW, 0.4), run_time=0.9)
        self.wait(0.6)

        note = VGroup(
            Text("实测：Polygon / RegularPolygon 默认 ", font=CN, font_size=18, color=GREY_B),
            Text("fill_opacity=0", font=MONO, font_size=18, color=TEAL),
            Text("，只描边不填充。", font=CN, font_size=18, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 3.1)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.6)
