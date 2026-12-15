from manim import *

CN = "STLiti"
MONO = "Consolas"


class FlashShowcase(Scene):
    """综合：ApplyWave 波动 + LaggedStart 逐个 Flash，区分波动与闪光。"""

    def construct(self):
        header = VGroup(
            Text("综合应用：", font=CN, font_size=27, color=PURPLE),
            Text("Flash / ApplyWave / LaggedStart", font=MONO, font_size=19, color=PURPLE),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.4)
        self.play(FadeIn(header), run_time=0.5)

        wave_text = Text("波动是形变，闪光是发射", font=CN, font_size=26, color=BLUE_B)
        wave_text.move_to(UP * 1.8)
        self.play(FadeIn(wave_text), run_time=0.5)
        self.play(ApplyWave(wave_text, direction=UP, amplitude=0.25,
                            time_width=0.6, ripples=2, run_time=1.0), run_time=1.0)

        shapes = VGroup(
            Circle(radius=0.7, color=YELLOW, stroke_width=3).move_to(LEFT * 3.6 + DOWN * 0.9),
            Square(side_length=1.4, color=RED, stroke_width=3).move_to(DOWN * 0.9),
            Triangle(color=PURPLE, stroke_width=3).scale(0.9).move_to(RIGHT * 3.6 + DOWN * 0.9),
        )
        self.play(FadeIn(shapes), run_time=0.5)

        cols = [YELLOW, RED, PURPLE]
        flashes = [Flash(s, num_lines=18, color=c, line_length=0.5,
                         flash_radius=0.85, run_time=0.6)
                   for s, c in zip(shapes, cols)]
        self.play(LaggedStart(*flashes, lag_ratio=0.25), run_time=1.4)

        cap = VGroup(
            Text("用 ", font=CN, font_size=17, color=GOLD),
            Text("LaggedStart", font=MONO, font_size=17, color=GOLD),
            Text(" 让三次闪光错峰登场", font=CN, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.2)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.0)
