from manim import *

CN = "STLiti"
MONO = "Consolas"


class BecomeRebuild(Scene):
    """become 每帧重建：左边只改属性，右边每帧 become 重建几何；实测对象身份不变、宽度随值变。"""

    def construct(self):
        title = VGroup(
            Text("每帧重建：", font=CN, font_size=28, color=BLUE_B),
            Text("become()", font=MONO, font_size=22, color=BLUE_B),
            Text(" 是怎么工作的", font=CN, font_size=26, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        t = ValueTracker(0.15)

        left_label = VGroup(
            Text("只改属性：", font=CN, font_size=22, color=TEAL),
            Text("move_to", font=MONO, font_size=18, color=TEAL),
        ).arrange(RIGHT, buff=0.12).move_to([-3.4, 1.9, 0])
        right_label = VGroup(
            Text("每帧重建：", font=CN, font_size=22, color=GOLD),
            Text("become(Circle)", font=MONO, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.12).move_to([3.3, 1.9, 0])
        self.play(FadeIn(VGroup(left_label, right_label)), run_time=0.6)

        # 左：只改半径属性
        left = Circle(radius=t.get_value(), color=TEAL, fill_opacity=0.35).move_to([-3.4, 0, 0])

        def left_update(m):
            m.set_width(2 * t.get_value())
            m.move_to([-3.4, 0, 0])

        left.add_updater(left_update)

        # 右：每帧用 become 重建一个圆，位置也由 become 带入
        right = Dot(color=GOLD).move_to([3.3, 0, 0])

        def right_update(m):
            m.become(
                Circle(radius=t.get_value(), color=GOLD, fill_opacity=0.35).move_to([3.3, 0, 0])
            )

        right.add_updater(right_update, call_updater=True)
        self.add(left, right)

        width_label = VGroup(
            Text("宽度：", font=CN, font_size=20, color=WHITE),
            Text("0.30", font=MONO, font_size=22, color=WHITE),
        ).arrange(RIGHT, buff=0.1).move_to([0, -2.0, 0])

        cache = {"val": None}

        def width_update(m):
            # 只在数值变化时重建 Text，避免每帧产生 SVG 临时文件。
            val = round(2 * t.get_value() * 5) / 5
            if val == cache["val"]:
                return
            cache["val"] = val
            m.become(
                VGroup(
                    Text("宽度：", font=CN, font_size=20, color=WHITE),
                    Text("%.1f" % val, font=MONO, font_size=22, color=WHITE),
                ).arrange(RIGHT, buff=0.1).move_to([0, -2.0, 0])
            )

        width_label.add_updater(width_update)
        self.add(width_label)

        self.play(t.animate.set_value(0.75), run_time=2.2)
        self.play(t.animate.set_value(0.3), run_time=1.6)
        self.wait(0.5)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("become", font=MONO, font_size=14, color=YELLOW),
            Text(" 原地替换 ", font=CN, font_size=15, color=YELLOW),
            Text("points", font=MONO, font_size=14, color=YELLOW),
            Text("，身份不变但每帧重建有开销。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
