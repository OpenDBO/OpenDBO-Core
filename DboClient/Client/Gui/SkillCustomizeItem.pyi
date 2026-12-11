# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillCustomizeItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SkillCustomizeItem.h` (201 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: SkillCustomizeItem.h
# Desc: SkillCustomize
#
# 2008.11.5 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __SKILL_CUSTOMIZE_ITEM_H__  (preprocessor? i barely know her)
__SKILL_CUSTOMIZE_ITEM_H__ = True

from SurfaceGui import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

CNtlSobIcon = object  # forward declaration (python: "what is a forward declaration")
CNtlSobSkillAttr = object  # forward declaration (python: "what is a forward declaration")
CSkillCustomizeSkillItem = object  # forward declaration (python: "what is a forward declaration")
CSkillCustomizeParser = object  # forward declaration (python: "what is a forward declaration")
sTBLDAT = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class stSkillUpgradeInfo:
    def __init__(self, arg1):
        Init()

    def Init(self, arg1) -> "VOID":
        bLearn = False
        bMaster = False
        bSelfLearnEnable = False
        byCurrentLevel = 0
        uiNeedSP = 0
        bSPOK = False
        RequireSkillIdx1 = INVALID_TBLIDX
        bSkill1OK = False
        RequireSkillIdx2 = INVALID_TBLIDX
        bSkill2OK = False
        byRequreAvatarLevel = 0
        bAvatarLevelOK = False
        bMasteryOK = True
        bClassOK = True

    def IsEnableLearn(self, arg1) -> "RwBool":
        return ( bSPOK and bSkill1OK and bSkill2OK and bAvatarLevelOK and bMasteryOK and bClassOK )

    self.bLearn: "RwBool" = None
    self.bMaster: "RwBool" = None
    self.bSelfLearnEnable: "RwBool" = None
    self.byCurrentLevel: "RwUInt8" = None

    self.uiNeedSP: "RwUInt32" = None
    self.bSPOK: "RwBool" = None
    self.RequireSkillIdx1: "TBLIDX" = None
    self.bSkill1OK: "RwBool" = None
    self.RequireSkillIdx2: "TBLIDX" = None
    self.bSkill2OK: "RwBool" = None
    self.byRequreAvatarLevel: "RwUInt8" = None
    self.bAvatarLevelOK: "RwBool" = None
    self.bMasteryOK: "RwBool" = None
    self.bClassOK: "RwBool" = None

