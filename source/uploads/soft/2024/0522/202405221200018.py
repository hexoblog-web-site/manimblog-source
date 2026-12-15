from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"

COLORS = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE,
          PINK, TEAL, MAROON, GOLD, DARK_BLUE, LIGHT_GRAY]


class TrajectoryVariants(Scene):
    """同一套 UpdateFromAlphaFunc 模板，换四条轨迹。"""

    def construct(self):
        title = Text("换一条轨迹，只改一行", font=CN, font_size=30, color=BLUE_B)
        title.to_edge(UP, buff=0.25)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        N = 24
        R = 1.05

        def radial(center, phase_fn, label, col):
            lines, dots, anims = [], [], []
            for i in range(N):
                ang = i * PI / N
                ln = Line(center + R * np.array([-np.cos(ang), -np.sin(ang), 0]),
                          center + R * np.array([np.cos(ang), np.sin(ang), 0]),
                          color=GRAY, stroke_opacity=0.3, stroke_width=1.2)
                lines.append(ln)
                d = Dot(ln.point_from_proportion(0.5 + 0.5 * np.sin(TAU - ang)),
                        color=COLORS[i % len(COLORS)], radius=0.06)
                dots.append(d)
                ph = phase_fn(i)
                def upd(mob, alpha, line=ln, phase=ph):
                    mob.move_to(line.point_from_proportion(
                        0.5 + 0.5 * np.sin(alpha * 2 * TAU - phase)))
                anims.append(UpdateFromAlphaFunc(d, upd, run_time=3.2, rate_func=linear))
            tag = Text(label, font=CN, font_size=18, color=col)
            tag.next_to(VGroup(*lines), DOWN, buff=0.22)
            return VGroup(*lines, *dots), anims, tag

        def ellipse(center, label, col):
            ell = Ellipse(width=2.1, height=1.4, color=GRAY, stroke_opacity=0.35,
                          stroke_width=1.4).move_to(center)
            dots, anims = [], []
            for i in range(N):
                p0 = (i / N) % 1.0
                d = Dot(ell.point_from_proportion(p0), color=COLORS[i % len(COLORS)], radius=0.06)
                dots.append(d)
                def upd(mob, alpha, base=p0):
                    mob.move_to(ell.point_from_proportion((base + alpha * 2) % 1.0))
                anims.append(UpdateFromAlphaFunc(d, upd, run_time=3.2, rate_func=linear))
            tag = Text(label, font=CN, font_size=18, color=col)
            tag.next_to(ell, DOWN, buff=0.3)
            return VGroup(ell, *dots), anims, tag

        positions = [LEFT * 3.5 + UP * 1.55, RIGHT * 3.5 + UP * 1.55,
                     LEFT * 3.5 + DOWN * 1.55, RIGHT * 3.5 + DOWN * 1.55]

        g1, a1, t1 = radial(positions[0], lambda i: i * PI / N, "径向正弦（原版）", TEAL)
        g2, a2, t2 = radial(positions[1], lambda i: 0.0, "所有球同相位", ORANGE)
        g3, a3, t3 = radial(positions[2], lambda i: 2 * i * PI / N, "相位乘 2", PURPLE)
        g4, a4, t4 = ellipse(positions[3], "换成椭圆轨迹", BLUE)

        self.play(Create(g1), Create(g2), Create(g3), Create(g4),
                  FadeIn(t1), FadeIn(t2), FadeIn(t3), FadeIn(t4), run_time=1.2)
        self.wait(0.2)
        self.play(LaggedStart(*a1, lag_ratio=0, run_time=3.2),
                  LaggedStart(*a2, lag_ratio=0, run_time=3.2),
                  LaggedStart(*a3, lag_ratio=0, run_time=3.2),
                  LaggedStart(*a4, lag_ratio=0, run_time=3.2))

        tip = Text("前三个只改了 phase，第四个只换了取点对象", font=CN,
                   font_size=19, color=GREY_A)
        tip.to_edge(DOWN, buff=0.18)
        self.play(FadeIn(tip, shift=UP * 0.08), run_time=0.5)
        self.wait(1.6)
