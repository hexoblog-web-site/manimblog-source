from manim import *

CN = "STLiti"
MONO = "Consolas"


class FontNameError(Scene):
    """字体名写错不报错，只 WARNING，然后静悄悄回退到默认字体。"""

    def construct(self):
        title = VGroup(
            Text("font", font=MONO, font_size=32, color=BLUE_B),
            Text(" 的名字必须一字不差", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        code = Text('Text("中文", font="STLi")', font=MONO, font_size=21,
                    color=YELLOW, t2f={"中文": CN})
        code.move_to(UP * 2.0)
        self.play(FadeIn(code, shift=RIGHT * 0.1), run_time=0.6)

        hint = Text("字母拼错，这个名字就不存在了", font=CN, font_size=18, color=RED_B)
        hint.next_to(code, DOWN, buff=0.2)
        self.play(FadeIn(hint), run_time=0.5)

        box = RoundedRectangle(width=9.6, height=1.5, corner_radius=0.12,
                               fill_color=BLACK, fill_opacity=0.55,
                               stroke_color=ORANGE, stroke_width=1.6)
        box.move_to(UP * 0.45)
        warn1 = Text("WARNING", font=MONO, font_size=18, color=ORANGE)
        warn1.move_to(box.get_left() + RIGHT * 0.9 + UP * 0.44, aligned_edge=LEFT)
        warn2 = Text("Font STLi not in ['Agency FB', 'Algerian', ...]", font=MONO,
                     font_size=15, color=GREY_A)
        warn2.move_to(box.get_left() + RIGHT * 0.9 + UP * 0.1, aligned_edge=LEFT)
        warn3 = Text("（后面是系统里全部字体名，一共 190 个）", font=CN,
                     font_size=15, color=GREY_B)
        warn3.move_to(box.get_left() + RIGHT * 0.9 + DOWN * 0.26, aligned_edge=LEFT)

        self.play(Create(box), FadeIn(warn1), run_time=0.6)
        self.play(FadeIn(warn2), FadeIn(warn3), run_time=0.6)

        res = Text("程序继续跑，画出来还是中文，只是字形变成了默认字体", font=CN,
                   font_size=19, color=GREY_A)
        res.next_to(box, DOWN, buff=0.42)
        self.play(FadeIn(res, shift=UP * 0.1), run_time=0.6)

        how = Text("先 manimpango.list_fonts() 看一眼真名", font=CN,
                   font_size=19, color=TEAL,
                   t2f={"manimpango.list_fonts()": MONO})
        how.next_to(res, DOWN, buff=0.42)
        self.play(FadeIn(how), run_time=0.5)

        cm = Text("print(list_fonts())", font=MONO, font_size=18, color=TEAL)
        cm.next_to(how, DOWN, buff=0.24)
        self.play(FadeIn(cm), run_time=0.5)

        tail = Text("190 个名字里挑一个复制过来，别手打", font=CN, font_size=17,
                    color=YELLOW)
        tail.to_edge(DOWN, buff=0.32)
        self.play(FadeIn(tail), run_time=0.5)
        self.wait(2.4)
