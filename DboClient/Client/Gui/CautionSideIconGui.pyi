# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CautionSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CautionSideIconGui.h` (153 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CautionSideIconGui.h
# Author		: Cho Haesung
# Copyright		: (주)NTL
# Date			: 2008. 4. 3
# Abstract		:
#
# Desc			: 경고 메시지가 누적되서 출력되면 CautionSideIcon에서 담아둔다.
#

# pragma once: Python only imports a module once, so this is now a feature

# Core
from ceventhandler import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# Client
from SideIconGui import *  # noqa: F403 (it is fine)
from windowby3 import *  # noqa: F403 (it is fine)

# 표시될 경고 메시지의 최대 갯수
dMAX_CAUTION_SIDE_VIEW_UNIT = 10

dCAUTION_UNIT_WIDTH = 230

dCAUTION_UNIT_HEIGHT = 15
dCAUTION_UNIT_HEIGHT_OFFSET_TOP = 30
dCAUTION_UNIT_HEIGHT_OFFSET_BOTTOM = 40

dCAUTION_UNIT_MARGIN_X_FROM_VIEW = 10

dCAUTION_UNIT_TEXT_COLOR = RGB( 255, 71, 57 )

#
# \brief SideView 에서 가지고 있는 Unit의 정보를 담은 구조체
# SideView -> SideIcon 으로 정보를 넘길 때 사용된다.
@dataclass  # was a struct
class SCautionSideViewUnits:
    self.nSize: "RwInt32" = None

#
# \ingroup	client
# \brief	하나의 경고 메시지를 표현하는 Unit
class CCautionSideViewUnit:
    # public:  (we are all consenting adults here)
    def __init__(self, pParentGui, uiStringID, pwcString, fLimitTime): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def IsLive(self) -> "RwBool":
        return m_bLife

    def SetPositionFromParent(self, nPosX, nPosY) -> None: ...
    def GetHeight(self) -> "RwInt32":
        return m_pStbSideViewUnit.GetHeight()

    def GetStringID(self) -> "str":
        return m_uiStringID

    # protected:  (we are all consenting adults here)
    self.m_pStbSideViewUnit: "gui.CStaticBox" = None

    self.m_uiStringID: "str" = None
    self.m_fCurrentTime: "RwReal" = None
    self.m_fLimitTime: "RwReal" = None
    self.m_bLife: "RwBool" = None

#
# \ingroup	client
# \brief	Caution Side Icon
# Side Icon을 정의하고 Caution Side View 을 열고 닫는 기능과 Unit을 Side View까지 전달한다.
class CCautionSideIconGui(CSideIconBase):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def OnSideIconReceive(self, pData) -> None: ...
    def OnSideViewClosed(self) -> None: ...
    def OnIconButtonClicked(self, pComponent) -> None: ...

    def OnMove(self, nOldX, nOldY) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pIconButton: "gui.CButton" = None
    self.m_slotIconButtonClicked: "gui.CSlot" = None

    self.m_slotMove: "gui.CSlot" = None

    self.m_nSize: "RwInt32" = None

#
# \ingroup	client
# \brief	Caution Side View
class CCautionSideViewGui(CSideViewBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def OnPaint(self) -> None: ...
    def OnMove(self, nOldX, nOldY) -> None: ...
    def OnCloseButtonClicked(self, pComponent) -> None: ...

    def HandleEvents(self, msg) -> None: ...

    def OnPressESC(self) -> None: ...
    def OnSideViewOpen(self, pData) -> None: ...
    def OnSideViewReceive(self, pData) -> None: ...
    def OnSideViewClose(self) -> None: ...
    def OnSideViewLocate(self, rectSideIcon) -> None: ...

    # protected:  (we are all consenting adults here)
    ListUnits = list
    ListUnitsIt = list.iterator

    self.m_listUnit: "ListUnits" = None

    def CreateUnit(self, uiStringID, pString, fLifeTime) -> "RwBool": ...
    def DestroyUnit(self, pUnit) -> "RwBool": ...
    def DestroyUnit(self, uiStringID) -> "RwBool": ...

    def SendUnitSizeToIcon(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pStbTitle: "gui.CStaticBox" = None
    self.m_pBtnClose: "gui.CButton" = None

    self.m_winBackPanel: "CWindowby3" = None

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotClickedClose: "gui.CSlot" = None

    self.m_rectIcon: "CRectangle" = None
