# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SlotGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SlotGui.h` (188 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CSlotGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 8. 1
#
# Desc			: Slot을 표현하기 위한 클래스

# pragma once: Python only imports a module once, so this is now a feature

from NtlItem import *  # noqa: F403 (it is fine)
from rectangle import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)
from gui_staticbox import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)


CNtlSobItem = object  # forward declaration (python: "what is a forward declaration")
CNtlSobItemAttr = object  # forward declaration (python: "what is a forward declaration")
CNtlSobBuff = object  # forward declaration (python: "what is a forward declaration")

sTBLDAT = object  # forward declaration (python: "what is a forward declaration")
sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sSKILL_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sHTB_SET_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sITEM_OPTION_TBLDAT = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#	CSlotGui : Slot의 Display를 정의
#////////////////////////////////////////////////////////////////////////

# Slot display style
SDS_NONE = 0x00000000
SDS_COUNT = 0x00000001 ///< Display number
SDS_LOCK = 0x00000002 ///< Use prohibited image
SDS_DISABLE = 0x00000004 ///< Use images that are not available because the current conditions are not right


class CSlotGui:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParent, iOwnerDialog, dwSlotStyle=SDS_NONE) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def Clear(self) -> "VOID": ...

    def SetIcon(self, pcIconName) -> "RwBool": ...

    def SetSize(self, iSize) -> "VOID": ...
    def SetAlpha(self, byAlpha) -> "VOID": ...
    def SetParentPosition(self, iX, iY) -> "VOID": ...
    def SetPosition_fromParent(self, iX, iY) -> "VOID": ...

    def GetX_fromParent(self) -> "RwInt32": ...
    def GetY_fromParent(self) -> "RwInt32": ...
    def GetParentX(self) -> "RwInt32": ...
    def GetParentY(self) -> "RwInt32": ...

    def GetWidth(self) -> "RwInt32": ...
    def GetHeight(self) -> "RwInt32": ...


    def SetClippingRect(self, rtClipping) -> "VOID": ...
    def SetClippingMode(self, bMode) -> "VOID": ...

    def GetTexture(self) -> "gui.CTexture": ...
    def GetOwnerDialog(self) -> "RwUInt32": ...

    def SetCount(self, iCount) -> "VOID": ...
    def GetCount(self) -> "RwUInt32": ...

    def ClickEffect(self, bClick) -> "VOID": ...
    def ShowDisable(self, bShow) -> "VOID": ...
    def ShowLock(self, bShow) -> "VOID": ...

    def IsShowDisable(self) -> "RwBool": ...
    def IsShowLock(self) -> "RwBool": ...
    def IsClippingMode(self) -> "RwBool": ...
    def PtInRect(self, iX, iY) -> "RwBool": ...

    def Paint(self, bRenderTop=False) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pCount: "gui.CStaticBox" = None

    self.m_srfIcon: "CSurfaceGui" = None
    self.m_srfLock: "CSurfaceGui" = None
    self.m_srfDisable: "CSurfaceGui" = None

    self.m_dwSlotStyle: "DWORD" = None
    self.m_uiOwnerDialog: "RwUInt32" = None

    self.m_iParentX: "RwInt32" = None  #/< 부모 윈도우의 X 위치
    self.m_iParentY: "RwInt32" = None  #/< 부모 윈도우의 Y 위치

    self.m_iX_fromParent: "RwInt32" = None
    self.m_iY_fromParent: "RwInt32" = None

    self.m_iWidth: "RwInt32" = None
    self.m_iHeight: "RwInt32" = None

    self.m_bClipping: "RwBool" = None
    self.m_bShowLock: "RwBool" = None
    self.m_bShowDisable: "RwBool" = None

    self.m_uiStackCount: "RwUInt32" = None  #/< 갯수



#////////////////////////////////////////////////////////////////////////
#	CRegularSlotGui : 일반적인 Slot 데이터 정의
#////////////////////////////////////////////////////////////////////////

class eREGULAR_SLOT_TYPE(IntEnum):
    REGULAR_SLOT_ITEM_NOT_IDENTIFICATION = auto()  #/< (Sob 아이템이 아닌)미확인 아이템
    REGULAR_SLOT_ITEM_TABLE = auto()  #/< Item Table상의 아이템
    REGULAR_SLOT_ITEM_SOB = auto()  #/< Sob Item
    REGULAR_SLOT_ITEM_SOB_NOT_IDENTIFICATION = auto()  #/< Sob 미확인 아이템
    REGULAR_SLOT_SKILL_TABLE = auto()  #/< Skill table의 스킬
    REGULAR_SLOT_SIMPLE_ICON = auto()  #/< 단순한 아이콘
    REGULAR_SLOT_HTBSKILL_TABLE = auto()  #/< HTB table의 HTB스킬

    INVALID_REGULAR_SLOT_TYPE = auto()


# Slot function flag
SFF_NONE = 0x00000000
SFF_USE_ITEM_OPTION_TABLE = 0x00000001 ///< Item option table을 사용한다(REGULAR_SLOT_ITEM_TABLE, REGULAR_SLOT_ITEM_SOB인 경우에만 적용)


class CRegularSlotGui(CSlotGui):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParent, iOwnerDialog, eSlotType, uiSlotStyle=SDS_NONE) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def Clear(self) -> "VOID": ...

    def SetIcon(self, uiSerial, uiCount=1) -> "RwBool": ...
    def SetIcon(self, pcText, uiCount=0) -> "RwBool": ...
    def SetIcon(self, eSlotType, uiSerial, uiCount=1) -> "RwBool": ...
    def SetIcon(self, eSlotType, pcText, uiCount=0) -> "RwBool": ...

    def SetCount(self, uiCount) -> "VOID": ...

    def SetPrice(self, uiPrice) -> "VOID": ...
    def GetPrice(self) -> "RwUInt32": ...

    def SetSerialType(self, eSlotType) -> "RwBool": ...
    def GetSerialType(self) -> "eREGULAR_SLOT_TYPE": ...

    def GetSerial(self) -> "RwUInt32": ...
    def GetSobItem(self) -> "CNtlSobItem": ...  #/< SobItem 정보를 반환한다.(Sob번호가 아니라면 NULL)
    def GetSobItemAttr(self) -> "CNtlSobItemAttr": ...  #/< SobItemAttr 정보를 반환한다.(Sob번호가 아니라면 NULL)
    def GetItemTable(self) -> "sITEM_TBLDAT": ...
    def GetSkillTable(self) -> "sSKILL_TBLDAT": ...
    def GetHTBSkillTable(self) -> "sHTB_SET_TBLDAT": ...
    def GetItemOptionTable(self) -> "sITEM_OPTION_TBLDAT": ...

    def IsOnlyUsableIcon(self) -> "RwBool": ...

    def Paint(self, bRenderTop=False) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_eSlotType: "eREGULAR_SLOT_TYPE" = None
    self.m_dwFunctionFlag: "DWORD" = None
    self.m_uiSerial: "RwUInt32" = None
    self.m_bOnlyUsableIcon: "RwBool" = None
    self.m_uiPrice: "RwUInt32" = None

    self.m_pSobItem: "CNtlSobItem" = None  #/< SobItem Information (NULL if not Sob)
    self.m_pSobItemAttr: "CNtlSobItemAttr" = None  #/< SobItemAttr 정보(Sob번호가 아니라면 NULL)
    self.m_pTBLDAT: "sTBLDAT" = None
    self.m_pITEM_OPTION_TBLDAT: "sITEM_OPTION_TBLDAT" = None
