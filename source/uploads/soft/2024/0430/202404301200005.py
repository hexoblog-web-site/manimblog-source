from manim import *

CN = "STLiti"
MONO = "Consolas"


class RadiusScale(Scene):
    """corner_radius 从 0 涨到边长一半，方角慢慢变成圆。"""

    def construct(self):
        title = VGroup(
            Text("corner_radius", font=MONO, font_size=32, color=BLUE_B),
            Text(" 一路加到边长一半", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        vals = [0, 0.2, 0.5, 0.8, 1.0]
        cols = [GREY_B, TEAL, TEAL, TEAL, ORANGE]
        x = -5.4
        base_y = 0.45
        group = VGroup()

        for v, col in zip(vals, cols):
            s = RoundedRectangle(width=2, height=2, corner_radius=v, color=col)
            s.move_to(RIGHT * x + UP * base_y, aligned_edge=DOWN)
            lab = Text("cr=%.1f" % v, font=MONO, font_size=17, color=col)
            lab.next_to(s, DOWN, buff=0.24)
            g = VGroup(s, lab)
            group.add(g)
            self.play(Create(s), FadeIn(lab), run_time=0.6)
            x += 2.35

        tip = Text("2x2 的方形，cr=1.0 正好是个圆 —— 因为天板就是短边的一半",
                   font=CN, font_size=19, color=YELLOW)
        tip.move_to(DOWN * 1.35)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.7)

        extra = Text("cr 再往上加，形状不会变了（第 4 支演示）",
                     font=CN, font_size=18, color=GREY_A)
        extra.move_to(DOWN * 2.05)
        self.play(FadeIn(extra), run_time=0.6)
        self.wait(2.2)
