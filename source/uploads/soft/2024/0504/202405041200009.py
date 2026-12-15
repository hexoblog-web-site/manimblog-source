from manim import *

CN = "STLiti"
MONO = "Consolas"


class MixedScript(Scene):
    """一个 Text 只有一个 font，中英混排时英文也跟着中文字体走。"""

    def construct(self):
        title = VGroup(
            Text("混排：", font=CN, font_size=30, color=BLUE_B),
            Text("一个 Text 只认一个 font", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.04)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        t1 = Text("速度 v = 3 m/s", font=CN, font_size=42, color=WHITE)
        t1.move_to(UP * 1.15)
        l1 = Text("font=STLiti：数字和字母也是隶书", font=CN, font_size=18, color=GREY_A)
        l1.next_to(t1, DOWN, buff=0.22)
        self.play(FadeIn(t1, shift=UP * 0.1), FadeIn(l1), run_time=0.8)
        self.wait(0.5)

        t2 = Text("速度 v = 3 m/s", font=CN, font_size=42, color=WHITE,
                  t2f={"v": MONO, "=": MONO, "3": MONO, "m": MONO, "/": MONO,
                       "s": MONO})
        t2.move_to(DOWN * 0.15)
        l2 = Text("t2f 逐字换字体：字母数字走 Consolas", font=CN, font_size=18, color=TEAL)
        l2.next_to(t2, DOWN, buff=0.22)
        self.play(FadeIn(t2, shift=UP * 0.1), FadeIn(l2), run_time=0.8)

        mk = MarkupText(
            '<span font_family="%s">速度</span> <span font_family="%s">v = 3 m/s</span>'
            % (CN, MONO),
            font_size=42,
        )
        mk.move_to(DOWN * 1.5)
        l3 = Text("或者用 MarkupText 的 span", font=CN, font_size=18, color=PURPLE)
        l3.next_to(mk, DOWN, buff=0.22)
        self.play(FadeIn(mk, shift=UP * 0.1), FadeIn(l3), run_time=0.8)

        note = Text("中文字体里的拉丁字形通常很难看，英文多就拆开写", font=CN,
                    font_size=18, color=YELLOW)
        note.to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
