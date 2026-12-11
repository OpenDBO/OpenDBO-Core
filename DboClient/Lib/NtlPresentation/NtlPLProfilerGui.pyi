# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLProfilerGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLProfilerGui.h` (185 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlPLProfilerGui.h
# Author		: Cho Haesung
# Copyright		: (주)NTL
# Date			: 2008. 6. 19
# Abstract		:
#
# Desc			: 프로파일링 데이터를 출력한다.

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

dPROFILER_GUI_DEFAULT_COLOR = RGB(255, 255, 255)
dPROFILER_GUI_HIGHLIGHT_COLOR = RGB(255, 0, 0)
dPROFILER_GUI_FOCUS_COLOR = RGB(255, 210, 70)

dPROFILER_GUI_WINDOW_WIDTH = 640
dPROFILER_GUI_WINDOW_HEIGHT = 240

dPROFILER_GUI_ITEM_WIDTH = 620
dPROFILER_GUI_ITEM_HEIGHT = 20

dPROFILER_GUI_UPDATE_TIME = 1.0

dPROFILER_GUI_PARENT_NAME_BUFFER = 128
dPROFILER_GUI_NAME_BUFFER = 128

dPROFILER_GUI_CURRENT_VIEW_NUMS = 9 // 한번에 보여줄 수 있는 갯수

#
# \brief Profiler Node의 정보를 출력할 구조체
@dataclass  # was a struct
class SNtlProfileNode:
    self.uiIndex: "RwUInt32" = None  #/< Index
    self.byHighLightField: "RwUInt8" = None
    self.acNodeName = [None] * dPROFILER_GUI_NAME_BUFFER  # was RwChar[dPROFILER_GUI_NAME_BUFFER]  #/< Node의 이름
    self.fPercentByParent: "RwReal" = None  #/< 부모에게서의 %
    self.fMSecPerFrame: "RwReal" = None  #/< ms / f
    self.fMSecPerCall: "RwReal" = None  #/< ms / c
    self.fCallPerFrame: "RwReal" = None  #/< calls / f

class eNtlProfileField(IntEnum):
    FIELD_NODENAME = 0
    FIELD_PER_BY_PARENT = auto()
    FIELD_MSEC_PER_FRAME = auto()
    FIELD_MSEC_PER_CALL = auto()
    FIELD_CALL_PER_FRAME = auto()

    FILED_NUMS = auto()
    FIELD_INVALID = 0xff

#
# \ingroup presentation
# \brief 프로파일러 GUI에서 한 노드의 정보를 표시해주는 Item
class CNtlPLProfilerItem:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParentComp, rect) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def FocusItem(self, bFocus=True) -> "VOID": ...

    def GetScreenRect(self) -> "CRectangle":
        return m_pThis.GetScreenRect()

    def SetProfileData(self, sNode, bLogged=True) -> "VOID": ...
    def SetSurface(self, surface, nWidth, nHeight, byRed, byGreen, byBlue, byAlpha) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pThis: "gui.CDialog" = None

    self.m_pStbItemName: "gui.CStaticBox" = None
    self.m_pStbPercentByParent: "gui.CStaticBox" = None
    self.m_pStbPercentByTotal: "gui.CStaticBox" = None

    self.m_pStbMSecPerFrame: "gui.CStaticBox" = None
    self.m_pStbMSecPerCall: "gui.CStaticBox" = None
    self.m_pStbCallPerFrame: "gui.CStaticBox" = None

CProfileIterator = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup presentation
# \brief 프로파일러 GUI ( Core의 NtlProfiler 에서 정보를 얻어와서 출력한다 )
class CNtlPLProfilerGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def HandleEvents(self, msg) -> "VOID": ...

    def ShowDialog(self, bShow=True) -> "VOID": ...

    def EnterChild(self, nIdx) -> "RwBool": ...
    def EnterParent(self) -> "RwBool": ...

    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...

    def GetCurrentProfileData(self) -> "VOID": ...
    def CreateProfilerItems(self, uiItemsCount) -> "VOID": ...
    def DestroyProfilerItems(self) -> "VOID": ...
    def UpdateData(self) -> "VOID": ...
    def UpdatePanel(self) -> "VOID": ...
    def SetSurface(self, surface, nWidth, nHeight, byRed, byGreen, byBlue, byAlpha) -> "VOID": ...

    def AdjustPanelToItems(self) -> "VOID": ...

    def OnClickedBtnUpperExplore(self, pComponent) -> "VOID": ...
    def OnClickedBtnReset(self, pComponent) -> "VOID": ...
    def OnClickedBtnClose(self, pComponent) -> "VOID": ...
    def OnScrollChanged(self, nNewOffset) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    # Dialog
    self.m_pStbTitle: "gui.CStaticBox" = None

    # 메뉴
    self.m_pStbNodeName: "gui.CStaticBox" = None
    self.m_pStbParent: "gui.CStaticBox" = None
    self.m_pStbMSecPerFrame: "gui.CStaticBox" = None
    self.m_pStbMSecPerCall: "gui.CStaticBox" = None
    self.m_pStbCallPerFrame: "gui.CStaticBox" = None

    # Button
    self.m_pBtnUpperExplore: "gui.CButton" = None
    self.m_pBtnReset: "gui.CButton" = None
    self.m_pBtnClose: "gui.CButton" = None

    # Data Field
    self.m_pDlgDataField: "gui.CDialog" = None
    self.m_pScrollBar: "gui.CScrollBar" = None

    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollMoved: "gui.CSlot" = None

    self.m_slotClickedBtnUpperExplore: "gui.CSlot" = None
    self.m_slotClickedBtnReset: "gui.CSlot" = None
    self.m_slotClickedBtnClose: "gui.CSlot" = None

    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None

    # Resource
    self.m_surPanel: "gui.CSurface" = None
    self.m_surBar: "gui.CSurface" = None
    self.m_surAnchor: "gui.CSurface" = None

    # Data
    self.m_pProfileNode: "SNtlProfileNode" = None
    self.m_pProfileItem: "CNtlPLProfilerItem" = None

    self.m_acParentName = [None] * dPROFILER_GUI_PARENT_NAME_BUFFER  # was RwChar[dPROFILER_GUI_PARENT_NAME_BUFFER]
    self.m_fElaspedTime: "RwReal" = None
    self.m_uiSibblingCount: "RwUInt32" = None

    self.m_pCurrentIter: "CProfileIterator" = None
    self.m_byCurrentFocusItem: "RwUInt32" = None
    self.m_bScroll: "RwBool" = None
