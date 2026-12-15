from manim import *
import numpy as np

def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)

class CountByTracker(Scene):
    def construct(self):
        self.add(head("计数动画：ValueTracker + always_redraw", "state driven counter"))
        tracker = ValueTracker(0)
        number = always_redraw(lambda: DecimalNumber(
            tracker.get_value(), num_decimal_places=0, color=YELLOW).scale(4))
        self.add(number)
        self.play(tracker.animate.set_value(100), run_time=4, rate_func=linear)
        self.play(FadeIn(foot("tracker 存状态，always_redraw 每帧重画数字")), run_time=0.4)
        self.wait(1.2)
