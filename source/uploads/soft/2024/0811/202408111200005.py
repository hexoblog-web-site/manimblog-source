from manim import *

class MarkupDemo(Scene):
    def construct(self):
        t = MarkupText(
            '<b>Bold</b> <i>Italic</i> <span foreground="yellow">Yellow</span>',
            font="Consolas", font_size=36,
        )
        self.play(Write(t), run_time=1.5)
        self.wait(0.5)
