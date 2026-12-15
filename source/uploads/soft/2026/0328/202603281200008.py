from manim import *

class CameraZoomDemo(MovingCameraScene):
    def construct(self):
        grid = NumberPlane()
        self.add(grid)
        self.play(self.camera.frame.animate.scale(0.4).move_to(RIGHT*2), run_time=2)
        self.play(self.camera.frame.animate.scale(2.5).move_to(ORIGIN), run_time=2)
        self.wait(1.5)
