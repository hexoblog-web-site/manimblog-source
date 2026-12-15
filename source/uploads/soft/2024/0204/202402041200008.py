from manim import *

CN = "STLiti"
MONO = "Consolas"


class AddRemoveBasics(Scene):
    """0.22.1 实跑：self.add 立即入场景（不产生动画），self.remove 立即移出。"""

    def construct(self):
        title = VGroup(
            Text("显隐基础：", font=CN, font_size=31, color=BLUE_B),
            Text("self.add() / self.remove()", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.18).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        circle = Circle(radius=1.0, fill_color=TEAL, fill_opacity=0.55,
                        stroke_width=4, color=TEAL)
        hint = VGroup(
            Text("Circle() 建好后在原点，", font=CN, font_size=15, color=GREY_B),
            Text("尚未进入场景", font=CN, font_size=15, color=GOLD),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.6)
        self.play(FadeIn(hint), run_time=0.4)

        # 原稿核心：self.add 立刻显示，无动画
        self.add(circle)
        s1 = VGroup(
            Text("self.add(circle) → 立即显示", font=CN, font_size=16, color=TEAL),
        ).move_to(DOWN * 2.6)
        self.play(Transform(hint, s1), run_time=0.4)
        self.wait(0.8)

        # self.remove 立刻拿走
        self.remove(circle)
        s2 = VGroup(
            Text("self.remove(circle) → 立即消失", font=CN, font_size=16, color=RED),
        ).move_to(DOWN * 2.6)
        self.play(Transform(hint, s2), run_time=0.4)
        self.wait(0.8)

        # add/remove 返回自身，可链式
        g = VGroup(Circle(radius=0.35, color=BLUE_B).shift(LEFT * 1.2),
                   Square(side_length=0.7, color=GOLD))
        g.add(Circle(radius=0.35, color=RED).shift(RIGHT * 1.2))
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in g], lag_ratio=0.15),
                  run_time=0.6)
        chain = VGroup(
            Text("实测：add / remove 返回 ", font=CN, font_size=14, color=GREY_B),
            Text("self", font=MONO, font_size=14, color=TEAL),
            Text("，可链式调用；", font=CN, font_size=14, color=GREY_B),
            Text("Scene.add", font=MONO, font_size=14, color=TEAL),
            Text(" 只改 ", font=CN, font_size=14, color=GREY_B),
            Text("scene.mobjects", font=MONO, font_size=14, color=TEAL),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.15)
        self.play(FadeIn(chain), run_time=0.4)
        self.wait(1.5)
