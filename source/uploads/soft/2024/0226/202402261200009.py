from manim import *

CN = "STLiti"
MONO = "Consolas"


class SplitAndColor(Scene):
    """0.22.1 实跑：多字符串参数拆段 + tex_to_color_map 上色。"""

    def construct(self):
        title = VGroup(
            Text("公式拆分与逐段上色", font=CN, font_size=34, color=BLUE_B),
            Text('  MathTex("E", "=", "mc", "^2")', font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        parts = MathTex("E", "=", "mc", "^2", font_size=64,
                        tex_to_color_map={"E": YELLOW, "mc": TEAL})
        parts.move_to(UP * 1.0)
        self.play(Write(parts), run_time=1.0)
        self.wait(0.4)

        cnt = VGroup(
            Text("submobjects = ", font=MONO, font_size=20, color=GREY_B),
            Text("4", font=MONO, font_size=24, color=MAROON),
            Text("  每段都能单独 play / set_color", font=CN, font_size=18, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).next_to(parts, DOWN, buff=0.55)
        self.play(FadeIn(cnt), run_time=0.5)

        for p in parts:
            self.play(p.animate.scale(1.25).set_color(MAROON), run_time=0.35)
            self.play(p.animate.scale(1 / 1.25), run_time=0.35)
        self.wait(0.3)

        iso = MathTex(r"E = mc^2", substrings_to_isolate=["E", "mc^2"], font_size=48)
        iso.set_color_by_tex("E", YELLOW)
        iso.move_to(DOWN * 2.0)
        self.play(FadeIn(iso), run_time=0.6)

        iso_note = VGroup(
            Text("单字符串 + substrings_to_isolate：", font=CN, font_size=16, color=GREY_B),
            Text("get_part_by_tex()", font=MONO, font_size=16, color=TEAL),
            Text(" 仍能单独取段（顶层仍是 1 段）", font=CN, font_size=16, color=GREY_B),
        ).arrange(RIGHT, buff=0.1).next_to(iso, DOWN, buff=0.3)
        self.play(FadeIn(iso_note), run_time=0.5)
        self.wait(1.5)
