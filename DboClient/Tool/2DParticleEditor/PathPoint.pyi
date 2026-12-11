# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/PathPoint.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/PathPoint.h` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _PATHPOINT_H_  (preprocessor? i barely know her)
_PATHPOINT_H_ = True

# 패스 포인트의 Size
dPATH_POINT_WIDTH = 15
dPATH_POINT_HEIGHT = 15

dPATH_POINT_STB_WIDTH = 20
dPATH_POINT_STB_HEIGHT = 20

dPATH_POINT_FONT_SIZE = 90

dPATH_POINT_TOOLTIP_SIZE = 128

# pragma once: Python only imports a module once, so this is now a feature

from gui_precomp import *  # noqa: F403 (it is fine)
from guicore_precomp import *  # noqa: F403 (it is fine)
from position import *  # noqa: F403 (it is fine)


class CPathPoint:
    # public:  (we are all consenting adults here)
    class ePOINT_STATE(IntEnum):
        STATE_NORMAL = auto()
        STATE_FOCUS = auto()
        STATE_DOWN = auto()

        STATE_NUMS = auto()
        INVALID_STATE = 0xFF

    def __init__(self): ...
    def __init__(self, nX, nY): ...
    def __init__(self, pos): ...
    def __del__(self): ...


    def Create(self, nX, nY) -> None: ...
    def Destroy(self) -> None: ...

    def SetColor(self, uRed, uGreen, uBlue) -> None: ...
    def SetAlpha(self, uAlpha) -> None: ...
    def SetPosition(self, pos) -> None: ...
    def SetNumber(self, nNumber) -> None: ...
    def SetState(self, byState) -> None: ...
    def SetTime(self, fTime) -> None: ...

    def UpdateToolTip(self, bShow=True) -> None: ...

    def ClearNumber(self) -> None: ...

    def GetPosition(self) -> "CPos": ...
    def GetTime(self) -> "float": ...

    def OnMouseEnter(self, pComponent) -> None: ...
    def OnMouseLeave(self, pComponent) -> None: ...
    def OnMouseUp(self, key) -> None: ...
    def OnMouseDown(self, key) -> None: ...
    def OnMouseMove(self, nFlags, nX, nY) -> None: ...


    # protected:  (we are all consenting adults here)
    self.m_Pos: "CPos" = None  #/< 현재 점의 위치
    self.m_fTime: "float" = None
    self.m_nIndex: "int" = None

    self.m_pPanPoint: "gui.CPanel" = None  #/< 점을 표현할 Panel
    self.m_pStbNum: "gui.CStaticBox" = None

    self.m_slotMouseEnter: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None

    self.m_byState: "char" = None

    self.m_atcToolTip = [None] * dPATH_POINT_TOOLTIP_SIZE  # was TCHAR[dPATH_POINT_TOOLTIP_SIZE]

# #endif
