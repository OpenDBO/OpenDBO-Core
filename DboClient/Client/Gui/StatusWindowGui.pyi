# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/StatusWindowGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/StatusWindowGui.h` (426 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: StatusWindowGui.h
# Desc: StatusWindow
#
# 2006.04.24 Peessi@hitel.net
#
# To Be Desired:
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __STATUS_WINDOW_GUI_H__  (preprocessor? i barely know her)
__STATUS_WINDOW_GUI_H__ = True

from InfoWndManager import *  # noqa: F403 (it is fine)
from GuiLineTree import *  # noqa: F403 (it is fine)

import map  # surely this is on PyPI

dSTATUSWINDOW_LIST_SCROLL_WIDTH = 12
dSTATUSWINDOW_LIST_SCROLL_HEIGHT = 19
dSTATUSWINDOW_LIST_SLIDER_WIDTH = 12
dSTATUSWINDOW_LIST_SLIDER_HEIGHT = 39

dSTATUSWINDOW_CATEGORY_BUTTON_X = 0
dSTATUSWINDOW_CATEGORY_BUTTON_Y = 0
dSTATUSWINDOW_CATEGORY_BUTTON_WIDTH = 140
dSTATUSWINDOW_CATEGORY_BUTTON_HEIGHT = 20

dSTATUSWINDOW_CONTENTS_X = 0
dSTATUSWINDOW_CONTENTS_Y = 0
dSTATUSWINDOW_CONTENTS_WIDTH = 300
dSTATUSWINDOW_CONTENTS_HEIGHT = 200

#class CGuiLineTree;
#class CGuiLineTreeNode;

