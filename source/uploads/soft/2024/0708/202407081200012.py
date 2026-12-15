from manim import *

CN = "STLiti"
MONO = "Consolas"
AMBER = "#ffb02e"
MINT = "#5ee0b0"
BLUE2 = "#4aa8ff"
CORAL = "#ff7a5c"
GREY = "#6f7896"
BG = "#0d1018"


def head(cn, en):
    t = Text(cn, font=CN, font_size=27).to_edge(UP)
    s = Text(en, font=MONO, font_size=19, color=AMBER)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=20, color=AMBER).to_edge(DOWN)


class DirectedGraphDemo(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("无向图 vs 有向图", "Graph 与 DiGraph：边的顺序决定方向"))

        vertices = [0, 1, 2, 3]
        edges = [(0, 1), (1, 2), (2, 3), (3, 0)]

        # 无向图：同样的顶点和边，Graph 不画箭头
        g = Graph(vertices, edges, layout="circular",
                  vertex_config={"radius": 0.20, "fill_color": BLUE2},
                  edge_config={"stroke_color": GREY}).scale(1.25)
        g.shift(UP * 0.2)
        labels = VGroup(*[
            Text(str(v), font=MONO, font_size=22).move_to(g.vertices[v].get_center())
            for v in vertices])
        self.play(Create(g), FadeIn(labels), run_time=1.4)
        caption = Text("Graph：边 (0,1) 与 (1,0) 等价，没有箭头", font=CN,
                       font_size=20, color=GREY).to_edge(DOWN)
        self.play(FadeIn(caption), run_time=0.4)
        self.wait(1.2)

        # DiGraph：同一组边，箭头立刻显现（顺序决定方向）
        dg = DiGraph(vertices, edges, layout="circular",
                     vertex_config={"radius": 0.20, "fill_color": MINT},
                     edge_config={"stroke_color": AMBER}).scale(1.25)
        dg.shift(UP * 0.2)
        self.play(Transform(g, dg), run_time=1.4)
        cap2 = Text("DiGraph：同一组边，(u,v) 的顺序 = 箭头方向", font=CN,
                    font_size=20, color=AMBER).to_edge(DOWN)
        self.play(Transform(caption, cap2), run_time=0.5)
        self.wait(1.5)

        # 逐条高亮有向边，强调方向
        for edge in edges:
            self.play(Indicate(dg.edges[edge], color=CORAL, scale_factor=1.05),
                      run_time=0.5)
        self.play(FadeIn(foot("顶点和边一样，差别只在边的顺序有没有意义")),
                  run_time=0.4)
        self.wait(1.4)
