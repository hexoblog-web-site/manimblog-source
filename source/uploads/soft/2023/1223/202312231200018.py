from manim import *

CN = "STLiti"
MONO = "Consolas"


class EmphasisFamily(Scene):
    """强调特效全景：Indicate->Transform；Flash->AnimationGroup；Circumscribe->Succession；Wiggle。"""

    def construct(self):
        title = VGroup(
            Text("强调特效全景：", font=CN, font_size=28, color=BLUE_B),
            Text("Indicate / Flash / Circumscribe / Wiggle", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        items = [
            ("Indicate", "-> Transform", RED_B),
            ("Flash", "-> AnimationGroup", TEAL),
            ("Circumscribe", "-> Succession", GOLD),
            ("Wiggle", "-> Animation", PURPLE),
        ]
        cards = VGroup()
        for i, (name, note, col) in enumerate(items):
            x = -4.95 + i * 3.3
            bg = RoundedRectangle(
                width=3.05, height=1.05, corner_radius=0.1,
                stroke_color=col, stroke_width=1.5,
                fill_color=col, fill_opacity=0.07,
            ).move_to([x, 1.95, 0])
            nm = Text(name, font=MONO, font_size=17, color=col).move_to([x, 2.18, 0])
            nt = Text(note, font=MONO, font_size=12, color=GREY_B).move_to([x, 1.78, 0])
            cards.add(VGroup(bg, nm, nt))
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.25) for c in cards],
                              lag_ratio=0.18), run_time=1.4)

        sq1 = Square(side_length=1.3, color=RED_B, fill_opacity=0.4).move_to([-4.95, -0.3, 0])
        self.play(FadeIn(sq1), run_time=0.3)
        self.play(Indicate(sq1, scale_factor=1.4, color=YELLOW), run_time=1.1)

        sq2 = Square(side_length=1.3, color=TEAL, fill_opacity=0.4).move_to([-1.65, -0.3, 0])
        self.play(FadeIn(sq2), run_time=0.3)
        self.play(Flash(sq2, num_lines=12, line_length=0.5, color=GOLD), run_time=1.1)

        sq3 = Square(side_length=1.3, color=GOLD, fill_opacity=0.4).move_to([1.65, -0.3, 0])
        self.play(FadeIn(sq3), run_time=0.3)
        self.play(Circumscribe(sq3, shape=Rectangle, color=BLUE), run_time=1.1)

        sq4 = Square(side_length=1.3, color=PURPLE, fill_opacity=0.4).move_to([4.95, -0.3, 0])
        self.play(FadeIn(sq4), run_time=0.3)
        self.play(Wiggle(sq4, n_wiggles=6, scale_value=1.2), run_time=1.2)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("Flash", font=MONO, font_size=14, color=YELLOW),
            Text(" 第一个参数是 ", font=CN, font_size=15, color=YELLOW),
            Text("point", font=MONO, font_size=14, color=YELLOW),
            Text("；", font=CN, font_size=15, color=YELLOW),
            Text("Circumscribe", font=MONO, font_size=14, color=YELLOW),
            Text(" 的 ", font=CN, font_size=15, color=YELLOW),
            Text("shape", font=MONO, font_size=14, color=YELLOW),
            Text(" 只收 ", font=CN, font_size=15, color=YELLOW),
            Text("Rectangle / Circle", font=MONO, font_size=13, color=YELLOW),
            Text("。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
