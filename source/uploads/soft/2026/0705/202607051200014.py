from manim import *

CN = "STLiti"
MONO = "Consolas"


class GroupBatchAnimate(Scene):
    """批量 animate：AnimationGroup 同时、LaggedStart 错峰、group.animate 一行。"""

    def construct(self):
        header = VGroup(
            Text("批量 animate：", font=CN, font_size=27, color=BLUE_B),
            Text("AnimationGroup / LaggedStart", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.4)
        self.play(FadeIn(header), run_time=0.5)

        cols = [BLUE, YELLOW, RED, TEAL, PURPLE]
        dots = VGroup(*[
            Dot(LEFT * 4.0 + RIGHT * (i * 2.0), color=cols[i], radius=0.18)
            for i in range(5)
        ])
        self.play(FadeIn(dots), run_time=0.6)

        anims = [d.animate.shift(UP * 1.3) for d in dots]
        self.play(AnimationGroup(*anims, lag_ratio=0), run_time=0.8)
        t1 = VGroup(
            Text("① ", font=CN, font_size=16, color=GOLD),
            Text("AnimationGroup", font=MONO, font_size=16, color=GOLD),
            Text("：同时移动", font=CN, font_size=16, color=GOLD),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.2)
        self.play(FadeIn(t1), run_time=0.3)

        anims2 = [d.animate.shift(DOWN * 1.3) for d in dots]
        self.play(LaggedStart(*anims2, lag_ratio=0.15), run_time=1.6)
        t2 = VGroup(
            Text("② ", font=CN, font_size=16, color=GOLD),
            Text("LaggedStart", font=MONO, font_size=16, color=GOLD),
            Text("：错峰移动", font=CN, font_size=16, color=GOLD),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.8)
        self.play(FadeIn(t2), run_time=0.3)

        self.play(dots.animate.shift(UP * 1.3), run_time=0.8)
        t3 = VGroup(
            Text("③ ", font=CN, font_size=16, color=GOLD),
            Text("dots.animate.shift", font=MONO, font_size=16, color=GOLD),
            Text("：一行搞定", font=CN, font_size=16, color=GOLD),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.4)
        self.play(FadeIn(t3), run_time=0.3)
        self.wait(1.0)
