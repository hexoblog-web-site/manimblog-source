from manim import *

class GraphTraversalDemo(Scene):
    def construct(self):
        vertices = [1, 2, 3, 4, 5]
        edges = [(1,2), (2,3), (3,4), (4,5), (5,1), (1,3)]
        g = Graph(vertices, edges, layout="circular", vertex_config={"radius": 0.22}).scale(1.3)
        self.play(Create(g), run_time=1.2)
        order = [1, 2, 3, 4, 5]
        for v in order:
            self.play(g.vertices[v].animate.set_fill(YELLOW, 0.9), run_time=0.3)
            for u, w in edges:
                if u == v or w == v:
                    self.play(g.edges[(u, w)].animate.set_color(YELLOW), run_time=0.2)
        self.wait(1.5)
