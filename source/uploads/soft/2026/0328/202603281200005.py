from manim import *

class CameraFollowDemo(MovingCameraScene):
    def construct(self):
        dots = VGroup(*[Dot(np.array([i-4, (i%2), 0])) for i in range(9)]).set_color(BLUE)
        self.add(dots)
        walker = Dot(color=YELLOW, radius=0.12).move_to(dots[0])
        self.add(walker)
        self.play(walker.animate.move_to(dots[-1]), run_time=3)
        self.play(self.camera.frame.animate.move_to(dots[-1]).scale(0.5), run_time=2)
        self.wait(1.5)
