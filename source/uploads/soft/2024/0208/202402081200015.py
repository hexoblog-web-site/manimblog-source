from manim import *

CN = "STLiti"
MONO = "Consolas"


class CoordinateControls(Scene):
    """0.22.1 实跑：set_x/set_y 按绝对坐标定位，get_center/get_x/get_y 读回位置。"""

    def construct(self):
        title = VGroup(
            Text("坐标读写：", font=CN, font_size=31, color=BLUE_B),
            Text("set_x / set_y / get_center", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.18).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        axes = Axes(x_range=[-4, 4, 1], y_range=[-3, 3, 1],
                    x_length=9, y_length=5.2, tips=False)
        self.play(Create(axes), run_time=0.7)

        box = Square(side_length=1.3, fill_color=TEAL, fill_opacity=0.6, stroke_width=3)
        self.play(FadeIn(box), run_time=0.35)
        self.play(box.animate.set_x(-2.5), run_time=0.8)
        self.play(box.animate.set_y(1.5), run_time=0.8)

        coord = Text("get_center() = [-2.5, 1.5, 0]", font=MONO, font_size=16, color=TEAL)
        coord.next_to(box, DOWN, buff=0.45)
        self.play(FadeIn(coord), run_time=0.4)

        note = VGroup(
            Text("实测：set_x / set_y 的第二个参数是 ", font=CN, font_size=14, color=GREY_B),
            Text("direction", font=MONO, font_size=14, color=RED),
            Text("，不是 aligned_edge。", font=CN, font_size=14, color=GREY_B),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.5)
