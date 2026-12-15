from manim import *

CN = "STLiti"
MONO = "Consolas"


class BasicList(Scene):
    """BulletedList 基础：英文项 + 圆点 + buff 行距对比。0.22.1 实测。"""

    def construct(self):
        title = VGroup(
            Text("项目列表：", font=CN, font_size=28, color=BLUE_B),
            Text("BulletedList", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 基础列表：3 个英文项（传中文会触发 LaTeX Unicode 错）
        base = BulletedList("alpha", "beta", "gamma", font_size=30).move_to(UP * 1.7)
        self.play(Write(base), run_time=1.2)

        # 行距对比：buff 只改纵向间距，不改内容
        tight = BulletedList("alpha", "beta", "gamma", font_size=20, buff=0.2)
        loose = BulletedList("alpha", "beta", "gamma", font_size=20, buff=0.8)
        tg = VGroup(
            VGroup(
                Text("紧 ", font=CN, font_size=13, color=TEAL),
                Text("buff=0.2", font=MONO, font_size=13, color=TEAL),
            ).arrange(RIGHT, buff=0.04),
            tight,
        ).arrange(DOWN, buff=0.18).move_to(DOWN * 1.45 + LEFT * 3.4)
        lg = VGroup(
            VGroup(
                Text("松 ", font=CN, font_size=13, color=GOLD),
                Text("buff=0.8", font=MONO, font_size=13, color=GOLD),
            ).arrange(RIGHT, buff=0.04),
            loose,
        ).arrange(DOWN, buff=0.18).move_to(DOWN * 1.45 + RIGHT * 3.4)
        self.play(FadeIn(tg, shift=UP * 0.2), FadeIn(lg, shift=UP * 0.2), run_time=1.0)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("buff", font=MONO, font_size=14, color=YELLOW),
            Text(" 增大行距，", font=CN, font_size=14, color=YELLOW),
            Text("dot_scale_factor", font=MONO, font_size=14, color=YELLOW),
            Text(" 调圆点大小；英文项 OK，中文项 Unicode 错", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
