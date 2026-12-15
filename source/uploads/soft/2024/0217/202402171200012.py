from manim import *

CN = "STLiti"
MONO = "Consolas"


class SetFillDynamic(Scene):
    """0.22.1 实跑：set_fill(color, opacity) 可动画；None 保留原值；family=True 递归。"""

    def construct(self):
        title = VGroup(
            Text("动态改填充：", font=CN, font_size=32, color=BLUE_B),
            Text("set_fill(color, opacity)", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        hexa = RegularPolygon(n=6, fill_color=BLUE, fill_opacity=0.15,
                              stroke_color=WHITE, stroke_width=3).scale(1.25).shift(LEFT * 3.7)
        self.play(FadeIn(hexa), run_time=0.5)
        self.play(hexa.animate.set_fill(GOLD, 0.9), run_time=0.8)
        self.play(hexa.animate.set_fill(color=None, opacity=0.3), run_time=0.8)
        self.play(hexa.animate.set_fill(PURPLE, opacity=None), run_time=0.8)
        self.wait(0.4)

        labels = VGroup(
            Text("set_fill(GOLD, 0.9)", font=MONO, font_size=15, color=GOLD),
            Text("color=None → 保留原色", font=CN, font_size=15, color=GREY_B),
            Text("opacity=None → 保留透明度", font=CN, font_size=15, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        labels.next_to(hexa, DOWN, buff=0.4)
        self.play(FadeIn(labels), run_time=0.5)

        # 右侧：VGroup.set_fill 递归到每个子对象
        box_t = Text("VGroup.set_fill 递归：", font=CN, font_size=17, color=TEAL)
        box_t.shift(RIGHT * 3.9 + UP * 2.2)
        self.play(FadeIn(box_t), run_time=0.4)
        pair = VGroup(
            Square(side_length=1.4, fill_color=RED, fill_opacity=0.3, stroke_width=2),
            Square(side_length=1.4, fill_color=GREEN, fill_opacity=0.3, stroke_width=2),
        ).arrange(RIGHT, buff=0.4).shift(RIGHT * 3.6 + UP * 0.4)
        self.play(FadeIn(pair), run_time=0.6)
        self.play(pair.animate.set_fill(TEAL, 0.8), run_time=0.9)
        self.wait(0.5)

        note = VGroup(
            Text("实测：set_fill 默认 ", font=CN, font_size=18, color=GREY_B),
            Text("family=True", font=MONO, font_size=18, color=TEAL),
            Text("，改整组会连带所有子对象。", font=CN, font_size=18, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 3.1)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.6)
