# -*- coding: utf-8 -*-
"""-o 改文件名：只替换茎，目录结构由模板占位符决定。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class OutputFileRename(Scene):
    def construct(self):
        title = cn("-o 改文件名：目录结构不变", 26).to_edge(UP, buff=0.3)
        self.play(Write(title), run_time=0.6)
        cmd = mono("manim -qh demo.py MyScene -o demo", 22, GREEN_B)
        cmd.next_to(title, DOWN, buff=0.45)
        self.play(FadeIn(cmd), run_time=0.5)
        before = VGroup(*[
            mono(t, 18, BLUE_B) for t in [
                "media/videos/demo/1080p60/", "|-- MyScene.mp4",
            ]]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        after = VGroup(*[
            mono(t, 18, GREEN_B) for t in [
                "media/videos/demo/1080p60/", "|-- demo.mp4",
            ]]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        before.shift(LEFT * 3.4 + DOWN * 0.5)
        after.shift(RIGHT * 3.4 + DOWN * 0.5)
        lbl0 = cn("默认", 18, BLUE_B).next_to(before, UP, buff=0.3)
        lbl1 = cn("加 -o demo", 18, GREEN_B).next_to(after, UP, buff=0.3)
        self.play(FadeIn(before), FadeIn(lbl0), run_time=0.6)
        self.play(FadeIn(after), FadeIn(lbl1), run_time=0.6)
        c0 = cap("output_name = requested or Path(scene_name)",
                 "-o 只换文件名茎，目录仍由模板拼出")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.0)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("-o sub/dir/demo -> .../sub/dir/demo.mp4",
                 "带路径的 -o 会在画质目录下再建子目录", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.0)
