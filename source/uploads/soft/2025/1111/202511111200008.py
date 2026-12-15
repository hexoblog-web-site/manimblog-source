from manim import *

class TexTemplateAdvDemo(Scene):
    def construct(self):
        tpl = TexTemplate()
        tpl.add_to_preamble(r"\usepackage{amssymb}")
        tpl.add_to_preamble(r"\newcommand{\mat}[1]{\begin{pmatrix} #1 \end{pmatrix}}")
        eq = MathTex(r"\mat{a & b \\ c & d}", tex_template=tpl, font_size=54)
        self.play(Write(eq), run_time=1.5)
        eq2 = MathTex(r"\mat{1 & 0 \\ 0 & 1} \in \mathbb{R}^{2\times 2}",
                      tex_template=tpl, font_size=40).shift(DOWN * 1.4)
        self.play(Write(eq2), run_time=1.5)
        self.wait(0.5)