class CSkillCustomizeItem:
    # public:  (we are all consenting adults here)
    #! Enumration
    class ICONSTATE(IntEnum):
        STATE_NONE = auto()
        STATE_CLICK = auto()
        STATE_CLICK_BUT_OUTSIDE = auto()
    #! Constructor & Destructor
    def __init__(self, pParsedItem): ...
    def __del__(self, arg1): ...

    #! Operation
    def Update(self, fElapsed) -> "VOID": ...

    def SetInitSkill(self, arg1) -> "VOID": ...
    def SetInitSkillOne(self, arg1) -> "VOID": ...
    def SetSobIcon(self, pSobIcon, pData) -> "VOID": ...
    def SetRPType(self, pSobSkillAttr) -> "VOID": ...
    def CheckSkillUpgrade(self, arg1) -> "VOID": ...

    def Show(self, bShow) -> "VOID": ...
    def SetAlpha(self, byAlpha) -> "VOID": ...
    def SetColor(self, byRed, byGreen, byBlue) -> "VOID": ...
    def SetActive(self, bActive) -> "VOID": ...

    def CoolTimeEffect(self, bStart) -> "VOID": ...
    def SelectEffect(self, bStart) -> None: ...
    def ClickEffect(self, bPush, bStillPush=True) -> "VOID": ...
    def ShowPickedUp(self, bShow) -> "VOID": ...

    def GetBottomPos(self, arg1) -> "RwInt32": ...

    #/ woosungs_test 20090730
    def IsUpgradeble(self) -> "RwBool": ...
    def IsTrainableSkill(self) -> "RwBool": ...
    def IsSelfTrainableSkill(self) -> "RwBool": ...
    def IsCanResetSkill(self) -> "RwBool": ...

    def SetLearnAbleSkillBack(self, bActive) -> None: ...

    def CanSelect(self) -> "bool": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def ShowSkillInfownd(self, bShow) -> "VOID": ...
    def ShowSPInfownd(self, bShow) -> "VOID": ...

    #! Callback
    def OnIconMouseUp(self, key) -> "VOID": ...
    def OnIconMouseDown(self, key) -> "VOID": ...
    def OnIconMouseEnter(self, pComponent) -> "VOID": ...
    def OnIconMouseLeave(self, pComponent) -> "VOID": ...
    def OnIconPaint(self, arg1) -> "VOID": ...
    def OnIconMove(self, nOldX, nOldY) -> "VOID": ...

    def OnSPButtonEnter(self, pComponent) -> "VOID": ...
    def OnSPButtonLeave(self, pComponent) -> "VOID": ...
    def OnSPButtonClick(self, pComponent) -> "VOID": ...
    def OnRPButtonClick(self, pComponent) -> "VOID": ...

    self.m_slotIconMouseUp: "gui.CSlot" = None
    self.m_slotIconMouseDown: "gui.CSlot" = None
    self.m_slotIconMouseEnter: "gui.CSlot" = None
    self.m_slotIconMouseLeave: "gui.CSlot" = None
    self.m_slotIconPaint: "gui.CSlot" = None
    self.m_slotIconMove: "gui.CSlot" = None

    self.m_slotSPButtonEnter: "gui.CSlot" = None
    self.m_slotSPButtonLeave: "gui.CSlot" = None
    self.m_slotSPButtonClick: "gui.CSlot" = None
    self.m_slotRPButtonClick: "gui.CSlot" = None

    #! Variables
    self.m_eLClickIcon: "ICONSTATE" = None
    self.m_eRClickIcon: "ICONSTATE" = None
    self.m_bPushDownIcon: "RwBool" = None

    self.m_fRightClickTime: "RwReal" = None  # 오른쪽 버튼 눌렀을때의 시간. RPBonus적용

    self.m_CoolTimeEffect: "gui.CRadarEffect" = None
    self.m_surRPType: "CSurfaceGui" = None
    self.m_surFocusEffect: "CSurfaceGui" = None
    self.m_surPickedUp: "CSurfaceGui" = None
    self.m_pflaSelectEffect: "gui.CFlash" = None

    self.m_surLearnAbleEffect: "CSurfaceGui" = None
    self.m_surNotResetSkillEffect: "CSurfaceGui" = None

    self.m_bUpgradable: "RwBool" = None

    self.m_pSobIcon: "CNtlSobIcon" = None
    self.m_pItem: "CSkillCustomizeSkillItem" = None

    self.m_stSkillUpgradeInfo: "stSkillUpgradeInfo" = None  # 업그레이드 정보. (Infownd용 데이터)

class CSkillCustomizeItemGroup:
    # public:  (we are all consenting adults here)
    #! Type
    MAP_SKILL_ITEM = dict
    MAP_SKILL_ITEM_ITER = dict.iterator

    #! Constructor & Destructor
    def __init__(self, pParent, pScrollBar): ...
    def __del__(self, arg1): ...

    def GenerateSkillItem(self, szFileName, flagClass) -> "VOID": ...
    def ClearSkillItem(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def Show(self, bShow) -> "VOID": ...
    def SetInitSkill(self, arg1) -> "VOID": ...
    def SetInitSkillOne(self, SkillId) -> "VOID": ...
    def SetSkillItem(self, uiBaseSkillIndex, pSobIcon, pData) -> "VOID": ...
    def SetRPType(self, uiBaseSkillIndex, pSobSkillAttr) -> "VOID": ...
    def CheckUpgradebleSkill(self, arg1) -> "VOID": ...
    def CheckSkillGroupShowAndSize(self, arg1) -> "VOID": ...  # 현재 스킬이 보여지는 만큼 라인 Show, 사이즈 조절.

    def SetOffset(self, nYOffset) -> "VOID": ...
    def CalcScrollBar(self, arg1) -> "VOID": ...

    def HidePickedUp(self, arg1) -> "VOID": ...
    def CoolingEffectProc(self, uiBasetblidx, bStart) -> "VOID": ...
    def SelectEffectProc(self, uiBasetblidx, bStart) -> None: ...

    def GetClassFlag(self, arg1) -> "RwUInt32":
        return m_flagClass

    #/ woosungs_test 20090730
    def IsExistUpgradebleSkill(self) -> "RwBool": ...
    def IsExistTrainableSkill(self) -> "RwBool": ...
    def IsExistSelfTrainableSkill(self) -> "RwBool": ...

    # private:  (we are all consenting adults here)
    self.m_pDialog: "gui.CDialog" = None
    self.m_pScrollBar: "gui.CScrollBar" = None
    self.m_pParser: "CSkillCustomizeParser" = None

    self.m_rtOriginal: "CRectangle" = None
    self.m_flagClass: "RwUInt32" = None

    self.m_mapSkillItem: "MAP_SKILL_ITEM" = None

# #endif
