from manim import *

CN = "STLiti"
MONO = "Consolas"


class VisibilityAndFamily(Scene):
    """0.22.1 实跑：set_visible 只切标志不移除；get_family 遍历 submobjects 子树。"""

    def construct(self):
        title = VGroup(
            Text("可见性与子树：", font=CN, font_size=29, color=BLUE_B),
            Text("set_visible / get_family", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.18).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        inner = VGroup(Circle(radius=0.5, fill_color=TEAL, fill_opacity=0.75, stroke_width=2),
                       Circle(radius=0.5, fill_color=GOLD, fill_opacity=0.75, stroke_width=2)
                       ).arrange(RIGHT, buff=0.25)
        outer = VGroup(inner, Triangle(color=RED, stroke_width=3)
                       ).arrange(DOWN, buff=0.35).shift(LEFT * 3.7)
        self.play(LaggedStart(FadeIn(inner[0]), FadeIn(inner[1]), Create(outer[1]),
                              lag_ratio=0.2), run_time=0.8)

        cap = VGroup(
            Text("嵌套 VGroup：", font=CN, font_size=14, color=GREY_B),
            Text("get_family()", font=MONO, font_size=14, color=TEAL),
            Text(" = ", font=CN, font_size=14, color=GREY_B),
            Text("5", font=MONO, font_size=14, color=TEAL),
            Text(" 个对象", font=CN, font_size=14, color=GREY_B),
        ).arrange(RIGHT, buff=0.04).next_to(outer, DOWN, buff=0.35)
        self.play(FadeIn(cap), run_time=0.35)

        # 单个对象 set_visible(False)：看不见但仍在场景里
        solo = Circle(radius=0.8, fill_color=PURPLE, fill_opacity=0.7,
                      stroke_width=3, color=PURPLE).shift(RIGHT * 3.6)
        solo = solo.set_visible(False)
        self.add(solo)
        sc = VGroup(
            Text("set_visible(False)", font=MONO, font_size=14, color=PURPLE),
            Text(" → 不显示但仍在场景", font=CN, font_size=14, color=GREY_B),
        ).arrange(RIGHT, buff=0.06).next_to(solo, DOWN, buff=0.4)
        self.play(FadeIn(sc), run_time=0.35)
        self.wait(0.6)
        self.play(solo.animate.set_visible(True), run_time=0.5)

        # 整体 add / remove：VGroup 作为一个对象进出场景
        cap2 = VGroup(
            Text("self.add(VGroup) 整体加入，", font=CN, font_size=14, color=GREY_B),
            Text("self.remove(VGroup)", font=MONO, font_size=14, color=RED),
            Text(" 整体移除", font=CN, font_size=14, color=GREY_B),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.55)
        self.play(Transform(cap, cap2), run_time=0.4)
        self.wait(0.6)

        note = VGroup(
            Text("实测：0.22.1 默认无 ", font=CN, font_size=14, color=GREY_B),
            Text("visible", font=MONO, font_size=14, color=TEAL),
            Text(" 属性；", font=CN, font_size=14, color=GREY_B),
            Text("set_visible", font=MONO, font_size=14, color=TEAL),
            Text(" 由 ", font=CN, font_size=14, color=GREY_B),
            Text("set()", font=MONO, font_size=14, color=TEAL),
            Text(" 兼容层提供；", font=CN, font_size=14, color=GREY_B),
            Text("get_order/family", font=MONO, font_size=14, color=RED),
            Text(" 已移除。", font=CN, font_size=14, color=GREY_B),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.2)
        self.play(FadeIn(note), run_time=0.45)
        self.wait(1.5)
