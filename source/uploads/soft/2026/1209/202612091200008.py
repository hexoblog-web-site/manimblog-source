from manim import *
import numpy as np

FONT = "Microsoft YaHei"
V_COLOR, E_COLOR, F_COLOR = YELLOW, RED, TEAL
NAMES = {3: "三棱柱", 4: "四棱柱", 5: "五棱柱", 6: "六棱柱"}

BASES = {
    3: [(-0.02, -0.80), (0.66, 0.62), (-0.72, 0.45)],
    4: [(-0.78, 0.00), (-0.10, -0.85), (0.75, -0.05), (0.18, 0.70)],
    5: [(-0.80, 0.00), (-0.10, -0.82), (0.78, -0.02), (0.50, 0.55), (-0.45, 0.62)],
    6: [(-0.80, 0.00), (-0.45, -0.60), (0.25, -0.78), (0.78, -0.08),
        (0.42, 0.55), (-0.30, 0.68)],
}


def prism_parts(n, center, half_height=0.62, depth=0.30):
    """Upright prism with an irregular convex base; visibility by projected hull."""
    cx, cy = center[0], center[1]
    base = [np.array([cx + u, cy + depth * v, 0.0]) for u, v in BASES[n]]
    bottom = [p + np.array([0.0, -half_height, 0.0]) for p in base]
    top = [p + np.array([0.0, half_height, 0.0]) for p in base]

    centroid = sum(base) / n
    upper_edge = []
    for k in range(n):
        p, q = base[k], base[(k + 1) % n]
        x = centroid[0]
        if abs(q[0] - p[0]) < 1e-9:
            y_line = (p[1] + q[1]) / 2
        else:
            t = (x - p[0]) / (q[0] - p[0])
            y_line = p[1] + t * (q[1] - p[1])
        upper_edge.append(centroid[1] < y_line - 1e-6)
    far_vertex = [upper_edge[k - 1] and upper_edge[k] for k in range(n)]

    faces = VGroup()
    faces.add(Polygon(*bottom, fill_color=TEAL, fill_opacity=0.18, stroke_width=0))
    faces.add(Polygon(*top, fill_color=TEAL, fill_opacity=0.22, stroke_width=0))
    for k in range(n):
        k2 = (k + 1) % n
        faces.add(Polygon(top[k], top[k2], bottom[k2], bottom[k],
                          fill_color=TEAL, fill_opacity=0.12, stroke_width=0))

    edges = VGroup()
    for k in range(n):
        k2 = (k + 1) % n
        edges.add(Line(top[k], top[k2], color=RED, stroke_width=2.4))
        if upper_edge[k]:
            edges.add(DashedLine(bottom[k], bottom[k2], color=RED,
                                 stroke_opacity=0.5, stroke_width=1.4,
                                 dash_length=0.05))
        else:
            edges.add(Line(bottom[k], bottom[k2], color=RED, stroke_width=2.2))
    for k in range(n):
        if far_vertex[k]:
            edges.add(DashedLine(bottom[k], top[k], color=RED,
                                 stroke_opacity=0.5, stroke_width=1.4,
                                 dash_length=0.05))
        else:
            edges.add(Line(bottom[k], top[k], color=RED, stroke_width=2.0))

    dots = VGroup(*[Dot(p, radius=0.058, color=YELLOW) for p in bottom + top])
    return faces, edges, dots


def counter(n):
    v, e, f = 2 * n, 3 * n, n + 2

    def pair(symbol, value, color):
        return VGroup(
            Text(symbol, font=FONT, font_size=20, color=color),
            Text(str(value), font=FONT, font_size=20, color=color),
        ).arrange(RIGHT, buff=0.04)

    row = VGroup(
        pair("V=", v, V_COLOR),
        pair("E=", e, E_COLOR),
        pair("F=", f, F_COLOR),
    ).arrange(RIGHT, buff=0.22)
    equation = VGroup(
        Text(str(v), font=FONT, font_size=20, color=V_COLOR),
        Text("−", font=FONT, font_size=20, color=WHITE),
        Text(str(e), font=FONT, font_size=20, color=E_COLOR),
        Text("+", font=FONT, font_size=20, color=WHITE),
        Text(str(f), font=FONT, font_size=20, color=F_COLOR),
        Text("= 2", font=FONT, font_size=20, color=GOLD),
    ).arrange(RIGHT, buff=0.08)
    return VGroup(row, equation).arrange(DOWN, buff=0.12)


class PrismEuler(Scene):
    def construct(self):
        title = Text("棱柱与欧拉定理", font=FONT, font_size=36, color=WHITE)
        title.to_edge(UP, buff=0.35)
        subtitle = VGroup(
            Text("V", font=FONT, font_size=26, color=V_COLOR),
            Text("−", font=FONT, font_size=26, color=WHITE),
            Text("E", font=FONT, font_size=26, color=E_COLOR),
            Text("+", font=FONT, font_size=26, color=WHITE),
            Text("F", font=FONT, font_size=26, color=F_COLOR),
            Text("= 2", font=FONT, font_size=26, color=GOLD),
        ).arrange(RIGHT, buff=0.12)
        subtitle.next_to(title, DOWN, buff=0.12)
        legend = VGroup(
            Text("顶点 ", font=FONT, font_size=17, color=GRAY_B),
            Text("V", font=FONT, font_size=17, color=V_COLOR),
            Text("　棱 ", font=FONT, font_size=17, color=GRAY_B),
            Text("E", font=FONT, font_size=17, color=E_COLOR),
            Text("　面 ", font=FONT, font_size=17, color=GRAY_B),
            Text("F", font=FONT, font_size=17, color=F_COLOR),
        ).arrange(RIGHT, buff=0.02)
        legend.next_to(subtitle, DOWN, buff=0.12)
        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.2),
                  FadeIn(legend, shift=UP * 0.2), run_time=1.3)

        xs = [-4.8, -1.6, 1.6, 4.8]
        blocks = []
        for n, x in zip([3, 4, 5, 6], xs):
            faces, edges, dots = prism_parts(n, np.array([x, 0.5, 0.0]))
            name = Text(NAMES[n], font=FONT, font_size=22, color=WHITE)
            name.move_to([x, -1.05, 0])
            cnt = counter(n).move_to([x, -1.65, 0])
            blocks.append((faces, edges, dots, name, cnt))

        for faces, edges, dots, name, cnt in blocks:
            self.play(FadeIn(faces), run_time=0.55)
            self.play(Create(edges), run_time=0.75)
            self.play(LaggedStart(*[GrowFromCenter(d) for d in dots],
                                  lag_ratio=0.05), run_time=0.65)
            self.play(FadeIn(name, shift=UP * 0.15),
                      FadeIn(cnt, shift=UP * 0.15), run_time=0.6)

        summary = VGroup(
            Text("n 棱柱：", font=FONT, font_size=23, color=WHITE),
            Text("V", font=FONT, font_size=23, color=V_COLOR),
            Text(" = 2n，", font=FONT, font_size=23, color=WHITE),
            Text("E", font=FONT, font_size=23, color=E_COLOR),
            Text(" = 3n，", font=FONT, font_size=23, color=WHITE),
            Text("F", font=FONT, font_size=23, color=F_COLOR),
            Text(" = n+2  →  2n − 3n + (n+2) = 2", font=FONT, font_size=23, color=GOLD),
        ).arrange(RIGHT, buff=0.02).to_edge(DOWN, buff=1.25)
        self.play(FadeIn(summary, shift=UP * 0.2), run_time=1.0)
        self.wait(2)
