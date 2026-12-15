from manim import *

CN = "STLiti"
MONO = "Consolas"


class InterpolateDemo(Scene):
    """interpolate 归属：Mobject/Animation 上有，Scene 上没有。"""

    def construct(self):
        title = VGroup(
            Text("插值 interpolate", font=CN, font_size=32, color=BLUE_B),
            VGroup(Text("  Mobject / Animation ", font=MONO, font_size=17, color=BLUE_B),
                   Text("有", font=CN, font_size=17, color=BLUE_B),
                   Text(", Scene ", font=MONO, font_size=17, color=BLUE_B),
                   Text("没有", font=CN, font_size=17, color=BLUE_B)).arrange(RIGHT, buff=0.05),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        sig = VGroup(
            Text("Mobject.interpolate(m1, m2, alpha, ...)", font=MONO, font_size=18, color=TEAL),
            Text("Animation.interpolate(alpha)", font=MONO, font_size=18, color=BLUE),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).to_edge(LEFT, buff=0.6).shift(UP * 2.2)
        self.play(FadeIn(sig), run_time=0.5)

        # 实测：点数不同的两个图形直接 interpolate 会广播报错；相同点数则可直接插值
        left = Square(side_length=1.2, color=BLUE_B).set_fill(BLUE_B, opacity=0.3)
        right = Square(side_length=1.0, color=MAROON).set_fill(MAROON, opacity=0.3).rotate(PI / 4)
        mid = VMobject().interpolate(left.copy(), right.copy(), 0.5)
        mid.set_fill(TEAL, opacity=0.3)
        show = VGroup(left, mid, right).arrange(RIGHT, buff=1.2).shift(DOWN * 0.35)
        labs = VGroup(
            Text("alpha=0", font=MONO, font_size=16, color=BLUE),
            Text("alpha=0.5", font=MONO, font_size=16, color=TEAL),
            Text("alpha=1", font=MONO, font_size=16, color=MAROON),
        ).arrange(RIGHT, buff=1.5).next_to(show, DOWN, buff=0.35)
        self.play(LaggedStart(*[FadeIn(x, shift=DOWN * 0.2) for x in show], lag_ratio=0.25), run_time=1.2)
        self.play(FadeIn(labs), run_time=0.4)

        self.play(Transform(left, right), run_time=1.2)
        self.wait(1.0)

        tip = Text("Scene.interpolate 不存在 —— 插值在 Mobject / Animation 上",
                   font=CN, font_size=17, color=MAROON).move_to(DOWN * 3.15)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(1.5)
