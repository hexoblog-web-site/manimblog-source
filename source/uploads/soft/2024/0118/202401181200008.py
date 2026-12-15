from manim import *

CN = "STLiti"
MONO = "Consolas"


class OverrideDemo(Scene):
    """-r / --fps 在 -q 之后覆盖：实测 precedence 与组合结果。"""

    def construct(self):
        title = VGroup(
            Text("覆盖顺序：", font=CN, font_size=27, color=BLUE_B),
            Text("-r", font=MONO, font_size=21, color=BLUE_B),
            Text(" 与 ", font=CN, font_size=18, color=GREY_B),
            Text("--fps", font=MONO, font_size=21, color=BLUE_B),
            Text(" 单独改一项", font=CN, font_size=18, color=GREY_B),
        ).arrange(RIGHT, buff=0.08).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        base = RoundedRectangle(
            width=8.4, height=0.78, corner_radius=0.12,
            stroke_color=GREEN_B, stroke_width=1.8,
            fill_color=GREEN_B, fill_opacity=0.1,
        ).shift(UP * 2.15)
        base_txt = VGroup(
            Text("基准 ", font=CN, font_size=16, color=GREY_B),
            Text("-qh", font=MONO, font_size=22, color=GREEN_B),
            Text("  1920 x 1080 @ 60", font=MONO, font_size=18, color=WHITE),
        ).arrange(RIGHT, buff=0.12).move_to(base.get_center())
        self.play(FadeIn(VGroup(base, base_txt)), run_time=0.5)

        arrow = VGroup(
            Text("先设档位，再按 ", font=CN, font_size=15, color=GREY_B),
            Text("CLI", font=MONO, font_size=15, color=GREY_B),
            Text(" 顺序覆盖", font=CN, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.04)
        arrow.next_to(base, DOWN, buff=0.16)
        self.play(FadeIn(arrow), run_time=0.4)

        cases = [
            ("-qh -r 1280,720", "1280 x 720 @ 60", "720p60", TEAL),
            ("-qh --fps 24", "1920 x 1080 @ 24", "1080p24", BLUE_B),
            ("-qh -r 1280,720 --fps 24", "1280 x 720 @ 24", "720p24", GOLD),
        ]
        xs = [-4.45, 0, 4.45]
        cards = VGroup()
        for (cmd, res, dname, col), x in zip(cases, xs):
            bg = RoundedRectangle(
                width=4.15, height=2.05, corner_radius=0.14,
                stroke_color=col, stroke_width=1.6,
                fill_color=col, fill_opacity=0.07,
            ).move_to([x, -0.55, 0])
            t1 = Text(cmd, font=MONO, font_size=14, color=col)
            t2 = Text(res, font=MONO, font_size=17, color=WHITE)
            t3 = VGroup(
                Text("目录 ", font=CN, font_size=13, color=GREY_B),
                Text(dname, font=MONO, font_size=15, color=col),
            ).arrange(RIGHT, buff=0.04)
            content = VGroup(t1, t2, t3).arrange(DOWN, buff=0.24).move_to(bg.get_center())
            cards.add(VGroup(bg, content))

        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards],
                              lag_ratio=0.2), run_time=1.6)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("-r", font=MONO, font_size=15, color=YELLOW),
            Text(" 改宽高，", font=CN, font_size=15, color=YELLOW),
            Text("--fps", font=MONO, font_size=15, color=YELLOW),
            Text(" 改帧率；任意一项偏离档位，", font=CN, font_size=15, color=YELLOW),
            Text("config.quality", font=MONO, font_size=15, color=YELLOW),
            Text(" 就变成 ", font=CN, font_size=15, color=YELLOW),
            Text("None", font=MONO, font_size=15, color=YELLOW),
            Text("。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.1)
