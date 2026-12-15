from manim import *

CN = "STLiti"
MONO = "Consolas"


class T2CAndT2G(Scene):
    """0.22.1 实跑：t2c 按词着色、t2g 按词渐变，未匹配的字符保持默认白。"""

    def construct(self):
        title = VGroup(
            Text("按字符设置：t2c 与 t2g", font=CN, font_size=32, color=BLUE_B),
            Text("t2c={'data':BLUE,...}  t2g={'ABC':(...)}", font=MONO,
                 font_size=14, color=BLUE_B),
        ).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.5)

        head1 = Text("t2c：databook.top → data / book / top 上色，点号保持白", font=CN,
                     font_size=16, color=GREY_B).shift(UP * 1.85)
        t2c = Text("databook.top", font=MONO, font_size=46,
                   t2c={"data": BLUE, "book": RED, "top": GREEN}).shift(UP * 1.05)
        self.play(FadeIn(head1), FadeIn(t2c), run_time=0.8)

        head2 = Text("t2g：只给匹配的词上渐变，其余字符保持白", font=CN,
                     font_size=16, color=GREY_B).shift(UP * 0.1)
        t2g = Text("ABCDEF", font=MONO, font_size=46,
                   t2g={"ABC": (RED, GREEN, BLUE)}).shift(DOWN * 0.7)
        self.play(FadeIn(head2), FadeIn(t2g), run_time=0.8)

        note = VGroup(
            Text("实测：t2g 必须是 ", font=CN, font_size=14, color=YELLOW),
            Text("dict", font=MONO, font_size=14, color=YELLOW),
            Text("（词 → 颜色序列），传元组会报 ", font=CN, font_size=14, color=YELLOW),
            Text("AttributeError", font=MONO, font_size=14, color=YELLOW), Text("。", font=CN,
                 font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to([0, -2.3, 0])
        self.play(FadeIn(note), run_time=0.5)

        note2 = Text("实测：未被任何键匹配的字符保持默认白色（#FFFFFF）。", font=CN,
                     font_size=14, color=GOLD_B).move_to([0, -2.85, 0])
        self.play(FadeIn(note2), run_time=0.5)
        self.wait(1.0)
