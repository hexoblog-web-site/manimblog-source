from manim import *

class TexTemplateDemo(Scene):
    def construct(self):
        tpl = TexTemplate()
        tpl.add_to_preamble(r"\newcommand{\myeq}{E = mc^2}")
        eq = MathTex(r"\myeq", tex_template=tpl, font_size=56)
        self.play(Write(eq), run_time=1.5)
        self.wait(0.5)
