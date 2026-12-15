from manim import *

class MarkupAdvancedDemo(Scene):
    def construct(self):
        t = MarkupText(
            '<b>粗体</b> <i>斜体</i> '
            '<span foreground="yellow">高亮</span> '
            '<span foreground="#ff6666" font_size="48">大字</span>',
            font="STLiti", font_size=32,
        )
        self.play(Write(t), run_time=2)
        sub = MarkupText(
            '嵌套：<b>外层<i>内层斜体</i>回到粗体</b>',
            font="STLiti", font_size=28,
        ).shift(DOWN * 1.2)
        self.play(FadeIn(sub), run_time=1)
        self.wait(0.5)
