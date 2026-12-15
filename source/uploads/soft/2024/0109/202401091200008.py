from manim import *

CN = "STLiti"
MONO = "Consolas"


class SectorAngles(Scene):
    """AnnularSector：start_angle 与 angle 只属于 Arc 家族（0.22.1 实跑）。"""

    def construct(self):
        title = VGroup(
            Text("圆环扇形：", font=CN, font_size=28, color=BLUE_B),
            Text("AnnularSector(start_angle, angle)", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        cases = [
            ("start_angle=0, angle=PI/2", "从 0° 起，张角 90°", TEAL, 0, PI / 2),
            ("start_angle=PI/4, angle=PI", "从 45° 起，张角 180°", GOLD, PI / 4, PI),
        ]
        items = VGroup()
        for i, (code_txt, note, col, sa, ang) in enumerate(cases):
            x = -3.3 + i * 6.6
            sec = AnnularSector(inner_radius=0.62, outer_radius=1.18,
                                start_angle=sa, angle=ang, color=col).move_to([x, 0.35, 0])
            bg = RoundedRectangle(
                width=5.7, height=3.6, corner_radius=0.12,
                stroke_color=col, stroke_width=1.5,
                fill_color=col, fill_opacity=0.06,
            ).move_to([x, 0.35, 0])
            lab = Text(code_txt, font=MONO, font_size=15, color=col).move_to([x, 2.32, 0])
            desc = Text(note, font=CN, font_size=15, color=GREY_B).move_to([x, -1.62, 0])
            items.add(VGroup(bg, sec, lab, desc))

        self.play(LaggedStart(*[FadeIn(it, shift=UP * 0.3) for it in items],
                              lag_ratio=0.3), run_time=1.8)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("start_angle", font=MONO, font_size=15, color=YELLOW),
            Text(" / ", font=CN, font_size=15, color=YELLOW),
            Text("angle", font=MONO, font_size=15, color=YELLOW),
            Text(" 只在 ", font=CN, font_size=15, color=YELLOW),
            Text("Arc", font=MONO, font_size=15, color=YELLOW),
            Text(" 与 ", font=CN, font_size=15, color=YELLOW),
            Text("AnnularSector", font=MONO, font_size=15, color=YELLOW),
            Text(" 的签名里。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.0)
