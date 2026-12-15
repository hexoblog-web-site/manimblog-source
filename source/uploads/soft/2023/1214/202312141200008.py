from manim import *

CN = "STLiti"
MONO = "Consolas"


class GradientWays(Scene):
    """0.22.1 实跑：gradient= 构造参数、set_color_by_gradient 解包 vs 元组陷阱。"""

    def construct(self):
        title = VGroup(
            Text("渐变色的三种写法", font=CN, font_size=32, color=BLUE_B),
            Text("gradient=(...) / set_color_by_gradient(...)", font=MONO,
                 font_size=15, color=BLUE_B),
        ).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.5)

        rows = VGroup(
            VGroup(
                Text("① 构造参数 gradient= ", font=CN, font_size=15, color=GREY_B),
                Text("(RED, GREEN, BLUE)", font=MONO, font_size=14, color=GREY_B),
                Text("ABCDEFG", font=MONO, font_size=34,
                     gradient=(RED, GREEN, BLUE)),
            ).arrange(RIGHT, buff=0.2),
            VGroup(
                Text("② 解包 *colors ", font=CN, font_size=15, color=GREY_B),
                Text("set_color_by_gradient(RED, GREEN, BLUE)", font=MONO,
                     font_size=13, color=GREY_B),
                Text("ABCDEFG", font=MONO, font_size=34).set_color_by_gradient(
                    RED, GREEN, BLUE),
            ).arrange(RIGHT, buff=0.2),
            VGroup(
                Text("③ 传元组（坑）", font=CN, font_size=15, color=GOLD_B),
                Text("set_color_by_gradient((RED, GREEN, BLUE))", font=MONO,
                     font_size=13, color=GOLD_B),
                Text("ABCDEFG", font=MONO, font_size=34).set_color_by_gradient(
                    (RED, GREEN, BLUE)),
            ).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, buff=0.85).shift(UP * 0.2)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows],
                              lag_ratio=0.2), run_time=1.6)

        note = VGroup(
            Text("实测：③ 只传一个元组参数，color_gradient 拿到 1 个颜色，", font=CN,
                 font_size=14, color=YELLOW),
            Text("整段全红；①② 才会逐字平滑过渡。", font=CN, font_size=14, color=YELLOW),
        ).arrange(DOWN, buff=0.12).move_to([0, -3.05, 0])
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
