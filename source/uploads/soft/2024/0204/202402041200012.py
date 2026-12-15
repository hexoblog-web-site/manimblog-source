from manim import *

CN = "STLiti"
MONO = "Consolas"


class AddToBackZOrder(Scene):
    """0.22.1 实跑：submobjects 顺序与 z_index 共同决定绘制层级（谁在上面）。"""

    def construct(self):
        title = VGroup(
            Text("层级：", font=CN, font_size=31, color=BLUE_B),
            Text("add_to_back / set_z_index", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.18).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        sq = Square(side_length=2.6, fill_color=BLUE, fill_opacity=0.85,
                    stroke_width=2, color=BLUE_B).shift(LEFT * 1.1)
        ci = Circle(radius=1.3, fill_color=GOLD, fill_opacity=0.85,
                    stroke_width=2, color=GOLD).shift(RIGHT * 1.1)
        self.play(FadeIn(sq, ci), run_time=0.6)

        cap = VGroup(
            Text("后加入的金色圆", font=CN, font_size=15, color=GOLD),
            Text(" 盖在 ", font=CN, font_size=15, color=GREY_B),
            Text("蓝色方块", font=CN, font_size=15, color=BLUE_B),
            Text(" 之上", font=CN, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.5)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(0.7)

        # 把蓝色方块挪到场景列表末尾 -> 蓝方块变上层
        self.remove(sq)
        self.add(sq)
        cap2 = VGroup(
            Text("remove + add 重新排到末尾", font=CN, font_size=14, color=BLUE_B),
            Text(" → 蓝色方块变上层", font=CN, font_size=14, color=BLUE_B),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.5)
        self.play(Transform(cap, cap2), run_time=0.4)
        self.wait(0.8)

        # set_z_index：金色圆 z=-1 沉到底层
        self.play(ci.animate.set_z_index(-1), run_time=0.6)
        cap3 = VGroup(
            Text("set_z_index(-1) → 金色圆", font=CN, font_size=14, color=GOLD),
            Text(" 沉到底层", font=CN, font_size=14, color=GOLD),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.5)
        self.play(Transform(cap, cap3), run_time=0.4)

        note = VGroup(
            Text("实测：默认 z=0；", font=CN, font_size=14, color=GREY_B),
            Text("add_to_back", font=MONO, font_size=14, color=TEAL),
            Text(" 插到 submobjects 最前 = 底层；", font=CN, font_size=14, color=GREY_B),
            Text("z 小者先画", font=CN, font_size=14, color=TEAL),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.15)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(1.4)
