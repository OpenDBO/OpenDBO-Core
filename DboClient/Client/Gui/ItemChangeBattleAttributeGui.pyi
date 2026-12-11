# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ItemChangeBattleAttributeGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ItemChangeBattleAttributeGui.h` (236 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: ItemChangeBattleAttributeGui.h
# Desc: ItemChangeBattleAttributeGui
#
# 2006.11.10 Peessi@hitel.net
# 2018-08-10 Daneos
# 2024-04-09 Zebiru
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __ITEM_CHANGE_BATTLE_ATTRIBUTE_GUI_H__  (preprocessor? i barely know her)
__ITEM_CHANGE_BATTLE_ATTRIBUTE_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

CNtlSobItemAttr = object  # forward declaration (python: "what is a forward declaration")
CNtlSobItem = object  # forward declaration (python: "what is a forward declaration")
CNtlSobNpc = object  # forward declaration (python: "what is a forward declaration")
sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class stSLOTEFFECT:
    class eSLOTEFFECTSTATE(IntEnum):
        SLOT_EFFECT_NONE = 0
        SLOT_EFFECT_ON = auto()
        SLOT_EFFECT_OFF = auto()
        SLOT_EFFECT_ON_COMPLETE = auto()

    def __init__(self, arg1):
        SetState(SLOT_EFFECT_NONE)

    def SetState(self, eState) -> "VOID":
        if eState == SLOT_EFFECT_NONE:
            m_surSlotEffect.Show(False)
        else:
            m_surSlotEffect.Show(True)

        m_fCurrentTime = 0.0
        m_eSlotEffect = eState

    def Update(self, fElapsed) -> "VOID":
        if m_eSlotEffect == stSLOTEFFECT.SLOT_EFFECT_NONE or m_eSlotEffect == stSLOTEFFECT.SLOT_EFFECT_ON_COMPLETE:
            return

        m_fCurrentTime += fElapsed
        RwReal fBegin, fEnd
        fTime = 1.0

        if m_eSlotEffect == stSLOTEFFECT.SLOT_EFFECT_ON:
            fBegin = 0
            fEnd = 255
        else:  # if( m_aeSlotEffect[i] == SLOT_EFFECT_OFF )
            fBegin = 255
            fEnd = 0

        if m_fCurrentTime < fTime:
            m_surSlotEffect.SetAlpha(gui.GetResultLineInterpolation(m_fCurrentTime, fTime, fBegin, fEnd))
        else:
            m_surSlotEffect.SetAlpha(fEnd)

            if m_eSlotEffect == stSLOTEFFECT.SLOT_EFFECT_OFF:
                SetState(SLOT_EFFECT_NONE)
            else:
                SetState(SLOT_EFFECT_ON_COMPLETE)

    self.m_rtEffectSlot: "CRectangle" = None
    self.m_surSlotEffect: "CSurfaceGui" = None
    self.m_eSlotEffect: "eSLOTEFFECTSTATE" = None
    self.m_fCurrentTime: "RwReal" = None

class CItemChangeBattleAttributeGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enum
    class SLOT(IntEnum):
        SLOT_HONEST = 0
        SLOT_STRANGE = auto()
        SLOT_WILD = auto()
        SLOT_ELEGANT = auto()
        SLOT_FUNNY = auto()
        NUM_SLOTEFFECT = auto()
        SLOT_ITEM = NUM_SLOTEFFECT
        NUM_SLOT = auto()
    class STATE(IntEnum):
        STATE_NONE = auto()
        STATE_UPGRADE_READY = auto()
        TATE_UPGRADE_CONFIRM = auto()
        STATE_UPGRADE_PROCESS = auto()
        STATE_PACKETWAIT = auto()
        STATE_RESULT = auto()
    class eFOCUSEFFECT(IntEnum):
        SLOT_FOCUS_NONE = 0x00
        SLOT_FOCUS_CAN_MOVE = 0x01
        SLOT_FOCUS = 0x02

    #! Constructor & Desturctor
    def __init__(self, arg1): ...
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self, arg1) -> "VOID": ...
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def DestroyResultDialog(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def SetSlotRectHardCode(self, arg1) -> "VOID": ...
    def SetBasicUISetting(self, arg1) -> "VOID": ...

    def GetChildSlotIdx(self, nX, nY) -> "RwInt32": ...

    def SetItemSlot(self, hSerialID, eSrcplace, uiSrcSlotIdx, uiDestSlotIdx, bNeedToIconMoveEnd) -> "bool": ...
    def UpdateSlotIcon(self, arg1) -> "VOID": ...

    def SetUpgradeItem(self, pUpgradeItem) -> "VOID": ...
    def SetOfferItem(self, nSlotIdx, pHoipoiStone) -> "VOID": ...
    def DeleteUpgradeItem(self, arg1) -> "VOID": ...
    def DeleteOfferItem(self, bReplace=False) -> "VOID": ...

    def SetResult(self, wResultcode, byBattleAttribute) -> "VOID": ...
    def SetState(self, eState) -> "VOID": ...

    def ShowInfoWnd(self, bShow, nMouseOnIdx=-1) -> "VOID": ...
    def SendItemChangeBattleAttributePacket(self) -> None: ...

    def UpdateCurrentBattleAttribute(self) -> None: ...

    def ShowIconDestination(self, isPick) -> "VOID": ...
    def DisableSlot(self, bDisable) -> "VOID": ...
    def ClickEffect(self, bPush, nSlotIdx=-1) -> "VOID": ...
    def SetAttributeSlotEffect(self, nSlotIdx, bInSlot) -> "VOID": ...

    def IsUpgradableItem(self, pItemAttr) -> "RwBool": ...
    def IsValidOfferItem(self, pItemAttr) -> "RwBool": ...

    def IsValidIconPickup(self, nClickIdx) -> "RwBool": ...
    def IsValidRightBtnProc(self, nClickIdx) -> "RwBool": ...

    def IsValidIdx(self, nIdx) -> "RwBool": ...
    def IsEmptySlot(self, nSlotIdx) -> "RwBool": ...
    def IsUpgradeItemSlot(self, nSlotIdx) -> "RwBool": ...
    def IsOfferItemSlot(self, nSlotIdx) -> "RwBool": ...

    def GetAttributeFromSlot(self) -> "BYTE": ...

    def GetSlotObject(self, nSlotIdx) -> "CNtlSobItem": ...

    #! Callback
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID": ...
    def OnMouseOut(self, pComponent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nXPos, nYPos) -> "VOID": ...
    def OnClickExitBtn(self, pComponent) -> "VOID": ...
    def OnClickCompoundBtn(self, pComponent) -> "VOID": ...
    def OnClickCloseResult(self, pComponent) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...
    def OnCaptureMouseWheel(self, nFlag, sDelta, pos) -> "VOID": ...
    def OnChangeAttributeEffectEnd(self, pComponent) -> "VOID": ...
    def OnChangeAttributeResultEffectEnd(self, pComponent) -> None: ...

    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseOut: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotClickExitBtn: "gui.CSlot" = None
    self.m_slotClickCompoundBtn: "gui.CSlot" = None
    self.m_slotClickCloseResult: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotCaptureMouseWheel: "gui.CSlot" = None
    self.m_slotChangeAttributeEffectEnd: "gui.CSlot" = None
    self.m_slotChangeAttributeEffectResultEnd: "gui.CSlot" = None

    #! Variable
    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pstbInfoTitle: "gui.CStaticBox" = None

    self.m_pflsUpgradeEffect: "gui.CFlash" = None
    self.m_phtmlInfoText: "gui.CHtmlBox" = None

    self.m_pbtnExit: "gui.CButton" = None
    self.m_pbtnCompound: "gui.CButton" = None
    self.m_pbtnQuickLink: "gui.CButton" = None

    self.m_pdlgResult: "gui.CDialog" = None
    self.m_pflsResult: "gui.CFlash" = None
    self.m_ppnlUpgradeItemIcon: "gui.CPanel" = None
    self.m_pbtnCloseResult: "gui.CButton" = None
    self.m_pstbUpgradeItemName: "gui.CStaticBox" = None
    self.m_pstbResultInfo: "gui.CStaticBox" = None


    self.m_rtSlot = [None] * NUM_SLOT  # was CRectangle[NUM_SLOT]
    self.m_surSlot = [None] * NUM_SLOT  # was CSurfaceGui[NUM_SLOT]
    self.m_asurDisableSlot = [None] * NUM_SLOT  # was CSurfaceGui[NUM_SLOT]

    self.m_pUpgradeItem: "CNtlSobItem" = None
    self.m_pOfferItem: "CNtlSobItem" = None

    self.m_byUpgradeItemBattleAttribute: "BYTE" = None

    self.m_uiOfferItemParentSlotIdx: "RwInt32" = None
    self.m_uiOfferItemSlotIdx: "RwInt32" = None

    self.m_nOfferItemBattleSlotIdx: "RwInt32" = None

    self.m_nLSelectedSlotIdx: "RwInt32" = None
    self.m_nRSelectedSlotIdx: "RwInt32" = None
    self.m_nMouseOnIdx: "RwInt32" = None
    self.m_nPushDownIndex: "RwInt32" = None

    self.m_asurFocus = [None] * NUM_SLOT  # was CSurfaceGui[NUM_SLOT]
    self.m_anFocusEffect = [None] * NUM_SLOT  # was RwInt32[NUM_SLOT]

    self.m_aSlotEffect = [None] * NUM_SLOT  # was stSLOTEFFECT[NUM_SLOT]
    self.m_TempItemSlot: "stSLOTEFFECT" = None
    self.m_BackFocus: "stSLOTEFFECT" = None

    self.m_eState: "STATE" = None

    self.m_fCurrentTime: "RwReal" = None

    self.m_hNPCSerial: "RwUInt32" = None

# #endif//__ITEM_UPGRADE_GUI_H__
