from manim import *
import numpy as np

def field(p):
    x, y, _ = p
    return np.array([-y, x, 0])

class StreamLinesDemo(Scene):
    def construct(self):
        sl = StreamLines(field, x_range=[-3,3], y_range=[-2,2], color=YELLOW)
        self.play(Create(sl), run_time=2)
        self.wait(0.5)
