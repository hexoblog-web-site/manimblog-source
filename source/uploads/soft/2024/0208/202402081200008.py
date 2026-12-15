from manim import *

CN = "STLiti"
MONO = "Consolas"


class MoveToAbsolute(Scene):
    """0.22.1 实跑：move_to 绝对定位，支持 aligned_edge 边缘对齐与 coor_mask 分轴控制。"""

    def construct(self):
        title = VGroup(
            Text("绝对定位：", font=CN, font_size=31, color=BLUE_B),
            Text("move_to(point / mobject)", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.18).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        target = Square(side_length=2, color=BLUE_B, stroke_width=3).shift(LEFT * 3.6)
        target2 = Square(side_length=2, color=PURPLE, stroke_width=3).shift(RIGHT * 3.6)
        tlab = Text("中心对齐", font=CN, font_size=15, color=BLUE_B).next_to(target, UP, buff=0.3)
        tlab2 = Text("顶边对齐", font=CN, font_size=15, color=PURPLE).next_to(target2, UP, buff=0.3)
        self.play(FadeIn(target, target2, tlab, tlab2), run_time=0.5)

        mover = Circle(radius=0.55, fill_color=GOLD, fill_opacity=0.7, stroke_width=2)
        second = Square(side_length=1, fill_color=TEAL, fill_opacity=0.65, stroke_width=2)
        self.play(FadeIn(mover, second), run_time=0.4)
        self.play(mover.animate.move_to(target.get_center()), run_time=0.9)
        self.play(second.animate.move_to(target2, aligned_edge=UP), run_time=0.9)

        cap1 = Text("move_to(target)", font=MONO, font_size=15, color=GOLD)
        cap1.next_to(target, DOWN, buff=0.35)
        cap2 = Text("aligned_edge=UP", font=MONO, font_size=15, color=TEAL)
        cap2.next_to(target2, DOWN, buff=0.35)
        self.play(FadeIn(cap1, cap2), run_time=0.35)
        self.wait(0.5)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=GREY_B),
            Text("coor_mask=[1,0,1]", font=MONO, font_size=14, color=TEAL),
            Text(" 表示只改 x/z，y 保持不动。", font=CN, font_size=14, color=GREY_B),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.05)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.4)
