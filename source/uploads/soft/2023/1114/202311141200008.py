from manim import *

CN = "STLiti"
MONO = "Consolas"


class PassingFlashCircle(Scene):
    """ShowPassingFlash 沿圆扫过：time_width 是占整条曲线的比例，扫过区间随 alpha 前移。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("ShowPassingFlash 扫过", font=CN, font_size=28, color=BLUE_B),
            Text("  time_width", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        def panel(x, tw, col):
            base = Circle(radius=1.15, color=GRAY_C, stroke_width=6).shift(RIGHT * x + DOWN * 0.25)
            flash = Circle(radius=1.15, color=col, stroke_width=9).shift(RIGHT * x + DOWN * 0.25)
            lab = VGroup(
                Text("time_width=", font=MONO, font_size=15, color=col),
                Text("%.1f" % tw, font=MONO, font_size=15, color=col),
            ).arrange(RIGHT, buff=0.02).next_to(base, DOWN, buff=0.45)
            return base, flash, lab

        b1, f1, l1 = panel(-3.2, 0.1, YELLOW)
        b2, f2, l2 = panel(3.2, 0.5, TEAL)
        self.play(FadeIn(b1, b2, l1, l2), run_time=0.7)

        self.play(
            ShowPassingFlash(f1, time_width=0.1, run_time=2.6),
            ShowPassingFlash(f2, time_width=0.5, run_time=2.6),
        )
        self.wait(0.2)

        note = VGroup(
            Text("扫光宽度由 ", font=CN, font_size=15, color=GRAY_B),
            Text("time_width", font=MONO, font_size=15, color=GRAY_B),
            Text(" 决定（默认 ", font=CN, font_size=15, color=GRAY_B),
            Text("0.1", font=MONO, font_size=15, color=GRAY_B),
            Text("）；源码里 ", font=CN, font_size=15, color=GRAY_B),
            Text("remover=True", font=MONO, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.42)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.3)
