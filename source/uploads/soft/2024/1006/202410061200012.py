# -*- coding: utf-8 -*-
"""扩展名陷阱：-o 里写 .png/.gif 不会改变产物类型，末尾仍被加 .mp4。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ExtensionTrap(Scene):
    def construct(self):
        title = cn("扩展名陷阱：-o demo.png 仍是视频", 26).to_edge(
            UP, buff=0.3)
        self.play(Write(title), run_time=0.6)
        header = VGroup(mono("-o value", 19, BLUE_B),
                        mono("actual file", 19, GREEN_B)).arrange(
                            RIGHT, buff=2.2).next_to(title, DOWN, buff=0.5)
        self.play(FadeIn(header), run_time=0.4)
        rows = [("-o demo", "demo.mp4"),
                ("-o demo.png", "demo.png.mp4"),
                ("-o demo.gif", "demo.gif.mp4")]
        for k, (a, b) in enumerate(rows):
            pair = VGroup(mono(a, 19, YELLOW),
                          mono(b, 19, GREEN_B)).arrange(RIGHT, buff=2.2)
            pair.next_to(header, DOWN, buff=0.45 + k * 0.62)
            self.play(FadeIn(pair, shift=RIGHT * 0.1), run_time=0.4)
        c0 = cap("return path.with_suffix(path.suffix + extension)",
                 ".png 被当成茎的一部分，后面再追加 .mp4")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("format = 'auto' -> artifact_extension = '.mp4'",
                 "产物类型由 --format 决定，不由 -o 的扩展名决定", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.2)
