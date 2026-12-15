from manim import *

CN = "STLiti"
MONO = "Consolas"


class MultiCondition(Scene):
    """多条件分支：三段区间显示三种颜色。"""

    def construct(self):
        t = ValueTracker(0)
        box = always_redraw(lambda: Square(
            side_length=1.5,
            color=(RED if t.get_value() < 3 else
                   YELLOW if t.get_value() < 7 else GREEN),
            fill_opacity=0.5,
        ))
        self.add(box)
        self.play(t.animate.set_value(10), run_time=3, rate_func=linear)
        self.wait(0.8)
