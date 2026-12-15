from manim import *

class Arrow3DCompareDemo(ThreeDScene):
    def construct(self):
        ax = ThreeDAxes()
        self.set_camera_orientation(phi=70 * DEGREES, theta=45 * DEGREES)
        self.add(ax)
        thin = Arrow3D(ax.c2p(0,0,0), ax.c2p(2,0,0), color=RED, thickness=0.01)
        thick = Arrow3D(ax.c2p(0,0,0), ax.c2p(0,2,0), color=YELLOW, thickness=0.06)
        normal = Arrow3D(ax.c2p(0,0,0), ax.c2p(0,0,2), color=GREEN, thickness=0.03)
        self.play(Create(thin), Create(thick), Create(normal), run_time=1.8)
        self.wait(0.5)
