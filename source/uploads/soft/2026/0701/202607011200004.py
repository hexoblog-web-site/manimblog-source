from manim import *
from manim.utils.rate_functions import linear, smooth, rush_into

CN = "STLiti"
MONO = "Consolas"


class LinearVsSmooth(Scene):
    """0.22.1 实测：同一段位移，rate_func 不同，中间节奏完全不同。"""

    def construct(self):
        header = VGroup(
            Text("同一段位移，节奏却不同：", font=CN, font_size=27, color=YELLOW),
            Text("linear / smooth", font=MONO, font_size=24, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.45)
        sub = Text("上：linear 匀速直冲；下：smooth 两端慢中间快", font=CN,
                   font_size=17, color=GREY_B).next_to(header, DOWN, buff=0.28)
        self.play(FadeIn(header), FadeIn(sub), run_time=0.6)

        def rail(y):
            line = Line(LEFT * 4.2 + UP * y, RIGHT * 4.2 + UP * y,
                        color=GREY_B, stroke_width=2)
            start = Dot(LEFT * 4.2 + UP * y, color=BLUE, radius=0.11)
            end = Dot(RIGHT * 4.2 + UP * y, color=YELLOW, radius=0.11)
            return VGroup(line, start, end)

        self.play(FadeIn(rail(1.3)), FadeIn(rail(-0.5)), run_time=0.5)

        d1 = Dot(LEFT * 4.2 + UP * 1.3, color=BLUE, radius=0.15)
        tag1 = Text("linear", font=MONO, font_size=18, color=BLUE).next_to(d1, UP, buff=0.22)
        d2 = Dot(LEFT * 4.2 + DOWN * 0.5, color=TEAL, radius=0.15)
        tag2 = Text("smooth", font=MONO, font_size=18, color=TEAL).next_to(d2, DOWN, buff=0.22)
        g1 = VGroup(d1, tag1)
        g2 = VGroup(d2, tag2)
        self.play(FadeIn(g1), FadeIn(g2), run_time=0.5)

        self.play(
            ApplyMethod(g1.shift, RIGHT * 8.4, rate_func=linear),
            ApplyMethod(g2.shift, RIGHT * 8.4, rate_func=smooth),
            run_time=3,
        )

        foot = VGroup(
            Text("实测 ", font=CN, font_size=15, color=GOLD),
            Text("smooth(0.25)=0.07", font=MONO, font_size=15, color=GOLD),
            Text("，", font=CN, font_size=15, color=GOLD),
            Text("smooth(0.75)=0.93", font=MONO, font_size=15, color=GOLD),
            Text(" —— 中间快、两端慢", font=CN, font_size=15, color=GOLD),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(foot), run_time=0.5)
        self.wait(1.2)
