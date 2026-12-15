from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"

COLORS = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE,
          PINK, TEAL, MAROON, GOLD, DARK_BLUE, LIGHT_GRAY]


class ClosureTrap(Scene):
    """同一个循环里建 12 个回调，忘绑默认参数会全部指向最后一条线。"""

    def construct(self):
        title = Text("闭包里那个 ln 是谁", font=CN, font_size=32, color=BLUE_B)
        title.to_edge(UP, buff=0.3)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        N = 12

        def build(center, wrong):
            lines, dots = [], []
            for i in range(N):
                ang = i * PI / N
                ln = Line(center + 1.5 * np.array([-np.cos(ang), -np.sin(ang), 0]),
                          center + 1.5 * np.array([np.cos(ang), np.sin(ang), 0]),
                          color=GRAY, stroke_opacity=0.35, stroke_width=1.5)
                lines.append(ln)
                dots.append(Dot(ln.point_from_proportion(0.5 + 0.5 * np.sin(TAU - ang)),
                                color=COLORS[i], radius=0.1))
            anims = []
            for i, (d, ln) in enumerate(zip(dots, lines)):
                ph = i * PI / N
                if wrong:
                    def upd(mob, alpha, phase=ph):
                        ratio = 0.5 + 0.5 * np.sin(alpha * 1.5 * TAU - phase)
                        mob.move_to(ln.point_from_proportion(ratio))
                else:
                    def upd(mob, alpha, line=ln, phase=ph):
                        ratio = 0.5 + 0.5 * np.sin(alpha * 1.5 * TAU - phase)
                        mob.move_to(line.point_from_proportion(ratio))
                anims.append(UpdateFromAlphaFunc(d, upd, run_time=2.6, rate_func=linear))
            return lines, dots, anims

        left_c, right_c = LEFT * 3.6 + DOWN * 0.55, RIGHT * 3.6 + DOWN * 0.55
        l1, d1, a1 = build(left_c, wrong=False)
        l2, d2, a2 = build(right_c, wrong=True)

        t1 = Text("绑了 line=ln", font=CN, font_size=21, color=GREEN)
        t1.next_to(VGroup(*l1), UP, buff=0.25)
        t2 = Text("忘了绑", font=CN, font_size=21, color=RED_B)
        t2.next_to(VGroup(*l2), UP, buff=0.25)

        self.play(Create(VGroup(*l1)), Create(VGroup(*l2)),
                  FadeIn(t1), FadeIn(t2), run_time=0.8)
        self.play(*[GrowFromCenter(d) for d in d1], *[GrowFromCenter(d) for d in d2],
                  run_time=0.6)
        self.wait(0.3)

        self.play(LaggedStart(*a1, lag_ratio=0, run_time=2.6),
                  LaggedStart(*a2, lag_ratio=0, run_time=2.6))

        cap1 = Text("12 个球各走各的线", font=CN, font_size=19, color=GREEN)
        cap1.next_to(VGroup(*l1), DOWN, buff=0.35)
        cap2 = Text("12 个球挤在同一条线上", font=CN, font_size=19, color=RED_B)
        cap2.next_to(VGroup(*l2), DOWN, buff=0.35)
        self.play(FadeIn(cap1, shift=UP * 0.08), FadeIn(cap2, shift=UP * 0.08), run_time=0.6)

        tip = Text("循环结束后 ln 只剩最后一条，闭包读的就是它", font=CN,
                   font_size=20, color=ORANGE)
        tip.to_edge(DOWN, buff=0.3)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.6)
        self.wait(2.2)
