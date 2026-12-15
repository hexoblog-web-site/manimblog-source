from manim import *

CN = "STLiti"
MONO = "Consolas"


class TitleBase(Scene):
    """Title 基础：自动置顶 + 下划线，英文/公式 OK；text_parts 可传多段。0.22.1 实测。"""

    def construct(self):
        header = VGroup(
            Text("标题基础：", font=CN, font_size=28, color=BLUE_B),
            Text("Title", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        # 默认 Title：构造时自动 to_edge(UP)，自带下划线；这里下移演示
        t1 = Title("How to learn Manim", font_size=32).move_to(UP * 2.15)
        self.play(FadeIn(t1), run_time=0.8)

        # 多段 text_parts：逗号分隔的多个字符串会拼成一行
        t2 = Title("Part 1", "Part 2", font_size=30).move_to(UP * 1.15)
        self.play(FadeIn(t2), run_time=0.7)

        # 公式标题：走 LaTeX，$...$ 包裹
        t3 = Title(r"$x^2 + y^2 = z^2$", font_size=34).move_to(UP * 0.15)
        self.play(FadeIn(t3), run_time=0.7)

        cap = VGroup(
            Text("自动置顶 + 下划线，", font=CN, font_size=20, color=GOLD),
            Text("text_parts", font=MONO, font_size=18, color=GOLD),
            Text(" 可传多段", font=CN, font_size=20, color=GOLD),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 1.1)
        self.play(FadeIn(cap), run_time=0.6)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("Title", font=MONO, font_size=15, color=YELLOW),
            Text(" 继承 ", font=CN, font_size=15, color=YELLOW),
            Text("Tex -> MathTex", font=MONO, font_size=15, color=YELLOW),
            Text("，底层 LaTeX，英文/公式 OK", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.25)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
