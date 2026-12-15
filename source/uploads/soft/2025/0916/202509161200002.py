from manim import *


def title_block(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


class ArcPathCompare(Scene):
    def construct(self):
        self.add(
            title_block(
                "同样的起点终点，两条路径",
                "path_arc=0 straight   |   path_arc=-PI/2 arc",
            )
        )

        A = LEFT * 3.5 + DOWN * 1.15
        B = RIGHT * 3.5 + DOWN * 1.15

        def tri(color, ang):
            return Triangle(color=color, stroke_width=6).scale(0.52).rotate(ang)

        s1 = tri(BLUE, 0).move_to(A)
        t1 = tri(BLUE, PI / 2).move_to(B)
        tr1 = TracedPath(s1.get_center, stroke_color=BLUE, stroke_width=4, stroke_opacity=0.85)

        f1 = foot("path_arc = 0：三角形沿直线飞过去")
        self.add(s1, tr1, f1)
        self.play(Transform(s1, t1, path_arc=0, run_time=2.2))
        self.wait(0.3)
        self.play(FadeOut(s1), run_time=0.3)

        s2 = tri(TEAL, 0).move_to(A)
        t2 = tri(TEAL, PI / 2).move_to(B)
        tr2 = TracedPath(s2.get_center, stroke_color=TEAL, stroke_width=4, stroke_opacity=0.85)

        f2 = foot("path_arc = -PI/2：同一个位移，绕中点画了段弧")
        self.add(s2, tr2)
        self.play(FadeOut(f1), FadeIn(f2), run_time=0.4)
        self.play(Transform(s2, t2, path_arc=-PI / 2, run_time=2.2))
        self.wait(0.3)

        f3 = foot("路径由 path_arc 决定，落点完全一样")
        self.play(FadeOut(f2), FadeIn(f3), run_time=0.5)
        self.wait(1.2)
