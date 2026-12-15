from manim import *
import numpy as np

class SurfaceDemo(ThreeDScene):
    def construct(self):
        def func(u, v):
            return np.array([u, v, np.sin(u)*np.cos(v)*0.5])
        surf = Surface(func, u_range=[-2,2], v_range=[-2,2], color=BLUE, fill_opacity=0.7)
        self.set_camera_orientation(phi=65*DEGREES, theta=45*DEGREES)
        self.play(Create(surf), run_time=2)
        self.wait(0.5)
