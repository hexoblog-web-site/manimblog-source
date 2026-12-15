from manim import *

CN = "STLiti"
MONO = "Consolas"


class ArbitraryPolygons(Scene):
    """任意多边形：Polygon(*vertices) 按传入顺序连线；Triangle 继承 RegularPolygon 而非 Polygon。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("任意多边形", font=CN, font_size=30, color=BLUE_B),
            Text("  Triangle / Polygon", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        # ① 等边三角形：顶点实测值
        tri = Triangle(color=BLUE, stroke_width=5).shift(LEFT * 3.6 + DOWN * 0.15)
        verts = tri.get_vertices()
        vdots = VGroup(*[Dot(v, radius=0.08, color=YELLOW) for v in verts])
        coords = VGroup(*[
            VGroup(
                Text("v%d" % i, font=MONO, font_size=12, color=YELLOW),
                Text("(%0.2f, %0.2f)" % (v[0], v[1]), font=MONO, font_size=11, color=GRAY_B),
            ).arrange(RIGHT, buff=0.03).next_to(v, v - tri.get_center(), buff=0.18)
            for i, v in enumerate(verts)
        ])
        cap1 = VGroup(
            Text("等边三角形：", font=CN, font_size=17, color=BLUE),
            Text("Triangle()", font=MONO, font_size=15, color=GRAY_B),
        ).next_to(tri, DOWN, buff=0.55)
        self.play(Create(tri), run_time=0.8)
        self.play(FadeIn(vdots), FadeIn(coords), FadeIn(cap1), run_time=0.5)
        self.wait(0.6)

        # ② 任意五边形：顺序由传入点列决定
        pts = [np.array(p) for p in ([-2.6, 1.1, 0], [2.6, 1.1, 0], [3.4, -0.8, 0],
                                     [0, -1.7, 0], [-3.4, -0.8, 0])]
        poly = Polygon(*pts, color=TEAL, stroke_width=5, fill_opacity=0.18).shift(RIGHT * 3.3)
        pdots = VGroup(*[Dot(p + RIGHT * 3.3, radius=0.09, color=ORANGE) for p in pts])
        pnums = VGroup(*[
            Text("v%d" % i, font=MONO, font_size=12, color=ORANGE).move_to(
                p + RIGHT * 3.3 + np.array([0.0, 0.28, 0.0]))
            for i, p in enumerate(pts)
        ])
        cap2 = VGroup(
            Text("任意多边形：", font=CN, font_size=17, color=TEAL),
            Text("Polygon(v0, v1, v2, …)", font=MONO, font_size=14, color=GRAY_B),
        ).next_to(poly, DOWN, buff=0.45)
        self.play(FadeOut(tri, vdots, coords, cap1), run_time=0.4)
        self.play(Create(poly), run_time=0.9)
        self.play(FadeIn(pdots), FadeIn(pnums), FadeIn(cap2), run_time=0.5)
        self.wait(0.6)

        # ③ 凹多边形：同一批点、不同顺序 → 不同形状
        cpts = [np.array(p) for p in ([-2.6, 1.0, 0], [2.6, 1.0, 0], [0, 0.1, 0],
                                      [2.6, -1.0, 0], [-2.6, -1.0, 0])]
        concave = Polygon(*cpts, color=MAROON, stroke_width=5, fill_opacity=0.2)
        cnums = VGroup(*[
            Text("v%d" % i, font=MONO, font_size=12, color=YELLOW).move_to(p + np.array([0.0, 0.26, 0.0]))
            for i, p in enumerate(cpts)
        ])
        cap3 = VGroup(
            Text("同一批点换个顺序：", font=CN, font_size=16, color=MAROON),
            Text("凹多边形", font=CN, font_size=16, color=MAROON),
        ).arrange(RIGHT, buff=0.05).next_to(concave, DOWN, buff=0.42)
        self.play(FadeOut(poly, pdots, pnums, cap2), run_time=0.4)
        self.play(Create(concave), FadeIn(cnums), FadeIn(cap3), run_time=0.9)
        self.wait(0.6)

        # ④ 小结
        note = VGroup(
            Text("Polygon(*vertices) 严格按传入顺序连线；", font=CN, font_size=15, color=GRAY_B),
            Text("get_vertices()", font=MONO, font_size=14, color=YELLOW),
            Text(" 原样返回；", font=CN, font_size=15, color=GRAY_B),
            Text("Triangle", font=MONO, font_size=14, color=BLUE),
            Text(" 实为 ", font=CN, font_size=15, color=GRAY_B),
            Text("RegularPolygon", font=MONO, font_size=14, color=BLUE),
            Text(" 子类。", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.02).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.5)
