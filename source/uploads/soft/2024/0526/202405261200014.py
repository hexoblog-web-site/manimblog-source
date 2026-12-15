from manim import *

CN = "STLiti"
MONO = "Consolas"


class VectorCoordinateLabel(Scene):
    """Vector 起点恒为原点；coordinate_label 自动定位且默认取整。"""

    def construct(self):
        title = Text("向量的坐标标签", font=CN, font_size=34, color=BLUE_B)
        title.to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 左：坐标系 + 向量
        ox, oy = -4.15, -1.55
        origin = np.array([ox, oy, 0])
        xa = Line(origin + LEFT * 0.9, origin + RIGHT * 3.5, color=GREY_B, stroke_width=2)
        ya = Line(origin + DOWN * 0.9, origin + UP * 3.6, color=GREY_B, stroke_width=2)
        ox_lab = Text("O", font=MONO, font_size=18, color=GREY_B)
        ox_lab.next_to(origin, DOWN + LEFT, buff=0.12)

        v = Vector([2.0, 3.0], color=BLUE_B)
        v.shift(origin)
        self.play(Create(xa), Create(ya), FadeIn(ox_lab), run_time=0.7)
        self.play(GrowArrow(v), run_time=1.0)

        lbl = Vector([2.0, 3.0]).coordinate_label(color=BLUE_B)
        lbl.shift(origin)
        self.play(FadeIn(lbl, shift=RIGHT * 0.15), run_time=0.7)

        hint = Text("标签自己躲到箭头外侧", font=CN, font_size=19, color=TEAL)
        hint.next_to(VGroup(xa, ya, v, lbl), DOWN, buff=0.35)
        self.play(FadeIn(hint), run_time=0.5)
        self.wait(0.8)

        # 右：integer_labels 对比
        self.play(FadeOut(hint), run_time=0.3)
        right_title = Text("默认 integer_labels=True", font=CN, font_size=22, color=ORANGE)
        right_title.move_to(RIGHT * 3.7 + UP * 2.4)
        self.play(FadeIn(right_title), run_time=0.5)

        l1 = Vector([1.5, -2.25]).coordinate_label(color=RED_B).scale(0.78)
        l1.move_to(RIGHT * 3.7 + UP * 1.25)
        t1 = Text("默认：1.5 变成 2，-2.25 变成 -2", font=CN, font_size=18, color=RED_B)
        t1.next_to(l1, DOWN, buff=0.3)

        l2 = Vector([1.5, -2.25]).coordinate_label(integer_labels=False, color=GREEN).scale(0.78)
        l2.move_to(RIGHT * 3.7 + DOWN * 1.0)
        t2 = Text("integer_labels=False：保留小数", font=CN, font_size=18, color=GREEN)
        t2.next_to(l2, DOWN, buff=0.3)

        self.play(FadeIn(l1, shift=UP * 0.1), run_time=0.6)
        self.play(FadeIn(t1), run_time=0.5)
        self.play(FadeIn(l2, shift=UP * 0.1), run_time=0.6)
        self.play(FadeIn(t2), run_time=0.5)

        tip = Text("Vector 的 buff 默认 0，起点真的落在原点", font=CN, font_size=19, color=YELLOW)
        tip.to_edge(DOWN, buff=0.4)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
