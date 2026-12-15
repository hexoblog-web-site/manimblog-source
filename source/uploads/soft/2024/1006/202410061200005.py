# -*- coding: utf-8 -*-
"""默认输出名：output_file 为空时，文件名取场景类名，目录由模板拼出。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class DefaultOutputName(Scene):
    def construct(self):
        title = cn("默认命名：文件名 = 场景类名", 26).to_edge(UP, buff=0.3)
        self.play(Write(title), run_time=0.6)
        cfg = mono("config.output_file = ''   config.format = 'auto'",
                   20, TEAL_C)
        cfg.next_to(title, DOWN, buff=0.4)
        self.play(FadeIn(cfg), run_time=0.5)
        cmd = mono("manim -qh demo.py MyScene", 22, YELLOW)
        cmd.next_to(cfg, DOWN, buff=0.5)
        self.play(FadeIn(cmd), run_time=0.5)
        tree = VGroup(*[
            mono(t, 18, c) for t, c in [
                ("media/videos/demo/1080p60/", BLUE_B),
                ("|-- MyScene.mp4", GREEN_B),
                ("`-- OtherScene.mp4", GREEN_B),
            ]]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        tree.next_to(cmd, DOWN, buff=0.5)
        self.play(FadeIn(tree, shift=UP * 0.15), run_time=0.8)
        c0 = cap("output_stem = Path(scene_name).stem",
                 "没有 -o 时，输出茎就是场景类名")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.0)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("video_dir = {media_dir}/videos/{module_name}/{quality}",
                 "两个场景各自渲染，产物按类名分开不冲突", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.0)
