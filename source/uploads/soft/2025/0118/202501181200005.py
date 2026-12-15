from manim import *

class CubeBuildDemo(ThreeDScene):
    def construct(self):
        cube = Cube(side_length=2, fill_color=BLUE, fill_opacity=0.6)
        self.set_camera_orientation(phi=65 * DEGREES, theta=45 * DEGREES)
        self.play(Create(cube), run_time=1.5)
        self.play(cube.animate.rotate(4 * PI, axis=Y_AXIS), run_time=6)
        self.wait(1.5)
