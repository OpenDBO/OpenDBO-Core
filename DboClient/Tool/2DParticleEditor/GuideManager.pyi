# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/GuideManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/GuideManager.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUIDE_MANAGER_H__  (preprocessor? i barely know her)
__GUIDE_MANAGER_H__ = True

# Pre-Compile
from gui_precomp import *  # noqa: F403 (it is fine)
from guicore_precomp import *  # noqa: F403 (it is fine)

from gui_line_renderer import *  # noqa: F403 (it is fine)

# pragma once: Python only imports a module once, so this is now a feature

#
# \brief TOOL상의 Guide Line을 그리기 위한 매니저 클래스
class CGuideManager:
    # public:  (we are all consenting adults here)
    class eCENTER_LINE(IntEnum):
        eCENTER_LINE_HORIZONTAL = auto()  #/< 가로
        eCENTER_LINE_VERTICAL = auto()  #/< 세로

        eCENTER_LINE_NUMS = auto()  #/< 가이드라인 갯수

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self, arg1) -> "CGuideManager":
        instance: "CGuideManager" = None
        return &instance

    # Guide Line ( 중앙선 )
    def SetCenter(self, fX, fY) -> "VOID": ...

    def SetBox(self, fX, fY, fWidth, fHeight) -> "VOID": ...
    def ShowBox(self, bShow) -> "VOID": ...

    def Render(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_lineCenter = [None] * eCENTER_LINE_NUMS  # was gui.CGuiLine[eCENTER_LINE_NUMS]  #/< 화면의 중앙선 ( + 표시 )

    self.m_fCenterX: "float" = None
    self.m_fCenterY: "float" = None

    self.m_lineBox: "gui.CGuiLine" = None  #/< Emitter가 Box Type일 경우 렌더링 해주는 인터페이스
    self.m_bLineBox: "BOOL" = None

    self.m_fBoxPosX: "float" = None
    self.m_fBoxPosY: "float" = None
    self.m_fBoxWidth: "float" = None
    self.m_fBoxHeight: "float" = None

def GetGuideManager() -> "CGuideManager":
    return CGuideManager.GetInstance()

# #endif
