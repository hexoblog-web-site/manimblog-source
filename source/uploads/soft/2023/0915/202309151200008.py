from manim import *

CN = "STLiti"
MONO = "Consolas"


class OpeningAngleAndArc(Scene):
    """张角与弧：Arc 的 angle 是增量，可正可负；get_arc_length 实测弧长。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("张角与弧：angle 决定画多长", font=CN, font_size=29, color=BLUE_B),
            Text("  Arc · get_arc_length", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        center = np.array([-3.2, 0.55, 0.0])
        start = Dot(point=center + np.array([1.6, 0.0, 0.0]), radius=0.09, color=YELLOW)
        needle = Dot(point=center, radius=0.10, color=RED)
        base_line = DashedLine(center, start.get_center(), color=GRAY_C, stroke_width=2)
        self.play(FadeIn(needle, start, base_line), run_time=0.6)

        caps = []
        arcs = []
        for i, (ang, col, lab, cnlab) in enumerate([
            (PI / 3, GREEN, "PI/3", ""),
            (PI / 2, TEAL, "PI/2", ""),
            (PI, BLUE, "PI", "（半圆）"),
        ]):
            arc = Arc(radius=1.6, start_angle=0, angle=ang,
                      arc_center=center, color=col, stroke_width=6)
            arcs.append(arc)
            length = arc.get_arc_length()
            parts = [
                Text("angle=", font=MONO, font_size=14, color=col),
                Text(lab, font=MONO, font_size=14, color=col),
            ]
            if cnlab:
                parts.append(Text(cnlab, font=CN, font_size=14, color=col))
            parts.append(Text("  弧长 %.3f" % length, font=CN, font_size=14, color=col))
            cap = VGroup(*parts).arrange(RIGHT, buff=0.05).shift(
                RIGHT * 2.1 + UP * (1.5 - i * 0.75))
            caps.append(cap)
            self.play(Create(arc), run_time=1.6)
            self.play(FadeIn(cap), run_time=0.4)

        note = VGroup(
            Text("angle 是增量：正值逆时针、负值顺时针；", font=CN, font_size=14, color=GRAY_B),
            Text("Arc(start_angle, angle)", font=MONO, font_size=13, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.40)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.6)
