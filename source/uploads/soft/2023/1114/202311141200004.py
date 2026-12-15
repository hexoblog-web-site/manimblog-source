from manim import *

CN = "STLiti"
MONO = "Consolas"


class CreateCircleBasics(Scene):
    """Create 画圆基础：从 start_angle=0 起逆时针描边，填充再用 animate.set_fill 渐显。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("Create 画圆", font=CN, font_size=30, color=BLUE_B),
            Text("  Circle · start_angle=0", font=MONO, font_size=17, color=BLUE_B),
            Text(" · 逆时针", font=CN, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        circle = Circle(radius=1.25, color=BLUE, stroke_width=8).shift(DOWN * 0.3)
        start = Dot(circle.point_at_angle(0), radius=0.075, color=YELLOW)
        start_cap = VGroup(
            Text("起点", font=CN, font_size=15, color=YELLOW),
            Text(" angle=0 → RIGHT", font=MONO, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).next_to(start, RIGHT, buff=0.22)
        arc_dir = Arc(
            radius=1.7, start_angle=0.35, angle=PI * 0.55,
            arc_center=circle.get_center(), color=GREEN, stroke_width=3,
        ).add_tip()
        dir_cap = VGroup(
            Text("方向：逆时针", font=CN, font_size=14, color=GREEN),
            Text(" angle>0", font=MONO, font_size=13, color=GREEN),
        ).arrange(RIGHT, buff=0.05).next_to(arc_dir, UP, buff=0.1)

        self.play(FadeIn(start, start_cap, arc_dir, dir_cap), run_time=0.6)
        self.play(Create(circle), run_time=2.4)
        self.wait(0.3)

        self.play(circle.animate.set_fill(BLUE, opacity=0.55), run_time=1.0)

        note = VGroup(
            Text("Create 只画描边；", font=CN, font_size=15, color=GRAY_B),
            Text("rate_func=smooth", font=MONO, font_size=15, color=GRAY_B),
            Text("；0.22.1 默认 ", font=CN, font_size=15, color=GRAY_B),
            Text("lag_ratio=1.0", font=MONO, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.42)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.4)
