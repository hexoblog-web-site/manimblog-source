from manim import *

CN = "STLiti"
MONO = "Consolas"


class Thermometer(Scene):
    """综合：温度数值 + 水银柱 + 越阈值变色 + 达标警报。"""

    def construct(self):
        t = ValueTracker(-5)
        tube = RoundedRectangle(width=1, height=5, corner_radius=0.4, color=GREY_B)
        mercury = always_redraw(lambda: Rectangle(
            width=0.7, height=max(0.1, (t.get_value() + 10) / 20 * 4.6),
            color=(BLUE if t.get_value() < 0 else
                   YELLOW if t.get_value() < 8 else RED),
            fill_opacity=0.9,
        ).align_to(tube, DOWN))
        label = always_redraw(lambda: Text(
            "%.1f" % t.get_value(), font="Consolas", font_size=28,
        ).next_to(tube, RIGHT))
        warn = always_redraw(lambda: (
            Text("高温!", font=CN, font_size=24, color=RED).next_to(tube, UP)
            if t.get_value() >= 8 else VGroup()
        ))
        self.play(Create(tube), run_time=0.5)
        self.add(mercury, label, warn)
        self.play(t.animate.set_value(15), run_time=4, rate_func=linear)
        self.wait(1.0)
