from manim import *

CN = "STLiti"
MONO = "Consolas"


class RoundedBasics(Scene):
    """corner_radius 就是四个角上那段圆弧的半径。"""

    def construct(self):
        title = VGroup(
            Text("RoundedRectangle", font=MONO, font_size=32, color=BLUE_B),
            Text(" 把四个角磨圆", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.3)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        rect = Rectangle(width=4.4, height=2.2, color=RED)
        rect.move_to(LEFT * 3.5 + UP * 1.35)
        rlab = Text("Rectangle", font=MONO, font_size=18, color=RED)
        rlab.next_to(rect, DOWN, buff=0.24)

        rr = RoundedRectangle(width=4.4, height=2.2, corner_radius=0.65, color=TEAL)
        rr.move_to(RIGHT * 3.3 + UP * 1.35)
        qlab = Text("corner_radius=0.65", font=MONO, font_size=18, color=TEAL)
        qlab.next_to(rr, DOWN, buff=0.24)

        self.play(Create(rect), FadeIn(rlab), run_time=0.9)
        self.play(Create(rr), FadeIn(qlab), run_time=0.9)

        # 右上角：圆心、半径，一眼看出圆弧从哪来
        corner = rr.get_corner(UR)
        d = np.sign(corner - rr.get_center())
        c = Circle(radius=0.65, color=YELLOW, stroke_width=2)
        c.move_to(corner - d * 0.65)
        rad = Line(c.get_center(), c.get_center() + RIGHT * 0.65 + DOWN * 0.0,
                   color=YELLOW, stroke_width=2)
        dot = Dot(c.get_center(), radius=0.035, color=YELLOW)
        rtxt = Text("r", font=MONO, font_size=22, color=YELLOW)
        rtxt.next_to(rad, UP, buff=0.02).shift(LEFT*0.18)

        self.play(Create(c), run_time=0.7)
        self.play(FadeIn(dot), GrowArrow(rad) if False else Create(rad),
                  FadeIn(rtxt), run_time=0.7)

        note = Text("每个角切掉半径那一段，再用四分之一圆弧接上",
                    font=CN, font_size=19, color=YELLOW)
        note.move_to(DOWN * 0.62)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)

        mono = Text("RoundedRectangle(width=4.4, height=2.2, corner_radius=0.65)",
                    font=MONO, font_size=17, color=GREY_A)
        mono.move_to(DOWN * 1.55)
        self.play(FadeIn(mono), run_time=0.5)

        pts = VGroup(
            Text("Rectangle: points = 16", font=MONO, font_size=16, color=GREY_B),
            Text("RoundedRectangle: points = 32", font=MONO, font_size=16, color=GREY_B),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        pts.move_to(DOWN * 2.35)
        self.play(FadeIn(pts), run_time=0.6)
        self.wait(2.4)
