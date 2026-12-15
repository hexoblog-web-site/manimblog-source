from manim import *

CN = "STLiti"
MONO = "Consolas"


class ConditionalMark(Scene):
    """条件成立才显示对象：返回空 VGroup 实现隐藏。"""

    def construct(self):
        t = ValueTracker(0)
        line = Line(LEFT * 4, RIGHT * 4, color=GREY_B)
        mark = always_redraw(lambda: (
            Triangle(color=GOLD, fill_opacity=0.8).scale(0.4).move_to(UP)
            if t.get_value() >= 5
            else VGroup()
        ))
        self.play(Create(line), run_time=0.5)
        self.add(mark)
        self.play(t.animate.set_value(10), run_time=2.5, rate_func=linear)
        self.wait(0.8)
