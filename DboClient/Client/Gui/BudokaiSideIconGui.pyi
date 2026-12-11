# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/BudokaiSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/BudokaiSideIconGui.h` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: BudokaiSideIconGui.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 4. 24
# Abstract		:
#
# Desc			: 천하제일무도회 공지 SideIcon

# #ifndef _BUDOKAI_SIDE_ICON_GUI_H_  (preprocessor? i barely know her)
_BUDOKAI_SIDE_ICON_GUI_H_ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from SideIconGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

# Time
dBUDOKAI_NOTICE_SYSTEM_TIME = 5.0 // 시스템 공지 시간
dBUDOKAI_NOTICE_GM_TIME = 7.0 // GM Time 공지 시간

dBUDOKAI_DEFAULT_HEIGHT = 60

dBUDOKAI_NOTICE_UNIT_MAX = 10
dBUDOKAI_NOTICE_UNIT_TEXT_COLOR = RGB( 255, 255, 255 )
dBUDOKAI_NOTICE_UNIT_MARGIN_X_FROM_VIEW = 10

dBUDOKAI_NOTICE_UNIT_WIDTH = 230
dBUDOKAI_NOTICE_UNIT_HEIGHT = 15
dBUDOKAI_NOTICE_UNIT_HEIGHT_OFFSET_TOP = 30
dBUDOKAI_NOTICE_UNIT_HEIGHT_OFFSET_BOTTOM = 40

class CBudokaiSideViewUnit:
    # public:  (we are all consenting adults here)
    def __init__(self, pParentGui, pwcString, fLimitTime): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def IsLive(self) -> "RwBool":
        return m_bLife

    def SetPositionFromParent(self, nPosX, nPosY) -> None: ...
    def GetHeight(self) -> "RwInt32":
        return m_pStbSideViewUnit.GetHeight()

    # protected:  (we are all consenting adults here)
    self.m_pStbSideViewUnit: "gui.CStaticBox" = None

    self.m_fCurrentTime: "RwReal" = None
    self.m_fLimitTime: "RwReal" = None
    self.m_bLife: "RwBool" = None


class CBudokaiSideIconGui(CSideIconBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...
    def Update(self, fElapsedTime) -> "VOID": ...

    def OnSideViewClosed(self, arg1) -> "VOID": ...

    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)


    def OnIconButtonClicked(self, pComponent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...

    self.m_slotIconButtonClicked: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_pBtnIcon: "gui.CButton" = None
    self.m_feEffect: "gui.CFlickerEffect" = None

class CBudokaiSideViewGui(CSideViewBase):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsedTime) -> "VOID": ...

    def OnPressESC(self, arg1) -> "VOID": ...
    def OnSideViewOpen(self, pData) -> "VOID": ...
    def OnSideViewReceive(self, pData) -> "VOID": ...
    def OnSideViewClose(self, arg1) -> "VOID": ...
    def OnSideViewLocate(self, rtSideIcon) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    ListUnits = list
    ListUnitsIt = list.iterator

    self.m_listUnit: "ListUnits" = None

    def CreateUnit(self, pString, fLifeTime) -> "RwBool": ...
    def DestroyUnit(self, pUnit) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def OnPaint(self) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnClickClose(self, pComponent) -> "VOID": ...
    def ShowNotice(self, tblidx) -> "VOID": ...
    def ShowNotice(self, pwcString) -> "VOID": ...

    self.m_slotClose: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_pBtnClose: "gui.CButton" = None
    self.m_pStbTitle: "gui.CStaticBox" = None
    self.m_pStbText: "gui.CStaticBox" = None

    self.m_backPanel: "CWindowby3" = None

    self.m_rectIcon: "CRectangle" = None

# #endif//_BUDOKAI_SIDE_ICON_GUI_H
