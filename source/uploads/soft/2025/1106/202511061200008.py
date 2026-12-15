from manim import *

CN = "STLiti"
def cn(t, s=22, c=WHITE):
    return Text(t, font=CN, font_size=s, color=c)

class AnnotateComboDemo(Scene):
    def construct(self):
        wrong = cn("错误项：直接相减", 36, RED)
        right = cn("正确项：先通分再相减", 36, GREEN).shift(DOWN * 1.1)
        self.add(wrong, right)
        self.play(Create(Cross(wrong, stroke_color=RED)), run_time=0.8)
        self.play(
            Create(Underline(right, color=YELLOW)),
            Indicate(right, color=GREEN),
            run_time=1.2,
        )
        self.wait(0.5)
