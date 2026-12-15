from manim import *

CN = "STLiti"
MONO = "Consolas"


class RedrawDemo(Scene):
    """always_redraw：每帧重建对象，适合形状随数值变化的场景。"""

    def construct(self):
        t = ValueTracker(1)
        rect = always_redraw(lambda: Rectangle(
            width=t.get_value() * 2, height=1.5,
            color=TEAL, fill_opacity=0.4,
        ))
        self.add(rect)
        self.play(t.animate.set_value(3), run_time=2, rate_func=linear)
        self.wait(0.8)
