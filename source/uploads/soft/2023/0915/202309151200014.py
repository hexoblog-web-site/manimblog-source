from manim import *

CN = "STLiti"
MONO = "Consolas"


class TrajectoryFollow(Scene):
    """轨迹跟随：dl 与 arc 每帧 become 重建，跟着笔尖 d2 走；clear_updaters 后定格。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("轨迹跟随：updater 每帧重建", font=CN, font_size=28, color=BLUE_B),
            Text("  add_updater · become", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        needle = np.array([-3.4, -0.8, 0.0])
        start = needle + np.array([0.0, 1.8, 0.0])
        r = float(np.linalg.norm(start - needle))
        d1 = Dot(point=needle, radius=0.11, color=RED)
        d2 = Dot(point=start, radius=0.11, color=GREEN)
        dl = DashedLine(needle, start, color=YELLOW, stroke_width=3)
        arc = ArcBetweenPoints(start, start, radius=r, color=TEAL, stroke_width=5)

        cnt_box = VGroup(
            Text("每帧 ", font=CN, font_size=14, color=YELLOW),
            Text("become", font=MONO, font_size=14, color=YELLOW),
            Text(" 重建 dl 与 arc", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).to_edge(UR, buff=0.9)

        def follow_line(z):
            z.become(DashedLine(d1.get_center(), d2.get_center(),
                                color=YELLOW, stroke_width=3))

        def follow_arc(z):
            z.become(ArcBetweenPoints(start, d2.get_center(), radius=r,
                                      color=TEAL, stroke_width=5))

        dl.add_updater(follow_line)
        arc.add_updater(follow_arc)

        lab = VGroup(
            Text("d1 = ", font=MONO, font_size=14, color=RED),
            Text("针（不动）", font=CN, font_size=14, color=RED),
        ).arrange(RIGHT, buff=0.05).next_to(d1, DOWN, buff=0.32)
        lab2 = VGroup(
            Text("d2 = ", font=MONO, font_size=14, color=GREEN),
            Text("笔（旋转）", font=CN, font_size=14, color=GREEN),
        ).arrange(RIGHT, buff=0.05).next_to(d2, RIGHT, buff=0.22)

        self.play(FadeIn(d1, d2, dl, arc, cnt_box, lab, lab2), run_time=0.8)
        self.play(
            Rotate(d2, about_point=needle, axis=OUT, angle=PI * 0.9, rate_func=linear),
            run_time=2.8,
        )
        self.wait(0.2)

        arc.clear_updaters()
        dl.clear_updaters()
        self.remove(d1, d2, dl, cnt_box, lab, lab2)

        note = VGroup(
            Text("clear_updaters 后弧被定格，只留下画好的 ", font=CN, font_size=14, color=GRAY_B),
            Text("arc", font=MONO, font_size=14, color=TEAL),
            Text(" —— 这就是圆规动画的返回值", font=CN, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.38)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.6)
