from manim import *

CN = "STLiti"
MONO = "Consolas"


class SquareToCircleFull(Scene):
    """原稿第三个示例的重做版：Create -> Transform -> Write。"""

    def construct(self):
        sq = Square(side_length=2.0, color=RED, fill_opacity=0.45)
        ci = Circle(radius=1.0, color=GREEN, fill_opacity=0.45)
        ci.move_to(sq.get_center())

        cap1 = Text("1. Create：把对象放上舞台", font=CN, font_size=22, color=RED)
        cap1.to_edge(UP, buff=0.5)
        self.play(Write(cap1), run_time=0.8)
        self.play(Create(sq), run_time=1.2)
        self.wait(0.6)

        cap2 = Text("2. Transform：形状与颜色一起过渡", font=CN, font_size=22, color=GREEN)
        cap2.move_to(cap1)
        self.play(Transform(cap1, cap2), run_time=0.6)
        self.play(Transform(sq, ci), run_time=1.8)
        self.wait(0.7)

        # 尺寸没变的证据
        note = VGroup(
            Text("Square 2.0 x 2.0", font=MONO, font_size=19, color=GREY_B),
            Text("Circle 2.0 x 2.0", font=MONO, font_size=19, color=GREY_B),
        ).arrange(RIGHT, buff=0.6)
        note.next_to(sq, DOWN, buff=0.5)
        self.play(FadeIn(note, shift=UP * 0.15), run_time=0.7)

        eq = Text("默认尺寸本来就一样，挪过去只改位置", font=CN, font_size=20, color=ORANGE)
        eq.next_to(note, DOWN, buff=0.34)
        self.play(FadeIn(eq), run_time=0.6)
        self.wait(1.0)

        cap3 = Text("3. Write：文字也能用动画进入", font=CN, font_size=22, color=BLUE)
        cap3.move_to(cap1)
        self.play(Transform(cap1, cap3), run_time=0.6)

        text = Text("SquareToCircle", font=MONO, font_size=44)
        text.set_color_by_gradient(RED, GREEN, BLUE)
        text.next_to(cap1, DOWN, buff=0.35)
        self.play(Write(text), run_time=1.8)
        self.wait(1.2)

        # 收尾：三者同时在场
        tail = Text("Scene 播放 · Mobject 被改 · Animation 执行", font=CN, font_size=20, color=TEAL)
        tail.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(tail, shift=UP * 0.15), run_time=0.7)
        self.wait(2.4)
