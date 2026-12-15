from manim import *

class Arrow3DDemo(ThreeDScene):
    def construct(self):
        ax = ThreeDAxes()
        arrow = Arrow3D(ax.c2p(0,0,0), ax.c2p(2,2,1), color=YELLOW, thickness=0.03)
        self.set_camera_orientation(phi=70*DEGREES, theta=45*DEGREES)
        self.play(Create(ax), run_time=1)
        self.play(Create(arrow), run_time=1.5)
        self.wait(0.5)
