from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"
UNIT = 10 / (4 * PI)


class CurveReveal(Scene):
    """曲线绘制动画：Create 逐点展开 + pointwise_become_partial 按比例揭示。"""

    def construct(self):
        title = VGroup(
            Text("曲线绘制动画：", font=CN, font_size=25, color=BLUE_B),
            Text("Create", font=MONO, font_size=19, color=BLUE_B),
            Text(" 与 ", font=CN, font_size=21, color=BLUE_B),
            Text("pointwise_become_partial", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.08).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        axes = Axes(
            x_range=[0, 4 * PI, PI / 2],
            y_range=[-2, 2, 1],
            x_length=10,
            y_length=4 * UNIT,
            tips=False,
            axis_config={"color": BLUE_B, "stroke_width": 2.5},
        ).shift(RIGHT * 1.0)
        labels = VGroup(
            Text("x", font=MONO, font_size=18, color=BLUE_B).next_to(
                axes.c2p(4 * PI, 0), RIGHT, buff=0.12),
            Text("y", font=MONO, font_size=18, color=BLUE_B).next_to(
                axes.c2p(0, 2), UP, buff=0.12),
            *[MathTex(r"\pi" if k == 1 else r"%d\pi" % k,
                      font_size=20, color=GREY_B).move_to(axes.c2p(k * PI, -0.32))
              for k in range(1, 5)],
        )
        self.play(Create(axes), FadeIn(labels), run_time=1.3)

        graph = axes.plot(np.sin, x_range=[0, 4 * PI, 0.02],
                          color=YELLOW, stroke_width=3)
        ghost = graph.copy().set_stroke(opacity=0.16)
        self.play(FadeIn(ghost), run_time=0.4)

        t = ValueTracker(0)

        partial = graph.copy()

        def reveal(mob):
            p = max(t.get_value(), 0.02)
            mob.pointwise_become_partial(graph, 0, p)
            mob.set_color(TEAL).set_stroke(width=6)

        partial.add_updater(reveal)

        dot = Dot(graph.get_start(), radius=0.08, color=TEAL).set_z_index(5)

        def dot_update(mob):
            mob.move_to(graph.point_from_proportion(max(t.get_value(), 0.001)))

        dot.add_updater(dot_update)

        def make_guide():
            p = dot.get_center()
            foot = np.array([p[0], axes.get_origin()[1], 0.0])
            if np.linalg.norm(p - foot) < 1e-3:
                return VGroup()
            return DashedLine(p, foot, color=GREY_A, stroke_width=1.5)

        guide = always_redraw(make_guide)
        self.add(partial, dot, guide)

        formula = MathTex(r"y=\sin(x)", font_size=29, color=YELLOW).move_to(
            RIGHT * 5.0 + UP * 2.25)
        self.play(FadeIn(formula), run_time=0.4)

        self.play(t.animate.set_value(1), run_time=3.6, rate_func=linear)
        partial.clear_updaters()
        dot.clear_updaters()
        self.play(FadeOut(ghost), run_time=0.4)

        note = VGroup(
            Text("按 ", font=CN, font_size=15, color=TEAL),
            Text("p: 0→1", font=MONO, font_size=14, color=TEAL),
            Text(" 截取曲线：", font=CN, font_size=15, color=TEAL),
            Text("pointwise_become_partial", font=MONO, font_size=13, color=TEAL),
            Text("；匀速用 ", font=CN, font_size=15, color=TEAL),
            Text("rate_func=linear", font=MONO, font_size=13, color=TEAL),
            Text("。", font=CN, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(0.9)
