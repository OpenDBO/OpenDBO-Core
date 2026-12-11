# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuickSlotGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuickSlotGui.h` (260 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: QuickSlotGui.h
# Desc: Skill占쏙옙 Item占쏙옙 占쏙옙크占쏙옙 占쏙옙占쏙옙占싹댐옙 GUI
#
# 2006.06.12 Peessi@hitel.net
# 2007.11.30 Kell - RpBonus Skill 占쌩곤옙
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __QUICK_SLOT_GUI_H__  (preprocessor? i barely know her)
__QUICK_SLOT_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)

QUICKSLOT_MAX_VISIBLE_ROW = 3
QUICKSLOT_MAXROW = 4
QUICKSLOT_MAXCOL = 12

CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CNtlSobAttr = object  # forward declaration (python: "what is a forward declaration")
sSKILL_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sACTION_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

class CQuickSlotItem:
    # public:  (we are all consenting adults here)
    class EnableState(IntEnum):
        ENABLE = auto()
        DISABLE = auto()
        ICONPICK_DISABLE = auto()
        ICONPICK_ENABLE = auto()
        CAPSULE_LOCK = auto()

    @dataclass  # was a struct
    class _stQUICKSLOTOBJ:
        self.hSerial: "RwUInt32" = None
        self.pIcon: "CNtlSobIcon" = None


    LIST_QUICKSLOTOBJ = list
    LIST_QUICKSLOTOBJ_ITER = list.iterator

    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def GetFirstIcon(self, arg1) -> "CNtlSobIcon": ...
    def GetFirstSerialID(self, arg1) -> "RwUInt32": ...
    def GetEnableState(self, arg1) -> "RwInt32":
        return m_eEnableState
    def GetUseableCheckFlag(self, arg1) -> "RwUInt32":
        return m_flagUseableCheck
    def GetSLClassID(self, arg1) -> "RwUInt32":
        return m_uiSLClassID

    def GetStackCount(self, arg1) -> "RwInt32": ...
    def IsValid(self, arg1) -> "RwBool": ...
    def IsItem(self, arg1) -> "RwBool": ...
    def HasObj(self, hSerialID) -> "stQUICKSLOTOBJ": ...

    def SetItem(self, hSerialID, pSetIcon, byQuickSlotID) -> "VOID": ...
    def UnSetItem(self, hSerialID) -> "RwBool": ...  # return FALSE : 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙. TRUE : 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙
    def UnSetItem(self, arg1) -> "VOID": ...
    def SetEnableState(self, eEnableState) -> "VOID":
        m_eEnableState = eEnableState
    def SetUseableCheckFlag(self, flagUseableCheck) -> "VOID":
        m_flagUseableCheck = flagUseableCheck

    self.operator = ( CQuickSlotItem& QuickSlotItem )

    # private:  (we are all consenting adults here)
    self.m_listObj: "LIST_QUICKSLOTOBJ" = None
    self.m_eEnableState: "RwInt32" = None
    self.m_flagUseableCheck: "RwUInt32" = None
    self.m_uiSLClassID: "RwUInt32" = None
    self.m_byQuickSlotID: "RwUInt8" = None

# 초기 시작시, 아이템 등록시 같은 아이템을 찾는 로직 필요.

class CQuickSlotGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enumuration
    #enum eICONTYPE { TYPE_NONE = 0, TYPE_SKILL, TYPE_ITEM };
    class eFOCUSEFFECT(IntEnum):
        SLOT_FOCUS_NONE = 0x00
        SLOT_FOCUS_CAN_MOVE = 0x01
        SLOT_FOCUS = 0x02
    class eUSEABLECHECKFLAG(IntEnum):
        CHECK_FLAG_LPEPRP = 0x01
        CHECK_FLAG_TARGETSTATE = 0x02
        CHECK_FLAG_ITEMNEED = 0x04
        CHECK_FLAG_TARGETAPPLY = 0x08
        CHECK_FLAG_AVATARSTATE = 0x10
        CHECK_FLAG_ALL = 0xFFFFFFFF
    class eQUICKSLOTROW(IntEnum):
        ROW_DEFAULT = 0
        ROW_EX = auto()
        ROW_EX2 = auto()
        ROW_NUMS = auto()

    #! Constructor & Destrucor
    def __init__(self, arg1): ...
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operator
    def Init(self, arg1) -> "VOID": ...
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def LinkActionMap(self) -> "VOID": ...
    def UnLinkActionMap(self) -> "VOID": ...

    def HasAvatarSkillInFirstSlot(self, arg1) -> "RwBool": ...  # tutorial: an avatar skill is already registered in quick slot 1

    def GetInitialRowPosOffset(self, arg1) -> "CPos": ...  #튜占썰리占쏢에쇽옙 첫占쏙옙째 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쌀뗰옙.

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...
    def ActionMapQuickSlotChange(self, uiParam) -> "RwInt32": ...
    def ActionMapQuickSlotUp(self, uiKey) -> "RwInt32": ...
    def ActionMapQuickSlotDown(self, uiKey) -> "RwInt32": ...
    def ActionMapQuickSlotExUp(self, uiKey) -> "RwInt32": ...
    def ActionMapQuickSlotExDown(self, uiKey) -> "RwInt32": ...
    def ActionMapQuickSlotEx2Up(self, uiKey) -> "RwInt32": ...
    def ActionMapQuickSlotEx2Down(self, uiKey) -> "RwInt32": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def LoadQuickSlot(self, arg1) -> "VOID": ...
    def ClearQuickSlot(self, arg1) -> "VOID": ...
    def SetIconToQuickSlot(self, nRow, nCol, hSerialID, pIcon) -> "VOID": ...
    def UnsetIconFromQuickSlot(self, nRow, nCol, hSerialID=INVALID_SERIAL_ID, bSendPacket=True) -> "VOID": ...

    def SendPacketToSetIcon(self, nRow, nCol, pIcon) -> "VOID": ...

    def GetQuickSlotIdx(self, nX, nY) -> "RwInt32": ...
    def IsEnableClick(self, nSlotIdx) -> "RwBool": ...
    def IsEnablePutDown(self, nSlotIdx) -> "RwBool": ...

    def ShowIconDestination(self, arg1) -> "VOID": ...
    def SetSlotRectHardCode(self, arg1) -> "VOID": ...

    def CreateShortCutKeyName(self) -> "VOID": ...
    def DestroyShortCutKeyName(self) -> "VOID": ...

    def RegisterShortCutkeyName(self) -> "VOID": ...
    def UpdateShortCutKeyName(self) -> "VOID": ...

    def IconPutDownProc(self, hSerial, ePlace, nSlotIdx) -> "VOID": ...
    def IconUseProc(self, nSlotIdx) -> "VOID": ...
    def AddItemIcon(self, hSerial) -> "VOID": ...
    def DeleteItemIcon(self, hSerial) -> "VOID": ...
    def EnableStateIcon(self, hSerial, nEnableState) -> "VOID": ...

    def CanPlaceItem(self, pIcon) -> "bool": ...  #check if we can put the item into quick slot

    def UpdateAllSlot(self, flagUseableCheck=0) -> "VOID": ...

    def CreateStackNumber(self, nSlotIdx, nValue) -> "RwBool": ...
    def DestroyStackNumber(self, nSlotIdx) -> "VOID": ...

    def CreateFlashEffect(self, nSlotIdx) -> "RwBool": ...
    def DestroyFlashEffect(self, nSlotIdx) -> "VOID": ...

    def CoolingEffectProc(self, hSerial, bStart) -> "VOID": ...

    def ClickEffect(self, bPush, nSlotIdx=-1) -> "RwBool": ...
    def KeyClickEffect(self, bPush, nSlotIdx) -> "RwBool": ...

    def UseableCheck_LPEPRP(self, pAttr) -> "RwBool": ...
    def UseableCheck_TargetState(self, pData) -> "RwBool": ...
    def UseableCheck_ItemNeed(self, pData) -> "RwBool": ...
    def UseableCheck_TargetApply(self, pData) -> "RwBool": ...
    def UseableCheck_TargetApply(self, pData) -> "RwBool": ...
    def UseableCheck_AvatarState(self, pData) -> "RwBool": ...
    def UseableCheck_AvatarState(self, arg1) -> "RwBool": ...

    def Check_EquippedSlot(self, nEquipSlot, byRequireItemType) -> "RwBool": ...
    def GetInfoWndType(self, uiSLClassID) -> "RwInt32": ...

    def GetDataRowIndex(self, nVisibleRowIndex) -> "RwInt32": ...
    def GetVisibleRowIndex(self, nDataRowIndex) -> "RwInt32": ...
    def IsValidRowIndex(self, nRowIndex) -> "RwBool": ...
    def IsValidColIndex(self, nColIndex) -> "RwBool": ...
    def IsValidVisibleRowIndex(self, nVisibleRowIndex) -> "RwBool": ...

    def IsValidSlotIdx(self, nSlotIdx) -> "RwBool": ...
    def IsValidVisibleSlotIdx(self, nVisibleSlotIdx) -> "RwBool": ...

    def IsVisibleRow(self, nDataRow) -> "RwBool": ...

    def SetVisibleRowCount(self, nVisibleRowCount) -> "VOID": ...

    def CheckIconMoveLock(self, arg1) -> "RwBool": ...
    def SwapKeyInputData(self, nCurrentVisibleCount, nChangeVisibleCount) -> "VOID": ...

    #! CallBack
    def OnClickedUpRow(self, pComponent) -> "VOID": ...
    def OnClickedDownRow(self, pComponent) -> "VOID": ...
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    self.m_slotUpRowClick: "gui.CSlot" = None
    self.m_slotDownRowClick: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.pEffectRange: "CNtlPLEntity" = None

    #! Variables
    CQuickSlotItem m_aQuickSlotItem[QUICKSLOT_MAXROW][QUICKSLOT_MAXCOL]

    self.m_nCurrentRow: "RwInt32" = None
    self.m_nVisibleRowCount: "RwInt32" = None

    CRectangle m_artQuickSlot[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]
    CSurfaceGui m_asurSlot[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]
    CSurfaceGui m_asurIcon[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]
    CSurfaceGui m_asurFocusSlot[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]
    CSurfaceGui m_asurDisableSlot[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]
    CSurfaceGui m_asurDisableSkill[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]
    CSurfaceGui m_asurRPType[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]
    RwInt32 m_anFocusEffect[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]

    # CSurfaceGui m_asurKeyImage[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL];

    self.m_nLSelectedSlotIdx: "RwInt32" = None
    self.m_nRSelectedSlotIdx: "RwInt32" = None
    self.m_nMouseOnIndex: "RwInt32" = None

    self.m_nPushDownIndex: "RwInt32" = None  # ���콺 �ٿ�� Index

    # RpBonus
    RwInt32 m_abPushDownKey[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]  # 키 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
    RwReal m_afPushDownKeyElapsed[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]  # 키 조작 퀵슬롯의 TRUE상태 경과시간
    RwBool m_abIsProcDownKey[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]  # 占쏙옙占쏙옙 占싯삼옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 처占쏙옙占쏙옙 占실억옙占쏙옙 占쏙옙占싸곤옙?
    RwInt32 m_abEnableIgnoreUp[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]  # TRUE占쏙옙 Key Up占쏙옙 IconProc占쏙옙 처占쏙옙 占쏙옙占쏙옙

    self.m_bIsProcMouseSelected: "RwBool" = None
    self.m_nEnableIgnoreIndex: "RwInt32" = None  # ���콺 Up�� IconProc�� ó�� ���� Index
    self.m_fPushDownMouseElapsed: "RwReal" = None  # ���콺 Elapsed

    # gui::CPanel*	m_ppnlAlt;
    # gui::CPanel*	m_ppnlCtrl;
    self.m_pUpRowBtn: "gui.CButton" = None
    self.m_pDownRowBtn: "gui.CButton" = None
    self.m_pRowNum: "gui.CStaticBox" = None
    gui.CStaticBox* m_apstbStackNum[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]

    # AttckMode占쏙옙占쏙옙 占시뤄옙占쏙옙 占쏙옙占쏙옙트
    self.m_bAttackMode: "RwBool" = None
    self.m_uiEffectFrame: "RwUInt32" = None  # 프레임동기를 위해 기억.
    gui.CFlash* m_apflaEffect[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]

    # 단축키 이름을 출력해주는 Comopnent
    gui.CStaticBox* m_apStbShortCutName[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]
    self.m_anQuickSlotRow = [None] * ROW_NUMS  # was RwInt32[ROW_NUMS]

    gui.CRadarEffect m_CoolTimeEffect[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL]

    self.m_bLock: "RwBool" = None
    self.m_bIconMoveLock: "RwBool" = None  # 아이콘의 움직임을 멈춘다.

# #endif
