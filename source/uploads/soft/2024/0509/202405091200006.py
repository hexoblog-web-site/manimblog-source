from manim import *

CN = "STLiti"
MONO = "Consolas"


class ElbowWidthLab(Scene):
    """width 就是臂长；但转过之后 .width 变成外接框宽，不再等于臂长。"""

    def construct(self):
        title = VGroup(
            Text("width", font=MONO, font_size=34, color=BLUE_B),
            Text(" 改的是臂长", font=CN, font_size=34, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        widths = [0.6, 1.2, 1.8, 2.4]
        cols = [TEAL, GREEN, ORANGE, RED_B]
        group = VGroup()
        for w, col in zip(widths, cols):
            e = Elbow(width=w, color=col)
            g = VGroup(e)
            lab = Text("width=%.1f" % w, font=MONO, font_size=16, color=col)
            g.add(lab)
            group.add(g)
        group.arrange(RIGHT, buff=0.85, aligned_edge=DOWN).move_to(DOWN * 0.15)
        for g in group:
            g[1].next_to(g[0], DOWN, buff=0.22)

        for g in group:
            self.play(Create(g[0]), FadeIn(g[1]), run_time=0.5)
        self.wait(0.5)

        note = Text("臂长跟着 width 走，比例没变", font=CN, font_size=20, color=YELLOW)
        note.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
        self.wait(1.2)

        # 第二幕：转 45° 之后
        self.play(FadeOut(group), FadeOut(note), run_time=0.6)

        sub = Text("把同一个 elbow 转 45°", font=CN, font_size=22, color=BLUE_B)
        sub.next_to(title, DOWN, buff=0.14)
        self.play(FadeIn(sub), run_time=0.5)

        e0 = Elbow(width=1.6, color=TEAL).move_to(LEFT * 2.6 + DOWN * 0.15)
        e1 = Elbow(width=1.6, angle=PI / 4, color=ORANGE).move_to(RIGHT * 2.6 + DOWN * 0.15)

        b0 = DashedVMobject(SurroundingRectangle(e0, color=TEAL, buff=0),
                            num_dashes=48, dashed_ratio=0.5).set_stroke(width=1.2)
        b1 = DashedVMobject(SurroundingRectangle(e1, color=ORANGE, buff=0),
                            num_dashes=48, dashed_ratio=0.5).set_stroke(width=1.2)

        l0 = Text("w=1.60  h=1.60", font=MONO, font_size=16, color=TEAL)
        l0.next_to(b0, DOWN, buff=0.3)
        l1 = Text("w=2.26  h=1.13", font=MONO, font_size=16, color=ORANGE)
        l1.next_to(b1, DOWN, buff=0.3)

        self.play(Create(e0), Create(b0), FadeIn(l0), run_time=0.7)
        self.play(Create(e1), Create(b1), FadeIn(l1), run_time=0.7)

        warn = Text("旋转后 .width 变成外接框宽 = 臂长 x 1.414", font=CN,
                    font_size=19, color=RED_B)
        warn.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(warn, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
