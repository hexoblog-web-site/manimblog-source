from manim import *

CN = "STLiti"
MONO = "Consolas"


class ClampDemo(Scene):
    """corner_radius 超过短边一半就被夹住，但属性里存的原值不会改。"""

    def construct(self):
        title = VGroup(
            Text("corner_radius", font=MONO, font_size=32, color=BLUE_B),
            Text(" 有天花板：短边的一半", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        vals = [0.5, 1.0, 1.5, 3.0]
        cols = [TEAL, TEAL, PINK, PINK]
        x = -5.2
        for v, col in zip(vals, cols):
            s = RoundedRectangle(width=2.8, height=1.5, corner_radius=v, color=col)
            s.move_to(RIGHT * x + UP * 0.95, aligned_edge=DOWN)
            lab = Text("cr=%.1f" % v, font=MONO, font_size=17, color=col)
            lab.next_to(s, DOWN, buff=0.22)
            self.play(Create(s), FadeIn(lab), run_time=0.5)
            x += 3.45

        b1 = Text("长 2.8 宽 1.5，天板 = 1.5/2 = 0.75", font=CN, font_size=18,
                  color=GREY_A, t2f={"2.8": MONO, "1.5": MONO, "0.75": MONO})
        b1.move_to(DOWN * 1.15)
        b2 = Text("后两个的 cr 都超过了 0.75，画出来跟 cr=0.75 一模一样",
                  font=CN, font_size=19, color=PINK)
        b2.move_to(DOWN * 1.8)
        self.play(FadeIn(b1), run_time=0.5)
        self.play(FadeIn(b2, shift=UP * 0.1), run_time=0.6)

        b3 = Text("但 .corner_radius 里存的还是 1.5 和 3.0 —— 属性不会告诉你被夹过",
                  font=CN, font_size=18, color=YELLOW)
        b3.move_to(DOWN * 2.45)
        self.play(FadeIn(b3), run_time=0.6)

        code = Text("cut_off = clip(r * tan(a/2), -min(e1,e2)/2, min(e1,e2)/2)",
                    font=MONO, font_size=16, color=GREY_B)
        code.move_to(DOWN * 3.15)
        self.play(FadeIn(code), run_time=0.5)
        self.wait(2.4)
