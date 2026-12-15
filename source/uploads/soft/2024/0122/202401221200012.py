from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"


def gear(r, color):
    g = VGroup(Circle(radius=r, color=color, stroke_width=4))
    for i in range(6):
        a = i * TAU / 6
        p1 = 0.18 * r * np.array([np.cos(a), np.sin(a), 0])
        p2 = 0.88 * r * np.array([np.cos(a), np.sin(a), 0])
        g.add(Line(p1, p2, color=color, stroke_width=3))
    return g


class RotatingSync(Scene):
    """同步：Rotating 是 Animation 子类；AnimationGroup 让多个旋转同起同止（0.22.1 实测）。"""

    def construct(self):
        title = VGroup(
            Text("同步：", font=CN, font_size=29, color=BLUE_B),
            Text("AnimationGroup(Rotating(...), Rotating(...))",
                 font=MONO, font_size=15, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        g1 = gear(1.05, TEAL).shift(LEFT * 3.6 + UP * 0.25)
        g2 = gear(0.72, GOLD).shift(RIGHT * 3.6 + UP * 0.25)
        lab1 = VGroup(
            Text("齿轮 A  ", font=CN, font_size=15, color=TEAL),
            Text("angle=TAU", font=MONO, font_size=14, color=TEAL),
        ).arrange(RIGHT, buff=0.06).next_to(g1, DOWN, buff=0.3)
        lab2 = VGroup(
            Text("齿轮 B  ", font=CN, font_size=15, color=GOLD),
            Text("angle=2*TAU", font=MONO, font_size=14, color=GOLD),
        ).arrange(RIGHT, buff=0.06).next_to(g2, DOWN, buff=0.3)

        self.play(FadeIn(g1), FadeIn(g2), FadeIn(lab1), FadeIn(lab2), run_time=0.6)

        self.play(AnimationGroup(
            Rotating(g1, angle=TAU, axis=OUT, run_time=4.0),
            Rotating(g2, angle=2 * TAU, axis=OUT, run_time=4.0),
            lag_ratio=0,
        ))

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_B),
            Text("AnimationGroup", font=MONO, font_size=15, color=TEAL),
            Text(" 的 ", font=CN, font_size=15, color=GREY_B),
            Text("run_time", font=MONO, font_size=15, color=GOLD),
            Text(" 取子动画最大值，", font=CN, font_size=15, color=GREY_B),
            Text("lag_ratio=0", font=MONO, font_size=15, color=BLUE_B),
            Text(" 时同时起止。", font=CN, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.2)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.9)
