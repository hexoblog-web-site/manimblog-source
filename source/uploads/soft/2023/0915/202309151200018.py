from manim import *

CN = "STLiti"
MONO = "Consolas"


def ruler(sc, p1, p2, color=GREEN, angle=PI, axis=OUT):
    """圆规动画：p1 是针（不动），p2 是笔芯（绕 p1 转动画弧）。0.22.1 实跑。"""
    d1 = Dot(point=p1, radius=0.09, color=RED)
    d2 = Dot(point=p2, radius=0.09, color=color)
    dl = DashedLine(d1.get_center(), d2.get_center(), color=YELLOW, stroke_width=2)
    r = float(np.linalg.norm(p2 - p1))
    arc = ArcBetweenPoints(p2, p2, radius=r, color=color, stroke_width=5)

    def follow_line(z):
        z.become(DashedLine(d1.get_center(), d2.get_center(),
                            color=YELLOW, stroke_width=2))

    dl.add_updater(follow_line)
    if np.array_equal(axis, OUT):
        def follow_arc(z):
            z.become(ArcBetweenPoints(p2, d2.get_center(), radius=r,
                                      color=color, stroke_width=5))
    else:
        def follow_arc(z):
            z.become(ArcBetweenPoints(d2.get_center(), p2, radius=r,
                                      color=color, stroke_width=5))
    arc.add_updater(follow_arc)

    sc.add(d1, d2, dl, arc)
    sc.play(Rotate(d2, about_point=d1.get_center(), axis=axis,
                   angle=angle, rate_func=linear), run_time=2.6)

    arc.clear_updaters()
    dl.clear_updaters()
    sc.remove(d1, d2, dl)
    return arc


class CompassInPractice(Scene):
    """综合：两把圆规画弧求交点；axis=OUT/IN 控制两弧方向，最后只留圆弧。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("综合：两弧交点（尺规作图）", font=CN, font_size=28, color=BLUE_B),
            Text("  ruler() · axis=OUT / IN", font=MONO, font_size=16, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        p1 = np.array([-1.3, -1.0, 0.0])
        q1 = np.array([1.3, -0.25, 0.0])
        p2 = np.array([1.3, -1.0, 0.0])
        q2 = np.array([-1.3, -0.25, 0.0])

        a1 = ruler(self, p1, q1, color=GREEN, angle=PI / 3, axis=OUT)
        a2 = ruler(self, p2, q2, color=BLUE, angle=PI / 3, axis=IN)

        r = float(np.linalg.norm(q1 - p1))
        cross = np.array([0.0, -1.0 + np.sqrt(r * r - 1.3 * 1.3), 0.0])
        dot = Dot(point=cross, radius=0.12, color=YELLOW)
        cap = VGroup(
            Text("交点 ", font=CN, font_size=15, color=YELLOW),
            Text("(%.2f, %.2f)" % (cross[0], cross[1]), font=MONO, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).next_to(dot, UP, buff=0.28)
        self.play(FadeIn(dot, cap), run_time=0.5)

        note = VGroup(
            Text("axis=OUT 逆时针、axis=IN 顺时针；", font=CN, font_size=14, color=GRAY_B),
            Text("clear_updaters()", font=MONO, font_size=13, color=GRAY_B),
            Text(" 后两弧定格，辅助点线被移除", font=CN, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.38)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.6)
