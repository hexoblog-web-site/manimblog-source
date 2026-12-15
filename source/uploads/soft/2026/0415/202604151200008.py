from manim import *

class ZoomFactorDemo(ZoomedScene):
    def __init__(self, **kwargs):
        ZoomedScene.__init__(self,
            zoom_factor=0.15, zoomed_display_height=2.5,
            zoomed_display_width=2.5, **kwargs)
    def construct(self):
        grid = NumberPlane(x_range=[-2,2], y_range=[-2,2])
        self.add(grid)
        self.activate_zooming()
        self.wait(1)
