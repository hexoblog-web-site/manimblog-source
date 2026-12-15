# -*- coding: utf-8 -*-
"""--format 才决定产物类型：png 进 images 目录，gif/mp4 进 videos 目录。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class FormatDecidesType(Scene):
    def construct(self):
        title = cn("--format 才决定产物类型", 26).to_edge(UP, buff=0.3)
        self.play(Write(title), run_time=0.6)
        fmt = mono("OutputFormat: none auto mp4 webm mov gif png png-sequence",
                   16, BLUE_B)
        fmt.next_to(title, DOWN, buff=0.4)
        self.play(FadeIn(fmt), run_time=0.5)
        header = VGroup(mono("command", 18, BLUE_B),
                        mono("output file", 18, GREEN_B)).arrange(
                            RIGHT, buff=2.6).next_to(fmt, DOWN, buff=0.45)
        self.play(FadeIn(header), run_time=0.4)
        rows = [
            ("-o demo --format=png", "images/demo/demo.png"),
            ("-o demo --format=gif", "videos/demo/1080p60/demo.gif"),
            ("-o demo --format=mp4", "videos/demo/1080p60/demo.mp4"),
        ]
        for k, (a, b) in enumerate(rows):
            pair = VGroup(mono(a, 17, YELLOW),
                          mono(b, 17, GREEN_B)).arrange(RIGHT, buff=2.6)
            pair.next_to(header, DOWN, buff=0.4 + k * 0.6)
            self.play(FadeIn(pair, shift=RIGHT * 0.1), run_time=0.4)
        c0 = cap("artifact_extension = f'.{format.value}'",
                 "format 决定后缀；png/png-sequence 后缀固定为 .png")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("png -> images_dir, gif/mp4 -> video_dir",
                 "png 落到 images 目录，gif 与 mp4 落到 videos 目录", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.2)
