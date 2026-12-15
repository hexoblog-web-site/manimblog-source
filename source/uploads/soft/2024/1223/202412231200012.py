from manim import *

CN = "STLiti"
MONO = "Consolas"
AMBER = "#ffb02e"
BG = "#0d1018"


class LabelVariants(Scene):
    """LabeledDot 的 label 支持 str / Text / MathTex 三种写法。"""
    def construct(self):
        self.camera.background_color = BG
        title = Text("同一个 LabeledDot，三种标签写法", font=CN,
                     font_size=26).to_edge(UP)
        self.add(title)

        # 写法1：直接传字符串（最简单）
        d1 = LabeledDot("A", radius=0.45, color=BLUE)
        d1.shift(LEFT * 3)
        # 写法2：传 Text，可指定中文字体与字号
        d2 = LabeledDot(Text("点", font=CN, font_size=22), radius=0.5, color=TEAL)
        # 写法3：传 MathTex，标签用数学公式
        d3 = LabeledDot(MathTex("x^2"), radius=0.55, color=AMBER)
        d3.shift(RIGHT * 3)

        self.play(FadeIn(d1), FadeIn(d2), FadeIn(d3), run_time=1.2)
        self.wait(0.5)

        for d, txt in [(d1, "str：'A'"), (d2, "Text：中文字体"), (d3, "MathTex：公式")]:
            lab = Text(txt, font=MONO, font_size=17, color=AMBER)
            lab.next_to(d, DOWN, buff=0.25)
            self.play(FadeIn(lab), run_time=0.3)

        note = Text("radius 按标签外接尺寸给，太小会挤、太大留白多", font=CN,
                    font_size=19, color=YELLOW).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.4)
