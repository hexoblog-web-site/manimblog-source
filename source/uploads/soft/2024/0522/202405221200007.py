from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"

COLORS = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE,
          PINK, TEAL, MAROON, GOLD, DARK_BLUE, LIGHT_GRAY]


class PhaseBuildUp(Scene):
    """球数从 1 加到 48，看「旋转」是怎么长出来的。"""

    def construct(self):
        title = Text("一颗球看不出旋转", font=CN, font_size=32, color=BLUE_B)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        notes = {1: "一条线、一个球，只能来回", 4: "四个方向，开始有形状",
                 12: "看得出风车的形状了", 48: "闭合的环，看不出起点了"}
        prev = None
        for n in (1, 4, 12, 48):
            lines, dots = [], []
            for i in range(n):
                ang = i * PI / n
                ln = Line(1.45 * 2 * np.array([-np.cos(ang), -np.sin(ang), 0]),
                          1.45 * 2 * np.array([np.cos(ang), np.sin(ang), 0]),
                          color=GRAY, stroke_opacity=0.32, stroke_width=1.5)
                lines.append(ln)
                dots.append(Dot(ln.point_from_proportion(0.5 + 0.5 * np.sin(TAU - ang)),
                                color=COLORS[i % len(COLORS)], radius=0.085))
            grp = VGroup(*lines, *dots)

            tag = VGroup(
                Text("%d 个球" % n, font=CN, font_size=24, color=YELLOW),
                Text("%d 条直线" % n, font=CN, font_size=18, color=GREY_B),
            ).arrange(DOWN, buff=0.1).to_corner(UR, buff=0.5)
            note = Text(notes[n], font=CN, font_size=20, color=TEAL)
            note.to_edge(DOWN, buff=0.55)
            tag.add(note)

            enters = [Create(VGroup(*lines))] + [GrowFromCenter(d) for d in dots] + [FadeIn(tag)]
            if prev is not None:
                enters.append(FadeOut(prev))
            self.play(*enters, run_time=0.55)
            prev = VGroup(*lines, *dots, tag)

            anims = []
            for i, (d, ln) in enumerate(zip(dots, lines)):
                ph = i * PI / n
                def upd(mob, alpha, line=ln, phase=ph):
                    ratio = 0.5 + 0.5 * np.sin(alpha * 1.5 * TAU - phase)
                    mob.move_to(line.point_from_proportion(ratio))
                anims.append(UpdateFromAlphaFunc(d, upd, run_time=1.1, rate_func=linear))
            self.play(LaggedStart(*anims, lag_ratio=0, run_time=1.1))

        self.play(FadeOut(prev), run_time=0.35)
        end = Text("球越多，相位差越密，环就越完整", font=CN, font_size=22, color=TEAL)
        end.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(end, shift=UP * 0.1), run_time=0.5)

        # 收尾再放一次 48 球
        lines, dots = [], []
        for i in range(48):
            ang = i * PI / 48
            ln = Line(2.9 * np.array([-np.cos(ang), -np.sin(ang), 0]),
                      2.9 * np.array([np.cos(ang), np.sin(ang), 0]),
                      color=GRAY, stroke_opacity=0.28, stroke_width=1.2)
            lines.append(ln)
            dots.append(Dot(ln.point_from_proportion(0.5 + 0.5 * np.sin(TAU - ang)),
                            color=COLORS[i % len(COLORS)], radius=0.07))
        self.play(Create(VGroup(*lines)), run_time=0.6)
        self.play(*[GrowFromCenter(d) for d in dots], run_time=0.45)
        anims = []
        for i, (d, ln) in enumerate(zip(dots, lines)):
            ph = i * PI / 48
            def upd(mob, alpha, line=ln, phase=ph):
                ratio = 0.5 + 0.5 * np.sin(alpha * 1.5 * TAU - phase)
                mob.move_to(line.point_from_proportion(ratio))
            anims.append(UpdateFromAlphaFunc(d, upd, run_time=2.4, rate_func=linear))
        self.play(LaggedStart(*anims, lag_ratio=0, run_time=2.4))
        self.wait(0.8)
