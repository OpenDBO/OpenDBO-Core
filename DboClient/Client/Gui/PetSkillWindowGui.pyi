# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PetSkillWindowGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/PetSkillWindowGui.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: PetSkillWindowGui.h
# Author		: agebreak
# Copyright	: (주)NTL
# Date			: 2007. 8. 16
# Abstract		: DBO Pet Skill Window Gui
#
# Desc         : Summon Pet의 Skill Window GUI를 표시하는 클래스
# : 변신 취소 UI도 여기서 같이 표시한다.

# pragma once: Python only imports a module once, so this is now a feature

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

CNtlSobIcon = object  # forward declaration (python: "what is a forward declaration")

SUMMON_PET_MAX_SKILL = 3

class CPetSkillWindowGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #/ 소환한 펫의 타입을 구별하기 위한 열거형
    class EPetType(IntEnum):
        E_PET_TYPE_SUMMON = 0x00000001
        E_PET_TYPE_ITEM = 0x00000002
        E_TRANSFORM_CANCEL = 0x00000004

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, pName): ...
    def __del__(self): ...

    def Init(self) -> None: ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, pMsg) -> None: ...

    def GetInstance(self) -> "CPetSkillWindowGui": ...
    def DeleteInstance(self) -> None: ...

    def AdjustDialog(self) -> None: ...  #/< UI의 위치를 결정한다.
    def SetPetID(self, uiSerialID, ePetType) -> None: ...  #/< 소환한 Pet의 Serial ID를 설정한다.
    def SetTransformCancel(self, bEnable) -> None: ...  #/< 변신 취소 아이콘을 표시한다.
    def UpdatePetInfo(self) -> None: ...  #/< pet의 정보를 Update하고 표시한다.

    def GetInfoFlag(self) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    def OnPaint(self, arg1) -> "VOID": ...
    def OnClickSummonCloseBtn(self, pComponent) -> "VOID": ...
    def OnClickItemCloseBtn(self, pComponent) -> "VOID": ...
    def OnClickSummonAttack(self, key) -> "VOID": ...  #/< 서먼펫의 어택버튼을 클릭한 경우
    def OnMouseDownSummonAttack(self, key) -> "VOID": ...  #/< 서먼펫의 어택버튼을 우쪽 버튼으로 누른경우 - 버튼의 이미지를 변경한다.
    def OnClickTransformCancel(self, pComponent) -> "VOID": ...
    def OnMouseEnter(self, pComponent) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseDialogLeave(self, pComponent) -> "VOID": ...

    def SetSkillIcon(self) -> None: ...  #/< 스킬 아이콘의 텍스쳐를 설정한다.
    def UpdateSkillIcon(self, fElapsedTime) -> None: ...  #/< 스킬 아이콘의 상태(쿨타임) 이펙트를 업데이트한다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CPetSkillWindowGui" = None

    self.m_pPnlSummonPetBack: "gui.CPanel" = None
    self.m_pPnlItemPetBack: "gui.CPanel" = None
    self.m_pPnlTransformCancelBack: "gui.CPanel" = None
    self.m_pBtnSummonClose: "gui.CButton" = None
    self.m_pBtnItemClose: "gui.CButton" = None
    self.m_pBtnSummonAttack: "gui.CButton" = None
    self.m_pBtnTransformCancel: "gui.CButton" = None

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotClickCloseBtn1: "gui.CSlot" = None
    self.m_slotClickCloseBtn2: "gui.CSlot" = None
    self.m_slotClickSummonAttack: "gui.CSlot" = None
    self.m_slotMouseDownSummonAttack: "gui.CSlot" = None
    self.m_slotClickTransformCancel: "gui.CSlot" = None
    self.m_slotMouseEnter: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseDialogLeave: "gui.CSlot" = None

    self.m_surFocus: "CSurfaceGui" = None  #/< Attack 버튼이 포커스를 가졌을때의 표시용 서페이스
    self.m_bVisibeFocus: "RwBool" = None

    self.m_surSummonSkill = [None] * SUMMON_PET_MAX_SKILL  # was CSurfaceGui[SUMMON_PET_MAX_SKILL]  #/< Summon Pet의 스킬 아이콘 서페이스
    self.m_CoolTimeEffect = [None] * SUMMON_PET_MAX_SKILL  # was gui.CRadarEffect[SUMMON_PET_MAX_SKILL]  #/< Summon Pet 스킬의 쿨타임 서페이스
    self.m_pSobSkillIcon = [None] * SUMMON_PET_MAX_SKILL  # was CNtlSobIcon[SUMMON_PET_MAX_SKILL]  #/< Summon Pet의 스킬 아이콘 객체

    self.m_uiSummonPetID: "RwUInt32" = None  #/< Summon Pet의 Serial ID
    self.m_uiItemPetID: "RwUInt32" = None  #/< Item Pet의 Serial ID
    self.m_uiInfoFlag: "RwUInt32" = None  #/< 무슨 정보들을 표시할지의 플래그

    self.m_surAttackBtnUp: "gui.CSurface" = None  #/< Attack 버튼의 원래 사이즈 서피스
    self.m_surAttackBtnDown: "gui.CSurface" = None  #/< Attack 버튼의 다운 사이즈 서피스
    self.m_surTransformNamek: "gui.CSurface" = None  #/< 나메크 변신 취소 아이콘
    self.m_surTransformSaiya: "gui.CSurface" = None  #/< 사이야인 변신 취소 아이콘
    self.m_surTransformMajin: "gui.CSurface" = None  #/< 마인 변신 취소 아이콘
