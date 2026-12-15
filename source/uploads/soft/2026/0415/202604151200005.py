from manim import *

class ZoomedSceneDemo(ZoomedScene):
    def __init__(self, **kwargs):
        ZoomedScene.__init__(self,
            zoom_factor=0.25, zoomed_display_height=2,
            zoomed_display_width=3, **kwargs)
    def construct(self):
        dots = VGroup(*[Dot(np.array([i*0.5-2, 0, 0]), radius=0.05) for i in range(9)])
        self.add(dots)
        self.activate_zooming(animate=False)
        self.play(dots.animate.set_color(YELLOW), run_time=2)
        self.wait(1.5)
