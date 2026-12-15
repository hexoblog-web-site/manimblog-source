from manim import *

CN = "STLiti"
MONO = "Consolas"


class ArcVsCircle(Scene):
    """Arc 与 Circle：闭合性、start_angle/angle、num_components 与点数（实跑）。"""

    def construct(self):
        title = VGroup(
            Text("圆弧与整圆：", font=CN, font_size=28, color=BLUE_B),
            Text("Arc vs Circle", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        circ = Circle(radius=1.05, color=RED_B).move_to([-3.5, 0.4, 0])
        arc = Arc(radius=1.05, start_angle=0, angle=PI / 2,
                  color=TEAL, stroke_width=6).move_to([3.5, 0.4, 0])
        c_lab = Text("Circle：闭合 360°", font=CN, font_size=16, color=RED_B).move_to([-3.5, -1.2, 0])
        a_lab = Text("Arc：只画一段", font=CN, font_size=16, color=TEAL).move_to([3.5, -1.2, 0])
        self.play(Create(circ), FadeIn(c_lab), run_time=1.2)
        self.play(Create(arc), FadeIn(a_lab), run_time=1.0)

        rows = [
            ("num_components=4", "12 点"),
            ("num_components=8", "28 点"),
            ("num_components=9", "32 点（默认）"),
        ]
        info = VGroup()
        for i, (code_txt, pts) in enumerate(rows):
            y = -1.95 - i * 0.42
            info.add(VGroup(
                Text(code_txt, font=MONO, font_size=14, color=BLUE_B),
                Text("  ->  ", font=MONO, font_size=14, color=GREY_B),
                Text(pts, font=CN, font_size=14, color=GOLD),
            ).arrange(RIGHT, buff=0.08).move_to([0, y, 0]))
        self.play(LaggedStart(*[FadeIn(r) for r in info], lag_ratio=0.18), run_time=1.2)

        note = VGroup(
            Text("实测点数公式：", font=CN, font_size=15, color=YELLOW),
            Text("4 x num_components - 4", font=MONO, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 3.35)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.9)
