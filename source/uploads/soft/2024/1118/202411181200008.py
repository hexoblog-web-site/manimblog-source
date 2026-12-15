from manim import *
import numpy as np

class RollingDot(Scene):
    def construct(self):
        def cycloid(t):
            return np.array([(t - np.sin(t)) * 0.7, (1 - np.cos(t)) * 0.7 - 1.5, 0])
        curve = ParametricFunction(cycloid, t_range=[0, 2*PI], color=BLUE)
        t = ValueTracker(0)
        dot = always_redraw(lambda: Dot(cycloid(t.get_value()), color=YELLOW, radius=0.08))
        self.add(curve, dot)
        self.play(t.animate.set_value(2*PI), run_time=4, rate_func=linear)
        self.wait(1.5)
