from manim import *

CN = "STLiti"
MONO = "Consolas"


class PartialStyles(Scene):
    """0.22.1 实跑：t2c / t2f / t2w / t2s / t2g 只改子串样式，不作用于整段。"""

    def construct(self):
        title = VGroup(
            Text("局部样式", font=CN, font_size=30, color=BLUE_B),
            Text("  t2c / t2f / t2w / t2s / t2g", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        rows = VGroup(
            VGroup(
                Text("局部色 ", font=CN, font_size=17, color=GREY_B),
                Text("t2c", font=MONO, font_size=17, color=TEAL),
                Text(" ", font=MONO, font_size=17),
                Text("Hello Manim", font=MONO, font_size=34,
                     t2c={"Hello": RED, "Manim": GREEN}),
            ).arrange(RIGHT, buff=0.08),
            VGroup(
                Text("局部体 ", font=CN, font_size=17, color=GREY_B),
                Text("t2f/t2w", font=MONO, font_size=17, color=TEAL),
                Text(" ", font=MONO, font_size=17),
                Text("Hello Manim", font=MONO, font_size=34,
                     t2f={"Manim": "STXingkai"}, t2w={"Manim": BOLD}),
            ).arrange(RIGHT, buff=0.08),
            VGroup(
                Text("局部斜 ", font=CN, font_size=17, color=GREY_B),
                Text("t2s", font=MONO, font_size=17, color=TEAL),
                Text("   ", font=MONO, font_size=17),
                Text("Hello Manim", font=MONO, font_size=34,
                     t2s={"Hello": ITALIC}),
            ).arrange(RIGHT, buff=0.08),
            VGroup(
                Text("局部渐变 ", font=CN, font_size=17, color=GREY_B),
                Text("t2g", font=MONO, font_size=17, color=TEAL),
                Text(" ", font=MONO, font_size=17),
                Text("Hello Manim", font=MONO, font_size=34,
                     t2g={"Hello": (RED, YELLOW), "Manim": (BLUE, GREEN)}),
            ).arrange(RIGHT, buff=0.08),
        ).arrange(DOWN, buff=0.42).shift(UP * 0.25)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows],
                              lag_ratio=0.15), run_time=1.8)

        note = VGroup(
            Text("实测：t2c 逐字 fill 前 5 红 / 后 5 绿；", font=CN, font_size=15, color=GRAY_B),
            Text("t2*", font=MONO, font_size=15, color=GRAY_B),
            Text(" 的键是子串，值与整段参数同类型。", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.8)
