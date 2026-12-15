from manim import *

CN = "STLiti"
MONO = "Consolas"
L1 = "第一行：内容中等内容中等"
L2 = "第二行：内容短"
L3 = "第三行：内容较长内容较长内容较长"


class ParaBasics(Scene):
    """基础多行段落：每个位置参数单独成行；Paragraph 的子对象是行，Text 的子对象是字。"""

    def construct(self):
        title = VGroup(
            Text("Paragraph", font=MONO, font_size=34, color=BLUE_B),
            Text(" 基础多行段落", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        sig = Text("Paragraph(*text, line_spacing=-1, alignment=None, **kwargs)",
                   font=MONO, font_size=17, color=YELLOW)
        sig.move_to(UP * 2.55)
        self.play(FadeIn(sig), run_time=0.5)

        para = Paragraph(
            L1, L2, L3,
            font=CN, font_size=29, line_spacing=0.8,
            t2c={"第一行": RED, "第二行": BLUE, "第三行": GREEN},
        ).move_to(UP * 0.25)
        self.play(FadeIn(para, shift=UP * 0.1), run_time=0.8)

        cap = VGroup(
            Text("三个字符串 = ", font=CN, font_size=18, color=GRAY_B),
            Text("3", font=MONO, font_size=18, color=TEAL),
            Text(" 个行对象：", font=CN, font_size=18, color=GRAY_B),
            Text("len(para)", font=MONO, font_size=18, color=TEAL),
            Text(" = ", font=MONO, font_size=18, color=GRAY_B),
            Text("3", font=MONO, font_size=18, color=TEAL),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 1.35)
        self.play(FadeIn(cap, shift=UP * 0.08), run_time=0.5)

        cmp_txt = VGroup(
            Text("换成 ", font=CN, font_size=17, color=GRAY_B),
            Text('Text("', font=MONO, font_size=16, color=GRAY_B),
            Text("第一行\\n第二行\\n第三行", font=CN, font_size=16, color=GRAY_B),
            Text('")', font=MONO, font_size=16, color=GRAY_B),
            Text("，行数相同但子对象是 ", font=CN, font_size=17, color=GRAY_B),
            Text("35", font=MONO, font_size=17, color=YELLOW),
            Text(" 个字", font=CN, font_size=17, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 1.9)
        self.play(FadeIn(cmp_txt), run_time=0.5)

        tip = Text("**kwargs 原样交给 Text：font / font_size / t2c / t2g 都能直接用",
                   font=CN, font_size=17, color=YELLOW)
        tip.to_edge(DOWN, buff=0.42)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(2.2)
