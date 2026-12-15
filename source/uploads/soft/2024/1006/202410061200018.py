# -*- coding: utf-8 -*-
"""模板占位符与多场景限制：get_dir 解析占位符，-o 只能用于单个场景。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class TemplateAndMultiScene(Scene):
    def construct(self):
        title = cn("模板占位符与多场景限制", 26).to_edge(UP, buff=0.3)
        self.play(Write(title), run_time=0.6)
        tpl = mono("video_dir = {media_dir}/videos/{module_name}/{quality}",
                   18, BLUE_B)
        tpl.next_to(title, DOWN, buff=0.4)
        self.play(FadeIn(tpl), run_time=0.5)
        resolved = mono("get_dir('video_dir', module_name='demo')",
                        18, YELLOW)
        resolved.next_to(tpl, DOWN, buff=0.35)
        self.play(FadeIn(resolved), run_time=0.5)
        out = mono("-> media/videos/demo/1080p60", 18, GREEN_B)
        out.next_to(resolved, DOWN, buff=0.35)
        self.play(FadeIn(out), run_time=0.5)
        c0 = cap("output_file = 'sub/dir/demo' -> nested folders",
                 "-o 里写路径，会在画质目录下建子目录", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        err = mono("ValueError: --output_file needs one scene", 19, RED_B)
        err.next_to(out, DOWN, buff=0.6)
        self.play(FadeIn(err), run_time=0.5)
        c1 = cap("-o with -a or multiple scenes is rejected",
                 "多场景要各自单独渲染，不能一次 -o 全包", RED_B)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.0)
