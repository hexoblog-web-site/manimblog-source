from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"

COLORS = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE,
          PINK, TEAL, MAROON, GOLD, DARK_BLUE, LIGHT_GRAY]


def radial_group(n, radius=1.3, dot_r=0.07, line_op=0.3):
    """按原稿算法铺 n 条过原点的直线，并给出 n 个球的初始位置。"""
    lines, dots = [], []
    for i in range(n):
        ang = i * PI / n
        ln = Line(radius * 2 * np.array([-np.cos(ang), -np.sin(ang), 0]),
                  radius * 2 * np.array([np.cos(ang), np.sin(ang), 0]),
                  color=GRAY, stroke_opacity=line_op, stroke_width=1.5)
        lines.append(ln)
        st = ln.point_from_proportion(0.5 + 0.5 * np.sin(TAU - ang))
        dots.append(Dot(st, color=COLORS[i % len(COLORS)], radius=dot_r))
    return lines, dots


def sine_anims(dots, lines, cycles=2.0, run_time=1.5, phase_fn=None):
    """每球一个 UpdateFromAlphaFunc；默认参数把 line/phase 绑进闭包。"""
    anims = []
    n = len(dots)
    for i, (d, ln) in enumerate(zip(dots, lines)):
        ph = (i * PI / n) if phase_fn is None else phase_fn(i, n)
        def upd(mob, alpha, line=ln, phase=ph):
            ratio = 0.5 + 0.5 * np.sin(alpha * cycles * TAU - phase)
            mob.move_to(line.point_from_proportion(ratio))
        anims.append(UpdateFromAlphaFunc(d, upd, run_time=run_time, rate_func=linear))
    return anims


class RadialSineFull(Scene):
    """原稿那个效果的完整版：48 条直线 + 48 个球，相位差形成旋转。"""

    def construct(self):
        title = Text("48 个球，一起画出一个环", font=CN, font_size=32, color=BLUE_B)
        title.to_edge(UP, buff=0.32)
        sub = Text("num_dots=48  cycles=2  run_time=6", font=MONO, font_size=17, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.1)
        self.play(FadeIn(title, shift=DOWN * 0.15), FadeIn(sub), run_time=0.7)

        lines, dots = radial_group(48)
        core = Dot(ORIGIN, radius=0.04, color=GREY_B)

        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.012, run_time=1.2),
                  FadeIn(core), run_time=1.2)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.012, run_time=1.0),
                  run_time=1.0)
        self.wait(0.3)

        anims = sine_anims(dots, lines, cycles=2.0, run_time=6.0)
        self.play(LaggedStart(*anims, lag_ratio=0, run_time=6.0))

        note = Text("48 个球同时起步，错开的是相位，不是时间", font=CN, font_size=20, color=TEAL)
        note.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.5)
        self.wait(1.2)

        self.play(*[FadeOut(d) for d in dots], *[FadeOut(l) for l in lines],
                  FadeOut(core), FadeOut(sub), run_time=0.8)
        self.wait(0.4)
