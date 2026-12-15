from manim import *

CN = "STLiti"
MONO = "Consolas"


class ListTitleMix(Scene):
    """BulletedList / Title：Tex 家族列表与标题，中文项会触发 LaTeX Unicode 错误，中文改用 Text 自搭。"""

    def construct(self):
        title = VGroup(
            Text("列表与标题：", font=CN, font_size=28, color=BLUE_B),
            Text("BulletedList / Title", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # Title：自动置顶，默认带下划线（英文/公式 OK）
        t = Title("Math Formulas", font_size=30).move_to(UP * 2.2)
        self.play(FadeIn(t), run_time=0.7)

        # BulletedList：纯公式项（实测中文项触发 LaTeX Unicode 错误）
        bl = BulletedList(
            "$a^2 + b^2 = c^2$", "$E = mc^2$", "$e^{i\\pi} + 1 = 0$",
            font_size=26,
        ).move_to(UP * 0.6)
        self.play(Write(bl), run_time=1.2)

        # 中文替代：用 Text 自己搭列表
        cap = VGroup(
            Text("中文列表用 Text 自搭：", font=CN, font_size=20, color=GOLD),
        ).move_to(DOWN * 1.15)
        zh = VGroup(
            Text("· 勾股定理", font=CN, font_size=22, color=TEAL),
            Text("· 质能方程", font=CN, font_size=22, color=TEAL),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(DOWN * 2.0)
        self.play(FadeIn(cap), FadeIn(zh, shift=UP * 0.2), run_time=0.9)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("BulletedList/Title", font=MONO, font_size=14, color=YELLOW),
            Text(" 传中文触发 LaTeX Unicode 错；中文改用 ", font=CN, font_size=14, color=YELLOW),
            Text("Text", font=MONO, font_size=14, color=YELLOW),
            Text(" 自搭", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.1)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
