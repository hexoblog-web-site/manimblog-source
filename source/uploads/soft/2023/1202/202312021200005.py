from manim import *

CN = "STLiti"
MONO = "Consolas"


class MatrixBasic(Scene):
    """基础 Matrix：元素走 MathTex(LaTeX)，h_buff/v_buff/bracket_*buff 控制间距。0.22.1 实测。"""

    def construct(self):
        title = VGroup(
            Text("基础矩阵：", font=CN, font_size=28, color=BLUE),
            Text("Matrix", font=MONO, font_size=25, color=BLUE),
        ).arrange(RIGHT, buff=0.15).to_edge(UP, buff=0.4)
        self.play(FadeIn(title), run_time=0.5)

        sub = VGroup(
            Text("元素默认 ", font=CN, font_size=17),
            Text("MathTex", font=MONO, font_size=17, color=TEAL),
            Text("，间距参数实调", font=CN, font_size=17),
        ).arrange(RIGHT, buff=0.05).next_to(title, DOWN, buff=0.2)
        self.play(FadeIn(sub), run_time=0.4)

        def note(cn, mono, col=YELLOW):
            return VGroup(
                Text(cn, font=CN, font_size=17, color=col),
                Text(mono, font=MONO, font_size=17, color=col),
            ).arrange(RIGHT, buff=0.07).move_to(DOWN * 2.35)

        data = [[1, 2], [3, 4]]
        base = Matrix(data)
        self.play(Write(base), run_time=0.8)
        n = note("默认列距 ", "h_buff=1.3")
        self.play(FadeIn(n), run_time=0.4)
        self.wait(0.3)

        mh = Matrix(data, h_buff=2.2)
        self.play(Transform(base, mh),
                  Transform(n, note("拉大列距 ", "h_buff=2.2")), run_time=0.8)
        self.wait(0.3)

        mv = Matrix(data, h_buff=2.2, v_buff=2.0)
        self.play(Transform(base, mv),
                  Transform(n, note("再拉大行距 ", "v_buff=2.0")), run_time=0.8)
        self.wait(0.3)

        mb = Matrix(data, h_buff=2.2, v_buff=2.0, bracket_h_buff=0.8)
        self.play(Transform(base, mb),
                  Transform(n, note("括号离元素 ", "bracket_h_buff=0.8")), run_time=0.8)
        self.wait(0.4)

        foot = VGroup(
            Text("实测：", font=CN, font_size=15, color=GOLD),
            Text("h_buff/v_buff", font=MONO, font_size=15, color=GOLD),
            Text(" 改元素间距，", font=CN, font_size=15, color=GOLD),
            Text("bracket_*buff", font=MONO, font_size=15, color=GOLD),
            Text(" 改括号位置", font=CN, font_size=15, color=GOLD),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.05)
        self.play(FadeIn(foot), run_time=0.5)
        self.wait(1.0)
