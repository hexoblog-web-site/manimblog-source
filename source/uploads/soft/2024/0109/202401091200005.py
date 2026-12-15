from manim import *

CN = "STLiti"
MONO = "Consolas"


class ShapeFamily(Scene):
    """圆形家族：Circle 半径、Annulus 内外半径、Ellipse 宽高（0.22.1 探针实跑）。"""

    def construct(self):
        title = VGroup(
            Text("圆形家族：", font=CN, font_size=28, color=BLUE_B),
            Text("Circle / Annulus / Ellipse", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        rows = [
            ("Circle(radius=1)", "半径决定直径：width = height = 2r", RED_B),
            ("Annulus(1, 2)", "内半径 1、外半径 2，渲染两圈之间的环带", TEAL),
            ("Ellipse(4, 2)", "宽 4、高 2；两者相等时就是标准圆", GOLD),
        ]
        shapes = [
            Circle(radius=0.78, color=RED_B),
            Annulus(inner_radius=0.44, outer_radius=0.82, color=TEAL),
            Ellipse(width=1.56, height=0.78, color=GOLD),
        ]
        cards = VGroup()
        for i, ((code_txt, note, col), shp) in enumerate(zip(rows, shapes)):
            y = 1.65 - i * 1.7
            bg = RoundedRectangle(
                width=11.9, height=1.45, corner_radius=0.12,
                stroke_color=col, stroke_width=1.5,
                fill_color=col, fill_opacity=0.07,
            ).move_to([0, y, 0])
            shp.move_to([-4.75, y, 0])
            label = Text(code_txt, font=MONO, font_size=19, color=col).move_to([-1.4, y + 0.36, 0])
            desc = Text(note, font=CN, font_size=15, color=GREY_B).move_to([1.0, y - 0.33, 0])
            cards.add(VGroup(bg, shp, label, desc))

        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.3) for c in cards],
                              lag_ratio=0.22), run_time=2.2)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("Circle", font=MONO, font_size=15, color=YELLOW),
            Text(" 与 ", font=CN, font_size=15, color=YELLOW),
            Text("Ellipse", font=MONO, font_size=15, color=YELLOW),
            Text(" 都是 32 点 / 9 段；", font=CN, font_size=15, color=YELLOW),
            Text("Annulus", font=MONO, font_size=15, color=YELLOW),
            Text(" 是 64 点。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.0)
