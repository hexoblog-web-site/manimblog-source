from manim import *

CN = "STLiti"
MONO = "Consolas"


class ShiftVsAnimate(Scene):
    """shift() 瞬间改坐标；animate.shift() 才是动画。"""

    def construct(self):
        title = Text("改坐标不等于做动画", font=CN, font_size=34, color=RED)
        title.to_edge(UP, buff=0.5)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.8)

        top = DashedLine(LEFT * 5.2, RIGHT * 2.4, color=GREY_B, stroke_width=2.5).shift(UP * 1.5)
        bot = DashedLine(LEFT * 5.2, RIGHT * 2.4, color=GREY_B, stroke_width=2.5).shift(DOWN * 0.95)

        lt = Text("square.shift(RIGHT * 4)", font=MONO, font_size=24, color=RED)
        lb = Text("self.play(sq.animate.shift(RIGHT * 4))", font=MONO, font_size=24, color=GREEN)
        lt.next_to(top, UP, buff=0.48)
        lb.next_to(bot, UP, buff=0.48)
        self.play(Create(top), Create(bot), FadeIn(lt), FadeIn(lb), run_time=0.9)
        self.wait(0.3)

        a = Square(side_length=0.62, color=RED, fill_opacity=0.3).move_to(
            top.get_left() + RIGHT * 0.5)
        b = Square(side_length=0.62, color=GREEN, fill_opacity=0.3).move_to(
            bot.get_left() + RIGHT * 0.5)
        self.play(FadeIn(a), FadeIn(b), run_time=0.5)
        self.wait(0.6)

        ta = Text("time +0.000", font=MONO, font_size=22, color=RED)
        ta.move_to(RIGHT * 4.2 + UP * 1.5, aligned_edge=LEFT)
        tb = Text("time +1.000", font=MONO, font_size=22, color=GREEN)
        tb.move_to(RIGHT * 4.2 + DOWN * 0.95, aligned_edge=LEFT)

        a.shift(RIGHT * 6.6)  # 没有 play，不占时间
        self.wait(0.9)
        self.play(FadeIn(ta, shift=LEFT * 0.15), run_time=0.5)
        self.wait(0.7)

        self.play(b.animate.shift(RIGHT * 6.6), run_time=2.2)
        self.play(FadeIn(tb, shift=LEFT * 0.15), run_time=0.5)

        warn = Text("没有动画，下一帧直接跳过去，观众看到的是闪现", font=CN, font_size=21, color=ORANGE)
        warn.move_to(DOWN * 2.85)
        self.play(FadeIn(warn, shift=UP * 0.15), run_time=0.7)
        self.wait(2.2)
