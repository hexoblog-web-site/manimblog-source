from manim import *

CN = "STLiti"
MONO = "Consolas"


class MathTexBasics(Scene):
    """0.22.1 实跑：MathTex 把 LaTeX 公式渲染成可缩放、变色的 Mobject。"""

    def construct(self):
        title = VGroup(
            Text("MathTex 基础：公式即对象", font=CN, font_size=34, color=BLUE_B),
            Text('  MathTex(r"E = mc^2")', font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        code = Text('formula = MathTex(r"E = mc^2", font_size=96)',
                    font=MONO, font_size=21, color=GOLD)
        code.next_to(title, DOWN, buff=0.5)
        self.play(FadeIn(code), run_time=0.5)

        formula = MathTex(r"E = mc^2", font_size=96)
        self.play(Write(formula), run_time=1.2)
        self.wait(0.5)
        self.play(formula.animate.set_color(YELLOW), run_time=0.8)
        self.wait(0.4)
        self.play(formula.animate.scale(1.4), run_time=0.8)
        self.wait(0.8)

        note = VGroup(
            Text("raw 字符串 r\"...\" 保住反斜杠，", font=CN, font_size=19, color=GREY_B),
            Text("Write / set_color / scale ", font=MONO, font_size=19, color=TEAL),
            Text("都走 Mobject 那套。", font=CN, font_size=19, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 3.0)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.5)
