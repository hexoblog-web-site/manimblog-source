from manim import *

CN = "STLiti"
MONO = "Consolas"


class SamplingDensity(Scene):
    """采样点数对比：少点折线感 vs 多点平滑。"""

    def construct(self):
        ax = Axes(x_range=[-3, 3, 1], y_range=[-2, 2, 1],
                  x_length=9, y_length=4, tips=False)
        # x_range 第三个数是步长：step 越大采样点越少（实测 1.0→24 点、0.3→约 120 点）
        c1 = ax.plot(lambda x: np.sin(x), x_range=[-3, 3, 1.0], color=YELLOW)
        c2 = ax.plot(lambda x: np.sin(x), x_range=[-3, 3, 0.3], color=TEAL)
        l1 = Text("step=1.0：折线感", font=CN, font_size=20).next_to(c1, UP)
        l2 = Text("step=0.3：平滑", font=CN, font_size=20).next_to(c2, DOWN)
        self.play(Create(ax), run_time=0.5)
        self.play(Create(c1), Create(c2), FadeIn(l1), FadeIn(l2), run_time=1.5)
        self.wait(1.0)
