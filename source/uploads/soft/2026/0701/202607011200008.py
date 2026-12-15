from manim import *
from manim.utils.rate_functions import (
    linear, smooth, rush_into, rush_from, there_and_back,
)

CN = "STLiti"
MONO = "Consolas"


class EasingFamily(Scene):
    """0.22.1 实测：五种 rate_func 同时出发，对比中途进度与终点。"""

    def construct(self):
        header = VGroup(
            Text("缓动函数族：", font=CN, font_size=28, color=YELLOW),
            Text("rate_func", font=MONO, font_size=26, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.45)
        sub = Text("五个小球同时出发，中途位置各不相同", font=CN,
                   font_size=17, color=GREY_B).next_to(header, DOWN, buff=0.28)
        self.play(FadeIn(header), FadeIn(sub), run_time=0.6)

        funcs = [
            ("linear", linear, BLUE),
            ("smooth", smooth, TEAL),
            ("rush_into", rush_into, YELLOW),
            ("rush_from", rush_from, ORANGE),
            ("there_and_back", there_and_back, PINK),
        ]
        startx = LEFT * 4.6
        shift = RIGHT * 9.2
        rails, movers, anims, tags = VGroup(), VGroup(), [], VGroup()
        for i, (name, func, col) in enumerate(funcs):
            y = 2.1 - i * 1.0
            rails.add(Line(startx + UP * y, startx + shift + UP * y,
                           color=GREY_B, stroke_width=1.5))
            dot = Dot(startx + UP * y, color=col, radius=0.13)
            lab = Text(name, font=MONO, font_size=15, color=col)
            lab.next_to(dot, LEFT, buff=0.2)
            movers.add(VGroup(dot, lab))
            anims.append(ApplyMethod(dot.shift, shift, rate_func=func))
        self.play(FadeIn(rails), run_time=0.4)
        self.play(FadeIn(movers), run_time=0.5)

        self.play(*anims, run_time=3.5)

        foot = VGroup(
            Text("there_and_back 终点回到 0；rush_into 先慢后快，rush_from 先快后慢", font=CN,
                 font_size=14.5, color=GOLD),
        ).arrange(RIGHT).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(foot), run_time=0.5)
        self.wait(1.0)
