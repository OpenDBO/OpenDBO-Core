# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_line_renderer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_line_renderer.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: gui_line_renderer.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 11. 10
# Abstract		:
#
# Desc          :
# Make it for use by tools. If you want to use it for client, you have to seriously consider and work on it.
# It is very slow if you use it as it is now ...

# #ifndef __GUI_LINE_RENDERER_H__  (preprocessor? i barely know her)
__GUI_LINE_RENDERER_H__ = True

START_GUI

GUI_UV_START = 0.01
GUI_UV_END = 0.99

@dataclass  # was a struct
class SLineItem:
    self.x: "float" = None
    self.y: "float" = None

    def __init__(self):
        x = 0
        y = 0

#
# \brief 이어지는 선을 그릴 수 있다.
class CGuiLine:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Particle Editor 툴 용
    def SetLine(self, pLineItem, nItemNum) -> "VOID": ...
    def SetLine(self, fPosX1, fPosY1, fPosX2, fPosY2) -> "VOID": ...
    def SetLineAt(self, uiIndex, fPosX, fPosY) -> "VOID": ...

    def SetColor(self, color) -> "VOID": ...
    def SetAlpha(self, byAlpha) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def Render(self, arg1) -> "VOID": ...

    def SetLineMove(self, fX, fY) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_p2dVertices: "RwIm2DVertex" = None
    self.m_nVerticesNum: "int" = None

END_GUI

# #endif
