# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MsgBoxGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/MsgBoxGui.h` (140 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: MsgBoxGui.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 28
# Abstract		: DBO MessageBox gui.
#
# Desc         :
#

# #ifndef __MSGBOX_GUI_H__  (preprocessor? i barely know her)
__MSGBOX_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)

SDboEventMsgBoxShow = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class sMsgBoxCustomBtnData(sMsgBoxCustomBtn):
    self.m_pComponent: "gui.CComponent" = None
    self.m_slotClickCustomButton: "gui.CSlot" = None

class CMsgBoxGui(CNtlPLGui):
    dMSG_BOX_SLOTS_MAX = 10

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self, StringID) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def Show(self, bShow) -> "VOID": ...
    def Popup(self, bPopup) -> "VOID": ...
    def CenterAlign(self, uiWidth, uiHeight) -> "VOID": ...

    def SetBoxData(self, bPopup, bHasInput, plistCustomBtn, szText, strStringID, pData, fShowTime) -> "VOID": ...
    def UpdateMsgBox(self, szText, pData) -> "VOID": ...

    def GetMsgBoxData(self, arg1) -> "sMsgBoxData":
        return &m_Data

    def IsMsgBoxStringID(self, strStringID) -> "RwBool": ...

    def SendOK(self, arg1) -> "VOID": ...
    def SendCancel(self, arg1) -> "VOID": ...
    def DoNotHide(self, arg1) -> "VOID": ...

    def ProccessDefault(self) -> "VOID": ...
    def PositionAlign(self, nWidth, nHeight) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def Init(self, arg1) -> "VOID": ...

    def SetText(self, arg1) -> "VOID": ...

    def MsgBoxSizeProc(self, bCenterAlign) -> "VOID": ...
    def ButtonPositionProc(self, arg1) -> "VOID": ...
    def SetButtonPosition(self, pComponent, nIndex, nTotalButtonCount) -> "VOID": ...
    def CalcPosRate(self, arg1) -> "VOID": ...

    def AddCustomBtn(self, pCustomBtnData) -> "VOID": ...
    def DeleteCustomBtnAll(self, arg1) -> "VOID": ...

    def OnReturn(self) -> "VOID": ...
    def OnGotFocus(self) -> "VOID": ...
    def OnLostFocus(self) -> "VOID": ...
    def OnClickedOk(self, pComponent) -> "VOID": ...
    def OnClickedCancel(self, pComponent) -> "VOID": ...
    def OnClickedCustomBtn(self, pComponent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnWaguPaint(self, arg1) -> "VOID": ...
    def OnSetAlpha(self, byAlpha) -> "VOID": ...
    def OnMouseEnterWaguItem(self, pComponent) -> "VOID": ...
    def OnMouseLeaveWaguItem(self, pComponent) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...

    def ShowItemInfoWindow(self, isShow, i) -> "VOID": ...

    self.m_slotReturn: "gui.CSlot" = None
    self.m_slotGotFocus: "gui.CSlot" = None
    self.m_slotLostFocus: "gui.CSlot" = None
    self.m_slotOk: "gui.CSlot" = None
    self.m_slotCancel: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotSetAlpha: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotWaguPaint = [None] * dMSG_BOX_SLOTS_MAX  # was gui.CSlot[dMSG_BOX_SLOTS_MAX]
    self.slotMouseEnterItem = [None] * dMSG_BOX_SLOTS_MAX  # was gui.CSlot[dMSG_BOX_SLOTS_MAX]
    self.slotMouseLeaveItem = [None] * dMSG_BOX_SLOTS_MAX  # was gui.CSlot[dMSG_BOX_SLOTS_MAX]

    self.m_pbtnOk: "gui.CButton" = None
    self.m_pbtnCancel: "gui.CButton" = None
    self.m_phtmDisplay: "gui.CHtmlBox" = None
    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pInput: "gui.CInputBox" = None
    self.m_pItemIcon = [None] * dMSG_BOX_SLOTS_MAX  # was gui.CPanel[dMSG_BOX_SLOTS_MAX]
    self.m_pItemCount = [None] * dMSG_BOX_SLOTS_MAX  # was gui.CStaticBox[dMSG_BOX_SLOTS_MAX]
    self.m_apflaEffect: "gui.CFlash" = None

    self.ItemSlot = [None] * dMSG_BOX_SLOTS_MAX  # was CRegularSlotGui[dMSG_BOX_SLOTS_MAX]

    self.m_rtOk: "CRectangle" = None
    self.m_rtCancel: "CRectangle" = None
    self.m_srfBack: "CWindowby3" = None
    self.m_srfBlackPanel: "CSurfaceGui" = None
    self.m_srfSlotBack: "CSurfaceGui" = None

    self.m_strStringID: "str" = None

    self.m_fShowTime: "RwReal" = None
    self.m_fCurrentTime: "RwReal" = None
    self.m_bPopup: "RwBool" = None

    self.m_bHide: "RwBool" = None

    self.m_wstrDisplayText: "str" = None

    self.m_Data: "sMsgBoxData" = None
    self.m_listCustomBtn: "list" = None

    self.m_fPosXRate: "RwReal" = None
    self.m_fPosYRate: "RwReal" = None

# #endif
