from manim import *

CN = "STLiti"
MONO = "Consolas"


class GroupLagStart(Scene):
    """0.22.1 实跑：AnimationGroup 同时、LaggedStart 错峰，但 begin 都在一开始就调用。"""

    def construct(self):
        title = VGroup(
            Text("分组动画：同时还是错峰", font=CN, font_size=29, color=BLUE_B),
            Text("AnimationGroup / LaggedStart", font=MONO,
                 font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.22).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.5)

        for i, (lab, lr, col) in enumerate([
            ("AnimationGroup(lag_ratio=0)", 0.0, TEAL),
            ("LaggedStart(lag_ratio=0.5)", 0.5, GOLD),
        ]):
            y = 1.4 - i * 2.0
            dots = VGroup(*[
                Dot(color=col, radius=0.24).move_to([(j - 1.5) * 2.3, y, 0])
                for j in range(4)
            ])
            label = Text(lab, font=MONO, font_size=16, color=col).move_to(
                [0, y + 0.72, 0])
            self.play(FadeIn(label), run_time=0.3)
            anims = [FadeIn(d, shift=UP * 0.3) for d in dots]
            grp = (AnimationGroup(*anims) if lr == 0
                   else LaggedStart(*anims, lag_ratio=lr))
            self.play(grp, run_time=1.9)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("begin", font=MONO, font_size=14, color=YELLOW),
            Text(" 在 play 开始时一次性调用 4 次；", font=CN, font_size=14, color=YELLOW),
            Text("lag_ratio", font=MONO, font_size=14, color=YELLOW),
            Text(" 错峰发生在 ", font=CN, font_size=14, color=YELLOW),
            Text("interpolate", font=MONO, font_size=14, color=YELLOW),
            Text("。", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to([0, -2.75, 0])
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.8)
