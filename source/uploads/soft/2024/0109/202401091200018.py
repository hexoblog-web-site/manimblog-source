from manim import *

CN = "STLiti"
MONO = "Consolas"


class SurroundFactor(Scene):
    """surround(buffer_factor)：>=1 外切、<1 内切；实测 width 随因子缩放。"""

    def construct(self):
        title = VGroup(
            Text("圆环绕图形：", font=CN, font_size=28, color=BLUE_B),
            Text("surround(buffer_factor)", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        cases = [
            (0.5, "内切", "width=1.414", RED_B),
            (1.0, "外切", "width=2.828", TEAL),
            (1.5, "更外", "width=4.243", GOLD),
        ]
        items = VGroup()
        for i, (bf, tag, width_txt, col) in enumerate(cases):
            x = -4.2 + i * 4.2
            sq = Square(side_length=2, color=GREY_B).move_to([x, 0.35, 0])
            circle = Circle(color=col).surround(sq, buffer_factor=bf)
            bg = RoundedRectangle(
                width=3.7, height=3.5, corner_radius=0.12,
                stroke_color=col, stroke_width=1.5,
                fill_color=col, fill_opacity=0.06,
            ).move_to([x, 0.35, 0])
            lab = VGroup(
                Text("buffer=", font=CN, font_size=14, color=GREY_B),
                Text("%.1f" % bf, font=MONO, font_size=15, color=col),
            ).arrange(RIGHT, buff=0.05).move_to([x, 2.28, 0])
            desc = VGroup(
                Text(tag, font=CN, font_size=15, color=col),
                Text("  ", font=MONO, font_size=12, color=GREY_B),
                Text(width_txt, font=MONO, font_size=13, color=GREY_B),
            ).arrange(RIGHT, buff=0.05).move_to([x, -1.62, 0])
            items.add(VGroup(bg, sq, circle, lab, desc))

        self.play(LaggedStart(*[FadeIn(it, shift=UP * 0.3) for it in items],
                              lag_ratio=0.24), run_time=1.9)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("buffer_factor", font=MONO, font_size=15, color=YELLOW),
            Text(" 缩放的是包围尺寸；", font=CN, font_size=15, color=YELLOW),
            Text("radius", font=MONO, font_size=15, color=YELLOW),
            Text(" 属性仍保留原始值 1。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.9)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.0)