class CStatusAvatarTab:
    # public:  (we are all consenting adults here)
    #! Enumeration
    class eTYPE_BATTLEATTR(IntEnum):
        TYPE_WEAPON = auto()
        TYPE_ARMOR = auto()
        TYPECOUNT = auto()
    class eFOCUSEFFECT(IntEnum):
        SLOT_FOCUS_NONE = 0x00
        SLOT_FOCUS_CAN_MOVE = 0x01
        SLOT_FOCUS = 0x02
    class eFRITZEFFECT(IntEnum):
        FRITZ_NONE = auto()
        FRITZ_HALF = auto()
        FRITZ_ABSOLUTE = auto()
    class ePCINFO(IntEnum):
        NAME = auto()
        CLASS = auto()
        LEVEL = auto()
        AP = auto()
        NUM_PCINFO = auto()
    class eSTAT(IntEnum):
        LP = auto()
        EP = auto()
        EXP_CUR = auto()
        EXP_MAX = auto()
        NUM_STAT = auto()
    class eBASICSTAT(IntEnum):
        STR = auto()
        DEX = auto()
        CON = auto()
        ENG = auto()
        SOL = auto()
        FOC = auto()
        NUM_BASIC_STAT = auto()
    class eCOMBATSTAT(IntEnum):
        OFFENCE = auto()
        DEFENCE = auto()
        CRITICAL = auto()
        NUM_COMBAT_STAT = auto()
    class eETCSTAT(IntEnum):
        ATTACKRATE = auto()
        DODGE = auto()
        NUM_ETC_STAT = auto()
    class eDOTDEFENCESTAT(IntEnum):
        DOT_STOMACHACHE = auto()
        DOT_POISON = auto()
        DOT_BLEED = auto()
        DOT_BURN = auto()
        NUM_DOT_DEFENCE_STAT = auto()

    #! Contructor & Destructor
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Attribute
    def IsShow(self, arg1) -> "RwBool": ...

    #! Operation
    def Create(self, pParent) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def UpdateBeforeCamera(self, fElapsed) -> "VOID": ...

    def Refresh(self, arg1) -> "VOID":
        UpdateEquipData()
        UpdateStatData()
        CalcBattleAttribute()
    def Show(self, bShow) -> "VOID":
        m_pSelf.Show( bShow )

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    #! Implementation
    def GetEquipSlotIdx(self, nX, nY) -> "RwInt32": ...
    def GetEquipSlotRect(self, nSlotIdx) -> "CRectangle": ...
    def GetEquipSlotText(self, nSlotIdx) -> "WCHAR": ...

    def IsEnableEquipPickUp(self, nSlotIdx) -> "RwBool": ...
    def IsEnableEquipPutDown(self, nSlotIdx) -> "RwBool": ...
    def IsEnableUnequipItem(self, nSlotIdx) -> "RwBool": ...
    #RwBool	IsEnableEquipPopup( RwInt32 nSlotIdx );

    def UpdateEquipData(self, arg1) -> "VOID": ...
    def UpdateStatData(self, arg1) -> "VOID": ...
    def UpdateWeightData(self, arg1) -> "VOID": ...

    def ShowIconDestination(self, arg1) -> "VOID": ...
    def SetSlotRectHardCode(self, arg1) -> "VOID": ...
    def SetTextHardCode(self, arg1) -> "VOID": ...
    def CalcBattleAttribute(self, arg1) -> "VOID": ...
    def SetBattleAttribute(self, byBattleAttribute) -> "VOID": ...
    def SetBattleAttribute2(self, byBattleAttribute) -> "VOID": ...

    def ClickEffect(self, bPush, nSlotIdx=-1) -> "VOID": ...
    def FritzEffect(self, eFritzState, nSlotIdx) -> "VOID": ...
    def ShowPickedUp(self, bShow, nSlotIdx=0) -> "VOID": ...
    def ShowDisableSlot(self, bShow, nSlotIdx) -> "VOID": ...

    def IsDisableSlot(self, nSlotIdx) -> "RwBool": ...

    def SetLPInfoWnd(self, arg1) -> "VOID": ...
    def SetEPInfoWnd(self, arg1) -> "VOID": ...
    def SetEXPInfoWnd(self, arg1) -> "VOID": ...

    def SetAttributeToolTip(self, arg1) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnSlotPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...

    def OnCharTitleSelected(self, nIndex) -> "VOID": ...
    def OnCharTitleComboHighlighted(self, nIndex) -> "VOID": ...
    def OnCharTitleComboMouseLeave(self, pComponent) -> "VOID": ...
    def OnCharTitleComboListToggled(self, bShow, pComponent) -> "VOID": ...

    def OnLeftRotBtnPress(self, pComponent) -> "VOID": ...
    def OnLeftRotBtnRelease(self, pComponent) -> "VOID": ...
    def OnRightRotBtnPress(self, pComponent) -> "VOID": ...
    def OnRightRotBtnRelease(self, pComponent) -> "VOID": ...
    def OnDragRotBtnPress(self, pComponent) -> "VOID": ...
    def OnDragRotBtnRelease(self, pComponent) -> "VOID": ...
    def OnDragRotMouseMove(self, nFlags, nX, nY) -> "VOID": ...

    def OnMouseBattleAttrEnter(self, pComponent) -> "VOID": ...
    def OnMouseBattleAttrLeave(self, pComponent) -> "VOID": ...

    def OnMouseBattleAttrDefenseEnter(self, pComponent) -> "VOID": ...
    def OnMouseBattleAttrDefenseLeave(self, pComponent) -> "VOID": ...

    def OnMouseWeightEnter(self, pComponent) -> "VOID": ...
    def OnMouseWeightLeave(self, pComponent) -> "VOID": ...

    def SetSourceAttr(self, bySourceWeaponAttr) -> "VOID": ...
    def SetSourceAttrArmor(self, bySourceArmorAttr) -> "VOID": ...
    def SetTargetAttr(self, byTargetWeaponAttr) -> "VOID": ...
    def SetTargetAttrArmor(self, byTargetArmorAttr) -> "VOID": ...

    def OnBattleAttributeRefresh(self) -> "VOID": ...
    def OnBattleAttributeRefreshCommon(self, pPanel, eAttrType, eInfoWndState) -> "VOID": ...


    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotSlotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None

    self.m_slotLeftRotBtnPress: "gui.CSlot" = None
    self.m_slotLeftRotBtnRelease: "gui.CSlot" = None
    self.m_slotRightRotBtnPress: "gui.CSlot" = None
    self.m_slotRightRotBtnRelease: "gui.CSlot" = None
    self.m_slotDragRotBtnPress: "gui.CSlot" = None
    self.m_slotDragRotBtnRelease: "gui.CSlot" = None
    self.m_slotDragRotMouseMove: "gui.CSlot" = None

    #! Variables
    self.m_rtAvatar: "CRectangle" = None
    self.m_rtEquipSlot = [None] * NTL_MAX_EQUIP_ITEM_SLOT  # was CRectangle[NTL_MAX_EQUIP_ITEM_SLOT]

    self.m_surIcon = [None] * NTL_MAX_EQUIP_ITEM_SLOT  # was CSurfaceGui[NTL_MAX_EQUIP_ITEM_SLOT]
    self.m_surFocusSlot = [None] * NTL_MAX_EQUIP_ITEM_SLOT  # was CSurfaceGui[NTL_MAX_EQUIP_ITEM_SLOT]
    self.m_arrFocusEffect = [None] * NTL_MAX_EQUIP_ITEM_SLOT  # was RwInt32[NTL_MAX_EQUIP_ITEM_SLOT]
    self.m_surDisableSlot = [None] * NTL_MAX_EQUIP_ITEM_SLOT  # was CSurfaceGui[NTL_MAX_EQUIP_ITEM_SLOT]
    self.m_surFritzSlot = [None] * NTL_MAX_EQUIP_ITEM_SLOT  # was CSurfaceGui[NTL_MAX_EQUIP_ITEM_SLOT]  # 내구도가 다한녀석들 표시.

    self.m_surPickedUp: "CSurfaceGui" = None
    self.m_nShowPickedUp: "RwInt32" = None

    self.m_nLSelectedSlotIdx: "RwInt32" = None
    self.m_nRSelectedSlotIdx: "RwInt32" = None
    self.m_nMouseOnIndex: "RwInt32" = None
    self.m_nPushDownIndex: "RwInt32" = None

    self.m_nDragRotX: "RwInt32" = None

    self.m_surCharacter: "CSurfaceGui" = None
    self.m_texCharacter: "gui.CTexture" = None

    self.m_pstbPCInfo = [None] * NUM_PCINFO  # was gui.CStaticBox[NUM_PCINFO]
    self.m_pstbPCInfoTitle = [None] * NUM_PCINFO  # was gui.CStaticBox[NUM_PCINFO]

    self.m_pstbPCCharacterTitle: "gui.CStaticBox" = None

    self.m_pstbStat = [None] * NUM_STAT  # was gui.CStaticBox[NUM_STAT]

    self.m_pstbBasicStat = [None] * NUM_BASIC_STAT  # was gui.CStaticBox[NUM_BASIC_STAT]
    self.m_pstbBasicStatTitle = [None] * NUM_BASIC_STAT  # was gui.CStaticBox[NUM_BASIC_STAT]

    self.m_pstbPhysicalCombatStat = [None] * NUM_COMBAT_STAT  # was gui.CStaticBox[NUM_COMBAT_STAT]
    self.m_pstbPhysicalCombatStatTitle = [None] * NUM_COMBAT_STAT  # was gui.CStaticBox[NUM_COMBAT_STAT]

    self.m_pstbEnergyCombatStat = [None] * NUM_COMBAT_STAT  # was gui.CStaticBox[NUM_COMBAT_STAT]
    self.m_pstbEnergyCombatStatTitle = [None] * NUM_COMBAT_STAT  # was gui.CStaticBox[NUM_COMBAT_STAT]

    self.m_pstbETCStat = [None] * NUM_ETC_STAT  # was gui.CStaticBox[NUM_ETC_STAT]
    self.m_pstbETCStatTitle = [None] * NUM_ETC_STAT  # was gui.CStaticBox[NUM_ETC_STAT]

    self.m_pstbDotDefenceStat = [None] * NUM_DOT_DEFENCE_STAT  # was gui.CStaticBox[NUM_DOT_DEFENCE_STAT]
    self.m_pstbDotDefenceStatTitle = [None] * NUM_DOT_DEFENCE_STAT  # was gui.CStaticBox[NUM_DOT_DEFENCE_STAT]

    self.m_pbtnLeftRot: "gui.CButton" = None
    self.m_pbtnRightRot: "gui.CButton" = None
    self.m_pbtnDragRot: "gui.CButton" = None

    self.m_pCbbCharTitle: "gui.CComboBox" = None
    self.m_slotCharTitleSelected: "gui.CSlot" = None
    self.m_slotTitleComboHighlighted: "gui.CSlot" = None
    self.m_slotTitleComboMouseLeave: "gui.CSlot" = None
    self.m_slotTitleComboListToggled: "gui.CSlot" = None

    # per-title stat effect text, shown via the shared InfoWndManager tooltip while hovering the dropdown
    dict m_mapTitleEffectText

    self.m_pstbBattleAttrTitle: "gui.CStaticBox" = None
    self.m_pnlBattleAttribute: "gui.CPanel" = None
    self.m_pnlBattleAttributeDefense: "gui.CPanel" = None



    self.m_pSelf: "gui.CDialog" = None

    self.m_sBattleAttr: "stINFOWND_BATTLEATTR" = None

    self.m_slotWeaponMouseEnter: "gui.CSlot" = None
    self.m_slotWeaponMouseLeave: "gui.CSlot" = None
    self.m_slotArmorMouseEnter: "gui.CSlot" = None
    self.m_slotArmorMouseLeave: "gui.CSlot" = None

    # weight bar ("stdbLimitShame" in StatusWnd.frm). Its surfaces aren't in StatusWnd.srf
    # so they're cut out of the status window texture in code
    self.m_pnlWeight: "gui.CPanel" = None
    self.m_pstbWeightTitle: "gui.CStaticBox" = None
    self.m_pstbWeightCurrent: "gui.CStaticBox" = None
    self.m_pstbWeightSlash: "gui.CStaticBox" = None
    self.m_pstbWeightMax: "gui.CStaticBox" = None
    self.m_pstbWeightRate: "gui.CStaticBox" = None
    self.m_surWeightBack: "gui.CSurface" = None
    self.m_surWeightGreen: "gui.CSurface" = None
    self.m_surWeightRed: "gui.CSurface" = None
    self.m_slotWeightMouseEnter: "gui.CSlot" = None
    self.m_slotWeightMouseLeave: "gui.CSlot" = None


    # public:  (we are all consenting adults here)

    def SetCharTitleText(self) -> None: ...
    def SelectCharTitle(self, uiIndex) -> None: ...
    def UpdateCharTitle(self, uiIndex, bDelete) -> None: ...

    # private:  (we are all consenting adults here)

    def LoadCharTitleCombo(self) -> None: ...

