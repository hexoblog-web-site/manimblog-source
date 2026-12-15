from manim import *

CN = "STLiti"
MONO = "Consolas"


class SharedTracker(Scene):
    """共享 tracker：一个 ValueTracker 经 4 个 add_updater 同时驱动动线、角弧、θ 标记和实时读数。"""

    def construct(self):
        title = VGroup(
            Text("共享 tracker：", font=CN, font_size=28, color=BLUE_B),
            Text("一个值驱动四个对象", font=CN, font_size=24, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        center = LEFT
        t = ValueTracker(110)
        line1 = Line(LEFT, RIGHT, color=GREY_B)
        ref = Line(LEFT, RIGHT, color=RED_B)
        moving = ref.copy()
        moving.rotate(t.get_value() * DEGREES, about_point=center)
        arc = Angle(line1, moving, radius=0.55, other_angle=False, color=GOLD)
        theta = MathTex(r"\theta", color=GOLD).move_to(
            Angle(line1, moving, radius=0.55 + 3 * SMALL_BUFF, other_angle=False).point_from_proportion(0.5)
        )

        cache = {"val": None}

        def readout(val):
            # 只在读数变化时重建文本：几何仍需每帧跟随，文本不必每帧重建（见「常见坑」）。
            return VGroup(
                Text("角度读数：", font=CN, font_size=22, color=RED_B),
                Text(str(val) + "°", font=MONO, font_size=26, color=RED_B),
            ).arrange(RIGHT, buff=0.1).shift(UP * 2.3)

        def readout_update(m):
            val = int(round(t.get_value() / 10) * 10)
            if val == cache["val"]:
                return
            cache["val"] = val
            m.become(readout(val))

        value_text = readout(int(round(t.get_value() / 10) * 10))
        self.play(FadeIn(VGroup(line1, moving, arc, theta, value_text)), run_time=0.8)

        # 一个数值源 -> 四处 updater。become 每帧重建形体，move_to 每帧挪位置。
        moving.add_updater(
            lambda m: m.become(ref.copy()).rotate(t.get_value() * DEGREES, about_point=center)
        )
        arc.add_updater(
            lambda m: m.become(Angle(line1, moving, radius=0.55, other_angle=False, color=GOLD))
        )
        theta.add_updater(
            lambda m: m.move_to(
                Angle(line1, moving, radius=0.55 + 3 * SMALL_BUFF, other_angle=False).point_from_proportion(0.5)
            )
        )
        value_text.add_updater(readout_update)

        self.play(t.animate.set_value(90), run_time=2.0)
        self.play(t.animate.increment_value(50), run_time=2.5)
        self.play(t.animate.set_value(40), run_time=1.6)
        self.wait(0.6)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("set_value", font=MONO, font_size=14, color=YELLOW),
            Text(" 只改数值，四个对象每帧自动跟随；", font=CN, font_size=15, color=YELLOW),
            Text("clear_updaters()", font=MONO, font_size=13, color=YELLOW),
            Text(" 可解除跟随。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
