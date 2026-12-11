# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEquipItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEquipItem.h` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLEquipItem
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2006. 11. 6.
# Abstract		: NTL PLEquipItem
#
# Desc         :
#
# #ifndef _NTL_PL_EQUIP_ITEM_  (preprocessor? i barely know her)
_NTL_PL_EQUIP_ITEM_ = True

from NtlPLItem import *  # noqa: F403 (it is fine)
from NtlDefaultItemData import *  # noqa: F403 (it is fine)

EQUIP_ITEM_LIST = list
EQUIP_ITEM_LIST_ITER = list.iterator

DEFAULT_ITEM_MAP = dict
DEFAULT_ITEM_MAP_ITER = dict.iterator

@dataclass  # was a struct
class SEquipItemScheduleResInfo:
    self.uiClass: "RwUInt32" = None
    self.uiRace: "RwUInt32" = None
    self.uiGender: "RwUInt32" = None
    self.uiHeadType: "RwUInt32" = None
    self.uiFaceType: "RwUInt32" = None
    self.uiSkinColorType: "RwUInt32" = None
    self.uiHeadColorType: "RwUInt32" = None
    self.bIsAdult: "RwBool" = None

    self.bApplyedFace: "RwBool" = None
    self.bApplyedHead: "RwBool" = None


    def __init__(self, FALSE):
        pass

class CNtlPLEquipItem:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_listItem: "EQUIP_ITEM_LIST" = None  # 현재 장착된 Item의 list
    self.m_mapDefaultItem: "DEFAULT_ITEM_MAP" = None  # Default Body Item

    self.m_pOwner: "CNtlPLCharacter" = None  # 소유자
    self.m_sScheduleResInfo: "SEquipItemScheduleResInfo" = None  # ResLoad가 될 때 적용

    self.m_fFaceTexAniDefaultChangeTime: "RwReal" = None  # Face Texture Change Delay Time Default
    self.m_fFaceTexAniChangeTime: "RwReal" = None  # Face Texture Change Delay Time
    self.m_fFaceTexAniDisplayTime: "RwReal" = None  # Face Texture Display Delay Time

    self.m_fFaceTexAniCounter: "RwReal" = None  # Face Time 용 counter
    self.m_iFaceTexAniNum: "RwInt32" = None  # Current Face Texture

    self.m_pFaceTexture = [None] * 2  # was RwTexture[2]  # Face Texture;
    self.m_pBaseFaceTexture: "RwTexture" = None  # Base Face
    self.m_pHeadTexture: "RwTexture" = None  # Head Texture(Namek)

    self.m_bFaceChange: "RwBool" = None  # 얼굴 텍스쳐 변화 유무 플래그

    # private:  (we are all consenting adults here)
    def SetDefItem(self, pItem, uiEquip) -> None: ...

    def SetChangeDefHeadItem(self, eClassGenderType, uiHeadType, uiColorType) -> "RwBool": ...
    def SetChangeDefFaceItem(self, eClassGenderType, uiFaceType, uiColorType) -> "RwBool": ...
    def SetChangeDefBodyItem(self, eClassGenderType, uiEquip, uiColorType) -> "RwBool": ...

    def SetApplyHeadData(self, pItem) -> None: ...

    def AddItem(self, _eIEST) -> None: ...
    def RemoveItem(self, _eIEST) -> None: ...

    # public:  (we are all consenting adults here)
    def SetOwner(self, pOwner) -> None:
        m_pOwner = pOwner
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...

    def AddItem(self, pItem, bAttach=True) -> None: ...
    def RemoveItem(self, pItem) -> None: ...
    def AddCItem(self, _pItem, bAttach, _CBitSet) -> None: ...
    def RemoveCItem(self, _pItem, _CBitSet) -> None: ...

    def SetCullFlags(self, uiFlag, bCulled) -> None: ...
    def SetCullFlags(self, uiFlag) -> None: ...

    def GetDefItem(self, uiEquip) -> "CNtlPLItem": ...

    def GetEquipItemList(self) -> "EQUIP_ITEM_LIST":
        return &m_listItem
    def GetDefaultItemList(self) -> "DEFAULT_ITEM_MAP":
        return &m_mapDefaultItem

    def RenderToTexture(self) -> "RwBool": ...
    def SetDefItemAlpha(self, byValue) -> None: ...
    def SetDefItemWeightAlpha(self, fWeightValue) -> None: ...
    def SetDefItemColor(self, byRed, byGreen, byBlue) -> None: ...
    def SetDefItemAddColor(self, byRed, byGreen, byBlue) -> None: ...
    def SetDefItemVisible(self, bVisible) -> None: ...

    def Create(self, uiClass, uiRace, uiGender, uiHeadType, uiFaceType, uiSkinColorType, uiHeadColorType, bIsAdult) -> "RwBool": ...

    def SetApplyFaceData(self, pItem) -> None: ...
    def SetChangeFaceEnable(self, bEnable) -> None: ...  #/< 얼굴 텍스쳐 변경 유무를 설정한다.
    def SetToonEdgeVisibility4CurEquipItem(self, _Visibility) -> "VOID": ...
    def SetSimpleMaterial(self, _SimpleMaterial) -> None: ...
    def SetPetrifyMaterial(self, _PetrifyFlag) -> "VOID": ...

# #endif
