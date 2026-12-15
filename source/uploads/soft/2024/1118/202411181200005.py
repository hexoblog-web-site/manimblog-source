from manim import *
import numpy as np

class CycloidDemo(Scene):
    def construct(self):
        def cycloid(t):
            return np.array([(t - np.sin(t)) * 0.7, (1 - np.cos(t)) * 0.7 - 1.5, 0])
        curve = ParametricFunction(cycloid, t_range=[0, 2*PI], color=BLUE)
        axes = Axes(x_range=[0, 5], y_range=[-2, 2]).fade(0.8)
        self.add(axes)
        self.play(Create(curve), run_time=3)
        self.wait(0.5)
