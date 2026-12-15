from manim import *

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class CountByChange(Scene):
    def construct(self):
        self.add(head("计数动画：ChangeDecimalToValue", "built-in counter"))
        num = DecimalNumber(0, num_decimal_places=0, color=TEAL).scale(4)
        self.add(num)
        self.play(ChangeDecimalToValue(num, 50), run_time=2.5, rate_func=linear)
        self.play(ChangeDecimalToValue(num, 100), run_time=2.5, rate_func=smooth)
        self.play(FadeIn(foot("内置动画：直接把数字从 0 变到 100")), run_time=0.4)
        self.wait(1.2)
