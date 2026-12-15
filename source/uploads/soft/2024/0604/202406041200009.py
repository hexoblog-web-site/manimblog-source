from manim import *

CN = "STLiti"
MONO = "Consolas"


class SceneLifecycle(Scene):
    """Scene 的四个钩子：setup -> construct -> tear_down -> post_construct。"""

    def construct(self):
        title = Text("Scene 的生命周期", font=CN, font_size=36, color=BLUE_B)
        title.to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.8)

        stages = [
            ("setup()", "准备资源、参数", BLUE),
            ("construct()", "你的动画都写这里", GREEN),
            ("tear_down()", "收尾、清理", ORANGE),
            ("post_construct()", "渲染后处理", PURPLE_B),
        ]

        rows = VGroup()
        for name, desc, col in stages:
            band = RoundedRectangle(
                corner_radius=0.12, width=5.0, height=1.02,
                stroke_color=col, stroke_width=2,
                fill_color=col, fill_opacity=0.05,
            )
            n = Text(name, font=MONO, font_size=25, color=col)
            d = Text(desc, font=CN, font_size=18, color=GREY_B)
            n.move_to(band.get_center() + UP * 0.19)
            d.move_to(band.get_center() + DOWN * 0.25)
            rows.add(VGroup(band, n, d))
        rows.arrange(DOWN, buff=0.22).move_to(LEFT * 3.75 + DOWN * 0.2)

        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.4)
        self.wait(0.3)

        panel = RoundedRectangle(
            corner_radius=0.16, width=5.5, height=4.55,
            stroke_color=GREY_C, stroke_width=2,
            fill_color=WHITE, fill_opacity=0.03,
        ).move_to(RIGHT * 3.55 + DOWN * 0.2)
        self.play(Create(panel), run_time=0.7)

        details = [
            ("def setup(self):", "渲染前只跑一次", "读配置、建固定对象", BLUE),
            ("def construct(self):", "所有 play 都写这里", "主体阶段，逐帧推进", GREEN),
            ("def tear_down(self):", "收尾清理，异常也跑", "别在这里放动画", ORANGE),
            ("def post_construct(self):", "渲染结束后的处理", "默认什么都不做", PURPLE_B),
        ]

        cur = None
        for i, (code, mid, note, col) in enumerate(details):
            band = rows[i][0]
            hl = band.copy().set_stroke(color=YELLOW, width=4).set_fill(YELLOW, 0.1)
            body = VGroup(
                Text(code, font=MONO, font_size=22, color=col),
                Text(mid, font=CN, font_size=24, color=WHITE),
                Text(note, font=CN, font_size=20, color=GREY_B),
            ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(panel.get_center())
            self.play(Create(hl), run_time=0.35)
            if cur is None:
                self.play(FadeIn(body, shift=UP * 0.12), run_time=0.55)
            else:
                self.play(FadeOut(cur, shift=UP * 0.15), FadeIn(body, shift=UP * 0.12), run_time=0.5)
            cur = body
            self.wait(0.85)
            if i < len(details) - 1:
                self.play(FadeOut(hl), run_time=0.3)

        order = VGroup(
            Text("实测打印顺序", font=CN, font_size=21, color=TEAL),
            Text("setup -> construct -> tear_down -> post_construct",
                 font=MONO, font_size=20, color=TEAL),
        ).arrange(DOWN, buff=0.14)
        order.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(order, shift=UP * 0.15), run_time=0.7)
        self.wait(2.4)
