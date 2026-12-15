from manim import *

CN = "STLiti"
MONO = "Consolas"


class CodeChineseMix(Scene):
    """中文注释方案：Code 单一字体限制 + Text(STLiti) 中文注释用 VGroup.arrange(RIGHT) 混排。0.22.1 实测。"""

    def construct(self):
        title = VGroup(
            Text("中文注释：", font=CN, font_size=28, color=BLUE_B),
            Text("Text + STLiti", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 代码本体保持 Consolas（纯 ASCII）
        code = Code(
            code_string='def greet(name):\n    return "Hi " + name',
            language="python", formatter_style="github-dark",
            paragraph_config={"font": MONO, "font_size": 23, "line_spacing": 0.6},
        ).scale(0.95).move_to(UP * 1.55)
        self.play(FadeIn(code), run_time=1.0)

        # 中文注释用 STLiti，拆成独立 Text 用 VGroup 与代码名混排
        ann = VGroup(
            Text("中文注释：", font=CN, font_size=20, color=GOLD),
            Text("# 向指定的人问好", font=CN, font_size=20, color=GOLD),
        ).arrange(RIGHT, buff=0.12).move_to(DOWN * 0.45)
        self.play(FadeIn(ann), run_time=0.7)

        mix = VGroup(
            Text("说明文字用 ", font=CN, font_size=18),
            Text("STLiti", font=MONO, font_size=18, color=TEAL),
            Text("，代码用 ", font=CN, font_size=18),
            Text("Consolas", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 1.25)
        self.play(FadeIn(mix), run_time=0.6)

        note = VGroup(
            Text("实测：", font=CN, font_size=13.5, color=YELLOW),
            Text("Code", font=MONO, font_size=13.5, color=YELLOW),
            Text(" 只有一个 ", font=CN, font_size=13.5, color=YELLOW),
            Text("Paragraph", font=MONO, font_size=13.5, color=YELLOW),
            Text(" 字体；把中文写进 ", font=CN, font_size=13.5, color=YELLOW),
            Text("code_string", font=MONO, font_size=13.5, color=YELLOW),
            Text(" 会整段换字体", font=CN, font_size=13.5, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.45)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.4)
