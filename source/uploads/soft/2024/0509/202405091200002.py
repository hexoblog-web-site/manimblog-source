from manim import *

CN = "STLiti"
MONO = "Consolas"


class ElbowAnatomy(Scene):
    """Elbow 只有三个关键点：拐点、两个自由端。width 是臂长。"""

    def construct(self):
        title = VGroup(
            Text("Elbow", font=MONO, font_size=34, color=BLUE_B),
            Text(" 只是两条线段", font=CN, font_size=34, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.34)
        sub = Text("width=3  angle=0", font=MONO, font_size=17, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.1)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(sub), run_time=0.7)

        e = Elbow(width=3, color=BLUE).move_to(LEFT * 3.35 + DOWN * 0.15)
        self.play(Create(e), run_time=1.0)

        bbox = DashedVMobject(SurroundingRectangle(e, color=GREY_C, buff=0),
                              num_dashes=70, dashed_ratio=0.5)
        bbox.set_stroke(width=1.1, opacity=0.7)
        self.play(Create(bbox), run_time=0.6)

        A = e.get_corner(UL)      # 自由端 1
        C = e.get_corner(UR)      # 拐点
        B = e.get_corner(DR)      # 自由端 2

        dA = Dot(A, radius=0.075, color=TEAL)
        dC = Dot(C, radius=0.075, color=RED)
        dB = Dot(B, radius=0.075, color=TEAL)
        self.play(GrowFromCenter(dA), GrowFromCenter(dC), GrowFromCenter(dB),
                  run_time=0.6)

        tA = Text("自由端", font=CN, font_size=18, color=TEAL)
        tA.next_to(dA, LEFT, buff=0.16)
        tC = Text("拐点", font=CN, font_size=18, color=RED)
        tC.next_to(dC, UP, buff=0.12)
        tB = Text("自由端", font=CN, font_size=18, color=TEAL)
        tB.next_to(dB, DOWN, buff=0.14)
        self.play(FadeIn(tA), FadeIn(tC), FadeIn(tB), run_time=0.6)

        # 臂长标注画在 L 的内侧
        y1 = C[1] - 0.34
        arm1 = DoubleArrow([A[0], y1, 0], [C[0], y1, 0], color=YELLOW, buff=0,
                           stroke_width=2, tip_length=0.15)
        l1 = Text("width", font=MONO, font_size=16, color=YELLOW)
        l1.next_to(arm1, DOWN, buff=0.1)

        x2 = C[0] - 0.34
        arm2 = DoubleArrow([x2, B[1], 0], [x2, C[1], 0], color=YELLOW, buff=0,
                           stroke_width=2, tip_length=0.15)
        l2 = Text("width", font=MONO, font_size=16, color=YELLOW)
        l2.next_to(arm2, LEFT, buff=0.1)

        self.play(GrowArrow(arm1), GrowArrow(arm2), FadeIn(l1), FadeIn(l2),
                  run_time=0.8)

        notes = [
            ("拐点在 (3, 3)", "不在原点，也不在中心", RED),
            ("两端在 (0, 3) 和 (3, 0)", "默认开口朝左下", TEAL),
            ("get_center() 是外接框中心", "(1.5, 1.5)", GREY_B),
        ]
        y = 1.45
        for head, note, col in notes:
            h = Text(head, font=CN, font_size=19, color=col)
            h.move_to(RIGHT * 0.55 + UP * y, aligned_edge=LEFT)
            n = Text(note, font=CN, font_size=16, color=GREY_B)
            n.next_to(h, DOWN, buff=0.1, aligned_edge=LEFT)
            self.play(FadeIn(h, shift=RIGHT * 0.1), FadeIn(n), run_time=0.5)
            y -= 1.1

        self.wait(2.6)
