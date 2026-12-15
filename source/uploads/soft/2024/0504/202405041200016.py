from manim import *

CN = "STLiti"
MONO = "Consolas"


class SetFontTrap(Scene):
    """set_font() 存在、不报错，但画面不会变；MathTex 则根本不收中文。"""

    def construct(self):
        title = VGroup(
            Text("set_font", font=MONO, font_size=32, color=BLUE_B),
            Text(" 是个假的 setter", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 两边都是 Consolas 里没有的汉字，画出来是白方块
        left = Text("中文", font=MONO, font_size=48, color=WHITE)
        left.move_to(LEFT * 3.3 + UP * 1.55)
        lt = Text('font="Consolas"', font=MONO, font_size=15, color=GREY_A)
        lt.next_to(left, UP, buff=0.24)

        right = Text("中文", font=MONO, font_size=48, color=WHITE)
        right.move_to(RIGHT * 1.5 + UP * 1.55)
        right.set_font(CN)
        rt = Text('再 set_font("STLiti")', font=MONO, font_size=15, color=GREY_A)
        rt.next_to(right, UP, buff=0.24)

        arrow = Arrow(LEFT * 1.6 + UP * 1.55, RIGHT * 0.3 + UP * 1.55,
                      color=GREY_B, stroke_width=2, buff=0.1,
                      max_tip_length_to_length_ratio=0.2)

        self.play(FadeIn(left), FadeIn(lt), run_time=0.6)
        self.play(GrowArrow(arrow), FadeIn(right), FadeIn(rt), run_time=0.9)

        worse = Text("还是白方块 —— 字形在构造时就转成路径了", font=CN,
                     font_size=20, color=RED_B)
        worse.move_to(UP * 0.55)
        self.play(FadeIn(worse, shift=UP * 0.1), run_time=0.6)

        why1 = Text("set_font 是 Mobject.__getattr__ 兜出来的兼容方法", font=CN,
                    font_size=17, color=GREY_A,
                    t2f={"set_font": MONO, "Mobject.__getattr__": MONO})
        why1.move_to(DOWN * 0.2)
        why2 = Text("内部只是 setattr(self, \"font\", v)，字形不会重建", font=CN,
                    font_size=17, color=GREY_A,
                    t2f={"setattr(self, \"font\", v)": MONO})
        why2.move_to(DOWN * 0.62)
        self.play(FadeIn(why1), run_time=0.5)
        self.play(FadeIn(why2), run_time=0.5)

        fix = Text("字体只能在构造时给；事后要换，重新建一个 Text", font=CN,
                   font_size=20, color=TEAL)
        fix.move_to(DOWN * 1.5)
        self.play(FadeIn(fix), run_time=0.6)

        dep = Text("顺带抛一条 DeprecationWarning，控制台里能看到", font=CN,
                   font_size=17, color=GREY_B,
                   t2f={"DeprecationWarning": MONO})
        dep.move_to(DOWN * 2.35)
        self.play(FadeIn(dep), run_time=0.5)
        self.wait(1.6)

        # 第二幕：MathTex 不收中文
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.7)

        t2 = VGroup(
            Text("MathTex", font=MONO, font_size=32, color=BLUE_B),
            Text(" 根本不吃中文", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        t2.to_edge(UP, buff=0.32)
        self.play(FadeIn(t2, shift=DOWN * 0.2), run_time=0.6)

        cmd = Text('MathTex("中文")', font=MONO, font_size=23, color=YELLOW,
                   t2f={"中文": CN})
        cmd.move_to(UP * 1.85)
        self.play(FadeIn(cmd, shift=RIGHT * 0.1), run_time=0.6)

        errbox = RoundedRectangle(width=10.4, height=1.9, corner_radius=0.12,
                                  fill_color=BLACK, fill_opacity=0.6,
                                  stroke_color=RED_B, stroke_width=1.8)
        errbox.move_to(UP * 0.5)
        e1 = Text("LaTeX Error: Unicode character", font=MONO, font_size=16,
                  color=RED_B)
        e1.move_to(errbox.get_left() + RIGHT * 0.4 + UP * 0.6, aligned_edge=LEFT)
        e2 = Text("ValueError: latex error converting to dvi", font=MONO,
                  font_size=16, color=RED_B)
        e2.move_to(errbox.get_left() + RIGHT * 0.4 + UP * 0.1, aligned_edge=LEFT)
        e3 = Text("中文不在 LaTeX 的字库范围里，dvi 那一步就断了", font=CN,
                  font_size=15, color=GREY_B,
                  t2f={"LaTeX": MONO, "dvi": MONO})
        e3.move_to(errbox.get_left() + RIGHT * 0.4 + DOWN * 0.42, aligned_edge=LEFT)

        self.play(Create(errbox), run_time=0.5)
        self.play(FadeIn(e1), run_time=0.4)
        self.play(FadeIn(e2), run_time=0.4)
        self.play(FadeIn(e3), run_time=0.4)

        rule = Text("公式用 MathTex，中文用 Text，混排用 VGroup 拼", font=CN,
                    font_size=19, color=TEAL,
                    t2f={"MathTex": MONO, "Text": MONO, "VGroup": MONO})
        rule.move_to(DOWN * 1.25)
        self.play(FadeIn(rule, shift=UP * 0.1), run_time=0.6)

        demo = Text('VGroup(Text("速度"), MathTex("v=3"))', font=MONO,
                    font_size=18, color=GREEN,
                    t2f={"速度": CN})
        demo.move_to(DOWN * 1.95)
        self.play(FadeIn(demo), run_time=0.5)
        self.wait(2.4)
