# -*- coding: utf-8 -*-
"""042 场景3：Sector 固定 1/4 圆；与 AnnularSector 对照。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class SectorVsAnnular(Scene):
    """Sector(radius) 是 inner=0、angle=PI/2 的 AnnularSector。"""

    def construct(self):
        title = VGroup(
            Text("扇形 Sector 与环的对照：", font=CN, font_size=28, color=BLUE_B),
            Text("Sector(radius) / AnnularSector", font=MONO,
                 font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.12), run_time=0.6)

        head = VGroup(
            Text("① Sector(radius) 固定 1/4 圆，", font=CN, font_size=17, color=GREY_A),
            Text("angle=PI/2", font=MONO, font_size=15, color=TEAL),
            Text(" 是硬编码的", font=CN, font_size=17, color=GREY_A),
        ).arrange(RIGHT, buff=0.05).move_to(UP * 2.4)
        self.play(FadeIn(head), run_time=0.4)

        sectors = VGroup()
        for r, col, lab in [(0.8, BLUE_B, "radius=0.8"),
                            (1.2, TEAL, "radius=1.2"),
                            (1.6, GREEN_B, "radius=1.6")]:
            sec = Sector(radius=r, color=col)
            t = Text(lab, font=MONO, font_size=13, color=col)
            sectors.add(VGroup(sec, t).arrange(DOWN, buff=0.18))
        sectors.arrange(RIGHT, buff=1.0).move_to(UP * 0.9)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.12) for s in sectors],
                              lag_ratio=0.18), run_time=1.2)

        # 对照：带内半径的 1/4 环形
        comp = VGroup(
            Text("② 想要 1/4 圆环，用 ", font=CN, font_size=16, color=GREY_A),
            Text("AnnularSector(inner_radius=0.5, outer_radius=1.6, angle=PI/2)",
                 font=MONO, font_size=12, color=PURPLE_B),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 0.35)
        ring = AnnularSector(inner_radius=0.5, outer_radius=1.6,
                             angle=PI / 2, color=PURPLE_B, fill_opacity=0.9)
        ring.scale(0.85).move_to(DOWN * 1.9 + LEFT * 0.4)
        self.play(FadeIn(comp), FadeIn(ring), run_time=0.7)

        # 真实构造签名提示：原稿写错的两个点
        sig = VGroup(
            Text("实测签名：", font=CN, font_size=16, color=GREY_A),
            Text("Sector(radius: float = 1, **kwargs)", font=MONO,
                 font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(RIGHT * 3.3 + DOWN * 1.9)
        sig2 = VGroup(
            Text("原稿说只有 inner/outer_radius，", font=CN, font_size=14,
                 color=RED_B),
            Text("错", font=CN, font_size=15, color=RED_B),
        ).arrange(RIGHT, buff=0.04).next_to(sig, DOWN, buff=0.15)
        self.play(FadeIn(sig), FadeIn(sig2), run_time=0.5)

        note = VGroup(
            Text("注意：Sector(radius=2) 时，几何半径变成 2，但实例上的 ", font=CN,
                 font_size=14, color=GREY_A),
            Text("radius", font=MONO, font_size=13, color=YELLOW),
            Text(" 属性仍是 Arc 默认的 1；真正控制半径的是 ", font=CN,
                 font_size=14, color=GREY_A),
            Text("outer_radius", font=MONO, font_size=13, color=TEAL),
            Text("。", font=CN, font_size=14, color=GREY_A),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.05)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.2)