#
# \ingroup client
# \brief 스테이터스창의 명예 탭
class CStatusHonorTab:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def IsShow(self, arg1) -> "RwBool": ...

    #! Operation
    def Init(self) -> "VOID": ...
    def Create(self, pParent) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def UpdateUI(self) -> "VOID": ...
    def Refresh(self, arg1) -> "VOID": ...
    def Show(self, bShow) -> "VOID":
        m_pSelf.Show( bShow )
        m_pBtnExpandHonor.Show( False )
        m_pBtnReduceHonor.Show( False )
        m_pHtmlHonor.Show( False )

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    def OnClickedBtnExpandHonor(self, pComponent) -> "VOID": ...
    def OnClickedBtnReduceHonor(self, pComponent) -> "VOID": ...
    def OnClickedBtnExpandRankBattle(self, pComponent) -> "VOID": ...
    def OnClickedBtnReduceRankBattle(self, pComponent) -> "VOID": ...

    # private:  (we are all consenting adults here)
    self.m_pSelf: "gui.CDialog" = None
    # CStatusHonorList*	m_pListHonor;

    self.m_pBtnExpandHonor: "gui.CButton" = None
    self.m_pBtnReduceHonor: "gui.CButton" = None
    self.m_pBtnExpandRankBattle: "gui.CButton" = None
    self.m_pBtnReduceRankBattle: "gui.CButton" = None

    self.m_bExpandHonor: "RwBool" = None
    self.m_bExpandRankBattle: "RwBool" = None

    self.m_slotClickedBtnExpandHonor: "gui.CSlot" = None
    self.m_slotClickedBtnReduceHonor: "gui.CSlot" = None
    self.m_slotClickedBtnExpandRankBattle: "gui.CSlot" = None
    self.m_slotClickedBtnReduceRankBattle: "gui.CSlot" = None

    self.m_pHtmlHonor: "gui.CHtmlBox" = None
    self.m_pHtmlRankBattle: "gui.CHtmlBox" = None

