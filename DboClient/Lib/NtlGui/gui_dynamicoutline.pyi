# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_dynamicoutline.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_dynamicoutline.h` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#//////////////////////////////////////////////////////////////////////////////
# Name: class gui::CDynamicOutline
# Desc: Create dynamically resized borders.
#		 Must follow certain rules.
#
# 2006.03.6 Peessi@hitel.net
#
# To Be Desired:
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_DYNAMIC_OUTLINE__  (preprocessor? i barely know her)
__GUI_DYNAMIC_OUTLINE__ = True

START_GUI

class CDynamicOutline:
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor:
    def __init__(self, pComponent, bBalloon): ...
    def __del__(self, arg1): ...

    #! Defines
    class SURFACEPART(IntEnum):
        CENTER = 0
        LTC = auto()
        RTC = auto()
        LBC = auto()
        RBC = auto()
        LL = auto()
        TL = auto()
        RL = auto()
        BL1 = auto()
        BL2 = auto()
        TAIL = auto()
        NUM_SURFACE = auto()

    #! Attributes:
    def GetOutRect(self) -> "CRectangle":
        return m_rcOutRect

    def GetLeftCX(self, arg1) -> "INT":
        return m_nLeftCX
    def GetRightCX(self, arg1) -> "INT":
        return m_nRightCX
    def GetTopCY(self, arg1) -> "INT":
        return m_nTopCY
    def GetBottomCY(self, arg1) -> "INT":
        return m_nBottomCY

    def GetLeftCornerCX(self, arg1) -> "INT": ...
    def GetRightCornerCX(self, arg1) -> "INT": ...

    def SetLeftCX(self, nCX) -> "VOID":
        m_nLeftCX = nCX
    def SetRightCX(self, nCX) -> "VOID":
        m_nRightCX = nCX
    def SetTopCY(self, nCY) -> "VOID":
        m_nTopCY = nCY
    def SetBottomCY(self, nCY) -> "VOID":
        m_nBottomCY = nCY

    def GetTailWidth(self) -> "INT":
        return m_cxTail
    def GetTailHeight(self) -> "INT":
        return m_cyTail

    #! Operations:
    def SetSurfaces(self, options) -> "VOID": ...
    def Paint(self, bRenderTop) -> "VOID": ...

    def SetInScreenRect(self, InRect, nTailX=0) -> "CRectangle": ...
    def SetOutScreenRect(self, OutRect, nTailX=0) -> "VOID": ...
    def SetMove(self, nScreenX, nScreenY) -> "VOID": ...

    def AddSurface(self, ePart, surface) -> "VOID": ...
    def AddSurfaces(self, surCenter, surLTC, surRTC, surLBC, surRBC, surLL, surTL, surRL, surBL, surTail) -> "VOID": ...

    def SetSurfaceAlpha(self, ucAlpha) -> "VOID": ...
    def SetSurfaceColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Variables:
    self.m_bInitialized: "BOOL" = None
    self.m_bBalloon: "BOOL" = None
    self.m_nTailX: "INT" = None
    self.m_rcOutRect: "CRectangle" = None

    self.m_Surfaces = [None] * NUM_SURFACE  # was CSurface[NUM_SURFACE]

    self.m_nLeftCX: "INT" = None
    self.m_nRightCX: "INT" = None
    self.m_nTopCY: "INT" = None
    self.m_nBottomCY: "INT" = None

    self.m_cxTail: "INT" = None
    self.m_cyTail: "INT" = None

    self.m_pComponent: "CComponent" = None

END_GUI

# #endif//__GUI_DYNAMIC_OUTLINE__
