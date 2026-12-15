from manim import *

CN = "STLiti"
MONO = "Consolas"


class MathTexMix(Scene):
    """MathTex / Tex：数学公式 + 局部着色 + Text 混排。040 篇对比 Text vs MathTex，本篇聚焦混排与着色。"""

    def construct(self):
        title = VGroup(
            Text("公式系列：", font=CN, font_size=28, color=BLUE_B),
            Text("MathTex / Tex", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 经典公式
        f1 = MathTex("a^2 + b^2 = c^2", font_size=40).move_to(UP * 2.0)
        self.play(Write(f1), run_time=0.9)

        # 局部着色：substrings_to_isolate + tex_to_color_map（探针实测参数存在）
        f2 = MathTex(
            "E", "=", "m", "c^2",
            substrings_to_isolate=["E", "m"],
            tex_to_color_map={"E": YELLOW, "m": TEAL},
            font_size=38,
        ).move_to(UP * 1.05)
        self.play(Write(f2), run_time=0.9)

        # 中文说明 + 公式 混排
        cap = VGroup(
            Text("欧拉公式：", font=CN, font_size=22, color=GOLD),
            MathTex("e^{i\\pi} + 1 = 0", font_size=26),
        ).arrange(RIGHT, buff=0.15).move_to(DOWN * 0.15)
        self.play(FadeIn(cap), run_time=0.7)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("substrings_to_isolate", font=MONO, font_size=15, color=YELLOW),
            Text(" + ", font=CN, font_size=15, color=YELLOW),
            Text("tex_to_color_map", font=MONO, font_size=15, color=YELLOW),
            Text(" 给公式局部上色；中文用 Text 拼", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 1.4)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
