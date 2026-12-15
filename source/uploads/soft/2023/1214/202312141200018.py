from manim import *

CN = "STLiti"
MONO = "Consolas"


class T2FAndMarkup(Scene):
    """0.22.1 实跑：t2f/t2s/t2w 按字符改体；MarkupText 的 fgcolor 覆盖 color 参数。"""

    def construct(self):
        title = VGroup(
            Text("按字符字体属性与 MarkupText", font=CN, font_size=30, color=BLUE_B),
            Text("t2f / t2s / t2w · fgcolor", font=MONO, font_size=16, color=BLUE_B),
        ).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.5)

        head1 = Text("t2f / t2s / t2w：把 C 换成 STLiti、斜体、粗体", font=CN,
                     font_size=16, color=GREY_B).shift(UP * 2.0)
        t2 = Text("AbCdEf", font=MONO, font_size=42,
                  t2f={"C": "STLiti"}, t2s={"C": ITALIC}, t2w={"C": BOLD}).shift(UP * 1.2)
        self.play(FadeIn(head1), FadeIn(t2), run_time=0.8)

        head2 = Text("MarkupText：<span fgcolor> 给片段上色，未标注的用 color", font=CN,
                     font_size=16, color=GREY_B).shift(UP * 0.25)
        mk = MarkupText(
            '<span fgcolor="#00FF00">green</span> <span fgcolor="#FF0000">red</span> blue',
            color=BLUE, font=MONO, font_size=38,
        ).shift(DOWN * 0.55)
        self.play(FadeIn(head2), FadeIn(mk), run_time=0.8)

        note = VGroup(
            Text("实测：Text 有 t2c/t2g/t2f/t2s/t2w，但不支持 fgcolor 标签；", font=CN,
                 font_size=14, color=YELLOW),
            Text("MarkupText 反之——它没有 t2*，却能用 <span fgcolor>，且标签优先级高于 color。", font=CN,
                 font_size=14, color=YELLOW),
        ).arrange(DOWN, buff=0.12).move_to([0, -2.45, 0])
        self.play(FadeIn(note), run_time=0.5)

        note2 = Text("实测：Text 没有 set_color_by_tex，那是 MathTex 的方法。", font=CN,
                     font_size=14, color=GOLD_B).move_to([0, -3.15, 0])
        self.play(FadeIn(note2), run_time=0.5)
        self.wait(1.0)
