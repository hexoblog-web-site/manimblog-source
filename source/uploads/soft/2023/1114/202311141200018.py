from manim import *

CN = "STLiti"
MONO = "Consolas"


class CircleDrawingInPractice(Scene):
    """综合应用：Create 出场 + ShowPassingFlash 扫光 + DrawBorderThenFill 填色 + Uncreate 退场。"""

    def construct(self):
        title = VGroup(
            Text("综合应用：圆的绘制动画", font=CN, font_size=27, color=BLUE_B),
            Text("  Create / Flash / Border / Uncreate", font=MONO, font_size=15, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        left = Circle(radius=1.0, color=BLUE, stroke_width=7).shift(LEFT * 3.2 + UP * 0.45)
        right = Circle(radius=1.0, color=TEAL, fill_opacity=0.5).shift(RIGHT * 3.2 + UP * 0.45)
        llab = VGroup(
            Text("① Create 出场", font=CN, font_size=16, color=BLUE),
        ).next_to(left, DOWN, buff=0.35)
        rlab = VGroup(
            Text("② 扫光强调", font=CN, font_size=16, color=YELLOW),
        ).next_to(right, DOWN, buff=0.35)
        self.play(FadeIn(llab, rlab), run_time=0.5)

        self.play(Create(left, run_time=1.6))
        flash = Circle(radius=1.0, color=YELLOW, stroke_width=10).move_to(left.get_center())
        self.play(ShowPassingFlash(flash, time_width=0.3, run_time=2.0))
        self.play(DrawBorderThenFill(right, run_time=2.4))
        self.wait(0.3)

        cap = VGroup(
            Text("③ Uncreate 退场：", font=CN, font_size=15, color=RED),
            Text("反向擦除", font=CN, font_size=15, color=RED),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 1.35)
        self.play(FadeIn(cap), Uncreate(left, run_time=1.4))
        self.wait(0.3)

        note = VGroup(
            Text("描边出场→", font=CN, font_size=14, color=GRAY_B),
            Text("Create", font=MONO, font_size=14, color=GREEN),
            Text("；扫光→", font=CN, font_size=14, color=GRAY_B),
            Text("ShowPassingFlash", font=MONO, font_size=13, color=YELLOW),
            Text("；描边+填色→", font=CN, font_size=14, color=GRAY_B),
            Text("DrawBorderThenFill", font=MONO, font_size=13, color=TEAL),
            Text("；退场→", font=CN, font_size=14, color=GRAY_B),
            Text("Uncreate", font=MONO, font_size=13, color=RED),
        ).arrange(RIGHT, buff=0.02).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.4)
