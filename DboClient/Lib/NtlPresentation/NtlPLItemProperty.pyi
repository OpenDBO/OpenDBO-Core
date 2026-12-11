# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLItemProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLItemProperty.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_ITEM_PROPERTY_H__  (preprocessor? i barely know her)
__NTL_ITEM_PROPERTY_H__ = True

from NtlPLProperty import *  # noqa: F403 (it is fine)
from NtlAnimEventData import *  # noqa: F403 (it is fine)
from NtlPLItemData import *  # noqa: F403 (it is fine)
from NtlTypeAnimData import *  # noqa: F403 (it is fine)

# Item Flag들
ITEM_FLAG_APPLY_EMBLEM = 0x00000001

class CNtlPLItemProperty(CNtlPLProperty):
    # public:  (we are all consenting adults here)
    self.m_strVer: "int" = None  #/< Property File Version
    self.m_strItemDataPath: "str" = None  #/< Item Data File Path

    list m_vLinkEffect  #/< Link Effect의 리스트
    self.m_eventTrace: "SEventTrace" = None  #< Trajectory Effect Properties

    # protected:  (we are all consenting adults here)
    self.m_TypeMeshPath: "str" = None  #/< Item Mesh File Path
    self.m_TypeMeshFileName: "str" = None  #/< Item Mesh File Name(*.dff)

    self.m_TypeResType: "EItemResType" = None  #/< ResType
    self.m_TypeEquipSlotType: "EItemEquipSlotType" = None  #/< Equip Slot Type

    self.m_TypeAnimTable: "CNtlTypeAnimTable" = None  #/< Animation Table
    self.m_v3dAttachOffset: "RwV3d" = None  #/< Item Attach Offset

    self.m_bTraceEnableDefault: "RwBool" = None  #/< Whether or not the trajectory effect is displayed Default value

    self.m_UpgradeEffectProp: "SUpgradeEffectProperty" = None  #/< Upgrade Effect Related Properties

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 'ItemPropertyList.xml'에서 프로퍼티 목록들을 가져오는 함수
    def Load(self, pDoc, pNode) -> "RwBool": ...
    def Save(self, pDoc, pNode) -> "RwBool": ...

    def LoadScript(self, strFileName) -> "RwBool": ...  #/< XML Script 로드
    def SaveScript(self, strFileName) -> "RwBool": ...  #/< XML Script Save

    def SaveSerialize(self, sOut) -> None: ...  #/< Serialize에 데이터를 저장하는 함수
    def LoadSerialize(self, sIn) -> None: ...  #/< Serialize로부터 데이터를 가져오는 함수

    def GetAnimTable(self) -> "CNtlTypeAnimTable":  #/< AnimTable을 반환한다.
        return &m_TypeAnimTable

    def GetMeshFileName(self) -> "str":  #/< Get Mesh Name
        return m_TypeMeshFileName
    def SetMeshFileName(self, strName) -> None:  #/< Set Mesh Name
        m_TypeMeshFileName = strName

    def GetMeshPath(self) -> "str":  #/< Get Mesh Path
        return m_TypeMeshPath
    def SetMeshPath(self, strPath) -> None:  #/< Set Mesh Path
        m_TypeMeshPath = strPath

    def SetResType(self, eResType) -> None:
        m_TypeResType = eResType
    def GetResType(self) -> "EItemResType":
        return m_TypeResType

    def SetEquipSlotType(self, eEquipSlotType) -> None:
        m_TypeEquipSlotType = eEquipSlotType
    def GetEquipSlotType(self) -> "EItemEquipSlotType":
        return m_TypeEquipSlotType

    def SetAttachOffset(self, v3dOffset) -> None:  #/< Item의 Attach Offset값을 설정한다.
        m_v3dAttachOffset = v3dOffset
    def GetAttachOffset(self) -> "RwV3d":  #/< Item의 Attach Offset값을 반환한다.
        return m_v3dAttachOffset

    def SetTraceEnableDefault(self, bEnable) -> None:  #/< 궤적 표시 유무 Default값을 설정한다.
        m_bTraceEnableDefault = bEnable
    def GetTraceEnableDefault(self) -> "RwBool":  #/< 궤적 표시 유무 Default값을 반환한다.
        return m_bTraceEnableDefault

    def GetUpgradeEffectProperty(self) -> "SUpgradeEffectProperty":  #/< Upgrade Effect의 Property를 반환한다.
        return &m_UpgradeEffectProp

    # Flag 비교 함수들
    def IsApplyEmblem(self) -> "RwBool":  #/< Emblem 적용 아이템인지 반환한다.
        return (GetFlag() & ITEM_FLAG_APPLY_EMBLEM)

# #endif
