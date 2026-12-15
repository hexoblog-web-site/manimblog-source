from manim import *

CN = "STLiti"
MONO = "Consolas"


class PlotAndPathShift(Scene):
    """0.22.1 实跑：plot 曲线 shift 用场景单位；MoveAlongPath 让对象沿路径移动。"""

    def construct(self):
        title = VGroup(
            Text("曲线与路径平移：", font=CN, font_size=29, color=BLUE_B),
            Text("plot().shift / MoveAlongPath", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.18).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        axes = Axes(x_range=[-3, 3, 1], y_range=[-2, 2, 1],
                    x_length=6, y_length=4, tips=False).shift(LEFT * 3.7)
        graph = axes.plot(lambda x: 0.25 * x ** 2, x_range=[-2, 2],
                          color=BLUE_B, stroke_width=4)
        self.play(Create(axes), run_time=0.7)
        self.play(Create(graph), run_time=0.8)
        cap1 = VGroup(
            Text("plot 曲线 ", font=CN, font_size=14, color=GREY_B),
            Text("shift(UP)", font=MONO, font_size=14, color=TEAL),
            Text(" 用场景单位", font=CN, font_size=14, color=GREY_B),
        ).arrange(RIGHT, buff=0.04).next_to(axes, DOWN, buff=0.28)
        self.play(FadeIn(cap1), run_time=0.35)
        self.play(graph.animate.shift(UP), run_time=0.8)
        self.wait(0.3)

        arc = Arc(radius=1.6, angle=PI, arc_center=RIGHT * 3.9 + DOWN * 0.6,
                  color=TEAL, stroke_width=3)
        dot = Dot(radius=0.12, color=GOLD).move_to(arc.point_from_proportion(0))
        self.play(Create(arc), FadeIn(dot), run_time=0.6)
        self.play(MoveAlongPath(dot, arc), run_time=1.4)
        cap2 = VGroup(
            Text("沿路径移动：", font=CN, font_size=14, color=GREY_B),
            Text("MoveAlongPath", font=MONO, font_size=14, color=GOLD),
        ).arrange(RIGHT, buff=0.06).next_to(arc, DOWN, buff=0.35)
        self.play(FadeIn(cap2), run_time=0.35)

        note = VGroup(
            Text("实测：plot 返回 ParametricFunction；", font=CN, font_size=13, color=GREY_B),
            Text("shift(UP)", font=MONO, font_size=13, color=TEAL),
            Text(" 后中心上移 1 个场景单位。", font=CN, font_size=13, color=GREY_B),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.5)
