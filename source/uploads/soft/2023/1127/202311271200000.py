# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self

        print(Code.get_styles_list())
        ## 输出结果
        [
            'default', 'emacs', 'friendly',
            'friendly_grayscale', 'colorful',
            'autumn', 'murphy', 'manni',
            'material', 'monokai', 'perldoc',
            'pastie', 'borland', 'trac', 
            'native', 'fruity',
            'bw', 'vim', 'vs',
            'tango', 'rrt', 'xcode',
            'igor', 'paraiso-light',
            'paraiso-dark', 'lovelace', 
            'algol', 'algol_nu', 'arduino', 
            'rainbow_dash', 'abap', 'solarized-dark',
            'solarized-light', 'sas', 'staroffice',
            'stata', 'stata-light', 'stata-dark',
            'inkpot', 'zenburn', 'gruvbox-dark',
            'gruvbox-light', 'dracula', 'one-dark',
            'lilypond', 'nord', 'nord-darker', 
            'github-dark']
        __auto_mobj = (['default', 'emacs', 'friendly', 'friendly_grayscale', 'colorful', 'autumn', 'murphy', 'manni', 'material', 'monokai', 'perldoc', 'pastie', 'borland', 'trac', 'native', 'fruity', 'bw', 'vim', 'vs', 'tango', 'rrt', 'xcode', 'igor', 'paraiso-light', 'paraiso-dark', 'lovelace', 'algol', 'algol_nu', 'arduino', 'rainbow_dash', 'abap', 'solarized-dark', 'solarized-light', 'sas', 'staroffice', 'stata', 'stata-light', 'stata-dark', 'inkpot', 'zenburn', 'gruvbox-dark', 'gruvbox-light', 'dracula', 'one-dark', 'lilypond', 'nord', 'nord-darker', 'github-dark'])
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.add(Text("Manim 示例 · 代码怎么高亮显示", font="Microsoft YaHei", font_size=48))
        self.wait(1)
