from manim import *
import numpy as np

class SurfaceResolutionDemo(ThreeDScene):
    def construct(self):
        def func(u, v):
            return np.array([u, v, np.sin(u) * np.cos(v) * 0.5])
        coarse = Surface(func, u_range=[-2,2], v_range=[-2,2],
                         resolution=8, color=BLUE, fill_opacity=0.7).shift(LEFT * 2.2)
        fine = Surface(func, u_range=[-2,2], v_range=[-2,2],
                       resolution=48, color=YELLOW, fill_opacity=0.7).shift(RIGHT * 2.2)
        self.set_camera_orientation(phi=65 * DEGREES, theta=45 * DEGREES)
        self.play(Create(coarse), Create(fine), run_time=2)
        self.wait(0.5)
