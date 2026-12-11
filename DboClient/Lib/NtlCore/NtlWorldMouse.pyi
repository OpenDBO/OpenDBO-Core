# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlWorldMouse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlWorldMouse.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Mouse.h: interface for the CMouse class.
#
#////////////////////////////////////////////////////////////////////

# #if !defined(AFX_MOUSE_H__4B564F2A_0663_404A_A624_EB4676519664__INCLUDED_)  (preprocessor? i barely know her)
AFX_MOUSE_H__4B564F2A_0663_404A_A624_EB4676519664__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000


import winsock2  # surely this is on PyPI
import windows  # surely this is on PyPI


class MOUSE_BEHAVIOR(IntEnum):
    MB_LBDN = 0
    MB_MBDN = auto()
    MB_RBDN = auto()
    MB_MOVE = auto()
    MB_LBDC = auto()
    MB_NUM = auto()
    MB_DEFAULT = auto()

@dataclass  # was a struct
class MOUSE_VARIATION:
    int XOld, YOld, XNew, YNew, XMove, YMove

class CNtlWorldMouse:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_Behavior = [None] * MB_NUM  # was bool[MB_NUM]
    self.m_WheelMovement: "float" = None
    bool m_LBOneClick, m_LBUpClicked
    bool m_RBOneClick, m_RBUpClicked
    self.m_LBDC: "bool" = None
    self.m_PosClicked: "POINT" = None
    self.m_CurPos: "POINT" = None

    # public:  (we are all consenting adults here)
    MOUSE_VARIATION m_LBDNVariation, m_MBDNVariation, m_RBDNVariation

    # public:  (we are all consenting adults here)
    def GetPosClicked(self) -> "POINT": ...
    def GetCusPos(self) -> "POINT": ...
    def Update(self) -> None: ...
    def SetWheelMovement(self, zDelta) -> None: ...
    def SetVariation(self, Behavior, Variation, XPos=0, YPos=0) -> None: ...
    def GetLBOnce(self) -> "bool": ...
    def GetLBUp(self) -> "bool": ...
    def GetRBOnce(self) -> "bool": ...
    def GetRBUp(self) -> "bool": ...
    def GetLBDC(self) -> "bool": ...
    def SetBehavior(self, Behavior, XPos, YPos, Activated=True) -> None: ...
    def GetBehavior(self, Behavior) -> "bool": ...
    def GetWheelMovement(self) -> "float": ...
    def GetXMovementWithRate(self, Rate) -> "float": ...
    def GetYMovementWithRate(self, Rate) -> "float": ...
    def Reset(self) -> None: ...


# #endif // !defined(AFX_MOUSE_H__4B564F2A_0663_404A_A624_EB4676519664__INCLUDED_)
