from manim import *

CN = "STLiti"
MONO = "Consolas"


class CutoutHole(Scene):
    """0.22.1 实跑：Cutout 默认无填充，必须显式 set_fill；submobjects=0 是一整条路径。"""

    def construct(self):
        title = VGroup(
            Text("挖空图形：", font=CN, font_size=32, color=BLUE_B),
            Text("Cutout(outer, inner)", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        outer = Square(side_length=3.4, stroke_color=WHITE, stroke_width=3)
        inner = Circle(radius=0.95, stroke_color=WHITE, stroke_width=3).shift(UP * 0.25)
        cut = Cutout(outer, inner)
        cut.move_to(LEFT * 3.5 + DOWN * 0.2)
        self.play(Create(cut), run_time=1.0)
        self.wait(0.4)

        tag1 = Text("默认 fill_opacity=0 → 看不见填充", font=CN, font_size=17, color=RED)
        tag1.next_to(cut, DOWN, buff=0.35)
        self.play(FadeIn(tag1), run_time=0.4)
        self.wait(0.4)

        self.play(cut.animate.set_fill(BLUE, 0.85), run_time=0.9)
        self.play(Transform(tag1, Text("set_fill(BLUE, 0.85) 后才显色", font=CN,
                                       font_size=17, color=TEAL).move_to(tag1)), run_time=0.5)
        self.wait(0.5)

        # 右侧：挖空后底色露出
        demo = Text("挖空处露出背景色", font=CN, font_size=18, color=GOLD)
        demo.shift(RIGHT * 4.0 + UP * 2.4)
        self.play(FadeIn(demo), run_time=0.4)
        badge = VGroup(
            Text("submobjects = 0", font=MONO, font_size=16, color=GREY_B),
            Text("fill_color 需显式设", font=CN, font_size=16, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).shift(RIGHT * 4.0)
        self.play(FadeIn(badge), run_time=0.5)
        self.wait(0.5)

        note = VGroup(
            Text("Cutout 把外形减内形合成 ", font=CN, font_size=18, color=GREY_B),
            Text("一条路径", font=CN, font_size=18, color=TEAL),
            Text("，填充参数自己带。", font=CN, font_size=18, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 3.1)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.6)
