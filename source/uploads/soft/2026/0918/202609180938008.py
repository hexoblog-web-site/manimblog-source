# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> LaTeXTemplateLibrary

from manim import *

# TinyTeX 的精简仓库不含 dsfont.sty；该示例并未用到 dsfont 提供的命令，
# 从 ctex 模板的导言区移除这一行即可继续编译。
_ctex_tpl = TexTemplateLibrary.ctex
for _pkg in ('dsfont', 'calligra', 'wasysym'):
    _ctex_tpl.preamble = _ctex_tpl.preamble.replace('\\usepackage{' + _pkg + '}', '')


class LaTeXTemplateLibrary(Scene):
    def construct(self):
        tex = Tex(r'Hello 你好 \LaTeX',
                  tex_template=_ctex_tpl,
                  font_size=144)
        self.add(tex)