#
# \ingroup client
# \brief 스테이터스창의 Technic 탭
class CStatusTechnicTab:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def IsShow(self, arg1) -> "RwBool": ...

    #! Operation
    def Init(self) -> "VOID": ...
    def Create(self, pParent) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Show(self, bShow) -> "VOID":
        m_pSelf.Show( bShow )

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    def UpdateUI(self, arg1) -> "VOID": ...
    def Refresh(self, pNotify) -> "VOID": ...

    def OnClickedBtnExpandHoipoiMix(self, pComponent) -> "VOID": ...
    def OnClickedBtnReduceHoipoiMix(self, pComponent) -> "VOID": ...

    # private:  (we are all consenting adults here)
    self.m_pSelf: "gui.CDialog" = None

    self.m_pBtnExpandHoipoiMix: "gui.CButton" = None
    self.m_pBtnReduceHoipoiMix: "gui.CButton" = None

    self.m_bHoipoiMixExpand: "bool" = None

    self.m_pHoipoiMixDlg: "gui.CDialog" = None

    self.m_slotClickedBtnExpandHoipoiMix: "gui.CSlot" = None
    self.m_slotClickedBtnReduceHoipoiMix: "gui.CSlot" = None

    self.m_pStbMixLevel: "gui.CStaticBox" = None
    self.m_pStbMixLevelData: "gui.CStaticBox" = None
    self.m_pStbMixExp: "gui.CStaticBox" = None
    self.m_pStbMixExpData: "gui.CStaticBox" = None
    self.m_pPgbExpData: "gui.CProgressBar" = None

    self.m_pStbNormalMix: "gui.CStaticBox" = None
    self.m_pStbNormalRequireGuide: "gui.CStaticBox" = None
    self.m_pHtmlNormalGuide: "gui.CHtmlBox" = None

    self.m_pStbSpecialMix: "gui.CStaticBox" = None
    self.m_pStbSpecialRequireGuide: "gui.CStaticBox" = None
    self.m_pHtmlSpecialGuide: "gui.CHtmlBox" = None

class CStatusWindowGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enum
    class TAB(IntEnum):
        TAB_AVATAR = auto()
        TAB_HONOR = auto()
        TAB_TECHNIC = auto()

    #! Contructor & Destructor
    def __init__(self, arg1): ...
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def UpdateBeforeCamera(self, fElapsed) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # private:  (we are all consenting adults here)
    #! Implements
    def SetBasicUISetting(self, arg1) -> "VOID": ...

    def SelectTab(self, nIndex) -> "VOID": ...

    #! Callbacks
    def OnClickedExit(self, pComponent) -> "VOID": ...
    def OnSelectedTab(self, nSelectIndex, nPreviousIndex) -> "VOID": ...
    def OnAbsolulteClick(self, key) -> "VOID": ...
    def OnClickedHelp(self, pComponent) -> "VOID": ...

    self.m_slotSelectTab: "gui.CSlot" = None
    self.m_slotExit: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_ptabStatus: "gui.CTabButton" = None
    self.m_pbtnExit: "gui.CButton" = None

    self.m_pBtnHelp: "gui.CButton" = None
    self.m_slotHelp: "gui.CSlot" = None

    self.m_pAvatarTab: "CStatusAvatarTab" = None
    self.m_pHonorTab: "CStatusHonorTab" = None
    self.m_pTechnicTab: "CStatusTechnicTab" = None

    self.m_nCurrentTab: "RwInt32" = None

# #endif//__STATUS_WINDOW_GUI_H__
