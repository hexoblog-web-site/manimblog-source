from manim import *

CN = "STLiti"
MONO = "Consolas"


class LabeledArrowAnatomy(Scene):
    """Label 的三层结构，以及 label_position 落到末端会盖住箭尖。"""

    def construct(self):
        title = Text("标签箭头拆开看", font=CN, font_size=34, color=BLUE_B)
        title.to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        arrow = LabeledArrow(label=r"y = kx + b", start=3.4 * LEFT, end=3.4 * RIGHT,
                             color=BLUE_B, stroke_width=5)
        arrow.move_to(UP * 1.95)
        self.play(Create(arrow), run_time=1.0)

        items = [
            ("label.background_rect", "底盒，默认就有一层", YELLOW),
            ("label.rendered_label", "文字本体", TEAL),
            ("label.frame", "白色外框，默认也画", GREEN),
        ]
        rows = VGroup()
        for path, note, col in items:
            p = Text(path, font=MONO, font_size=18, color=col)
            n = Text(note, font=CN, font_size=18, color=GREY_B)
            n.next_to(p, RIGHT, buff=0.3)
            rows.add(VGroup(p, n))
        rows.arrange(DOWN, buff=0.44, aligned_edge=LEFT).move_to(UP * 0.5 + LEFT * 0.3)

        for r, (path, note, col), target in zip(rows, items,
                                                [arrow.label.background_rect,
                                                 arrow.label.rendered_label,
                                                 arrow.label.frame]):
            self.play(FadeIn(r, shift=RIGHT * 0.12), run_time=0.5)
            if path.startswith("label.frame"):
                circ = SurroundingRectangle(target, color=col, buff=0.05, stroke_width=2.5)
                self.play(Create(circ), run_time=0.55)
                self.play(FadeOut(circ), run_time=0.3)
            else:
                self.play(Circumscribe(target, color=col, buff=0.06, time_width=0.5), run_time=0.9)
        foot = Text("arrow.label 本身就是个 VGroup，三层都在里面", font=CN,
                    font_size=20, color=GREY_B)
        foot.move_to(DOWN * 1.35)
        self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
        self.wait(1.0)

        # label_position 落在末端会盖住箭尖
        self.play(FadeOut(rows), FadeOut(arrow), FadeOut(foot), run_time=0.6)

        pos_title = Text("label_position 落到 1.0，标签就压在箭尖上", font=CN, font_size=22, color=ORANGE)
        pos_title.move_to(UP * 1.55)
        self.play(FadeIn(pos_title), run_time=0.5)

        group = VGroup()
        for p, x in zip((0.0, 0.7, 1.0), (-3.35, 0, 3.35)):
            a = LabeledArrow(label="ab", start=1.25 * LEFT, end=1.25 * RIGHT,
                             label_position=p, color=BLUE_B, stroke_width=4,
                             label_config={"font_size": 30})
            t = Text("%.1f" % p, font=MONO, font_size=20, color=GREY_B)
            t.next_to(a, DOWN, buff=0.7)
            a.move_to(RIGHT * x + DOWN * 0.45)
            t.move_to(RIGHT * x + DOWN * 1.42)
            group.add(VGroup(a, t))

        self.play(*[Create(g[0]) for g in group], run_time=1.4)
        self.play(*[FadeIn(g[1]) for g in group], run_time=0.5)
        self.wait(0.4)

        bad = SurroundingRectangle(group[2][0], color=RED_B, buff=0.12, corner_radius=0.08, stroke_width=2.5)
        self.play(Create(bad), run_time=0.5)
        warn = Text("标签把箭头盖住了", font=CN, font_size=19, color=RED_B)
        warn.move_to(DOWN * 2.45)
        self.play(FadeIn(warn, shift=UP * 0.1), run_time=0.5)
        self.wait(2.2)
