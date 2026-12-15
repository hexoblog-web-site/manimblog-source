from manim import *

class GraphDemo(Scene):
    def construct(self):
        vertices = [1, 2, 3, 4, 5]
        edges = [(1,2), (2,3), (3,4), (4,5), (5,1), (1,3)]
        g = Graph(vertices, edges, layout="circular", vertex_config={"radius": 0.18})
        self.play(Create(g), run_time=1.5)
        self.wait(0.5)
