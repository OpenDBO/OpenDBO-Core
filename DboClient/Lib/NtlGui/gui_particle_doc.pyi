# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particle_doc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particle_doc.h` (286 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: gui_particle_doc.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 10. 7 ( last update : 2008. 10. 15 )
# Abstract		:
#
# Desc          :
# CParticleDoc
# |
# std::map ( CParticleGroup - CParticleGroup - CParticleGroup .. )
# |
# std::map ( CParticleItem - CParticleItem - CParticleItem .. )

# #ifndef _GUI_PARTICLE_DOC_H_  (preprocessor? i barely know her)
_GUI_PARTICLE_DOC_H_ = True

START_GUI

NAME_BUFFER_SIZE = 32

@dataclass  # was a struct
class SNTL_COMMON:
    self.fLifeTime: "float" = None
    self.nLimit: "int" = None

    def __init__(self):
        fLifeTime = 0.0
        nLimit = 0

@dataclass  # was a struct
class SNTL_EMITTER:
    self.v2dPos: "RwV2d" = None
    self.fEmissivity: "float" = None
    self.fLifeMin: "float" = None
    self.fLifeMax: "float" = None
    self.fVelMin: "float" = None
    self.fVelMax: "float" = None
    self.v2dEmitDir: "RwV2d" = None
    self.fEmitAngle: "float" = None
    self.fRotRateMin: "float" = None
    self.fRotRateMax: "float" = None
    self.fScaleMin: "float" = None
    self.fScaleMax: "float" = None
    self.rgbaMin: "RwRGBA" = None
    self.rgbaMax: "RwRGBA" = None
    self.acSurfaceFile = [None] * NAME_BUFFER_SIZE  # was char[NAME_BUFFER_SIZE]
    self.acSurfaceName = [None] * NAME_BUFFER_SIZE  # was char[NAME_BUFFER_SIZE]

    def __init__(self):
        v2dPos.x = 0.0
        v2dPos.y = 0.0
        fEmissivity = 0.0
        fLifeMin = 0.0
        fLifeMax = 0.0
        fVelMin = 0.0
        fVelMax = 0.0
        v2dEmitDir.x = 0.0
        v2dEmitDir.y = 0.0
        fEmitAngle = 0.0
        fRotRateMin = 0.0
        fRotRateMax = 0.0
        fScaleMin = 0.0
        fScaleMax = 0.0
        rgbaMin.red = 255
        rgbaMin.green = 255
        rgbaMin.blue = 255
        rgbaMin.alpha = 255
        rgbaMax.red = 255
        rgbaMax.green = 255
        rgbaMax.blue = 255
        rgbaMax.alpha = 255
        memset( acSurfaceFile, 0, len( char ) * NAME_BUFFER_SIZE )
        memset( acSurfaceName, 0, len( char ) * NAME_BUFFER_SIZE )

@dataclass  # was a struct
class SNTL_EMITTER_BOX(SNTL_EMITTER):
    self.nWidth: "RwInt32" = None
    self.nHeight: "RwInt32" = None

    def __init__(self):
        nWidth = 10
        nHeight = 10

@dataclass  # was a struct
class SNTL_GRAVITY:
    self.v2dGravity: "RwV2d" = None
    self.fWeight: "float" = None

    def __init__(self):
        v2dGravity.x = 0.0
        v2dGravity.y = 0.0
        fWeight = 0.0

@dataclass  # was a struct
class SNTL_COLOR:
    self.uRed: "char" = None
    self.uGreen: "char" = None
    self.uBlue: "char" = None
    self.uAlpha: "char" = None
    self.bRed: "BOOL" = None
    self.bGreen: "BOOL" = None
    self.bBlue: "BOOL" = None
    self.bAlpha: "BOOL" = None

    def __init__(self):
        uRed = 255
        uGreen = 255
        uBlue = 255
        uAlpha = 255
        bRed = False
        bGreen = False
        bBlue = False
        bAlpha = False

SCtrlPoint = object  # forward declaration (python: "what is a forward declaration")

class CValueItem:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def AddValue(self, strKey, strValue) -> "BOOL": ...
    def AddValue(self, strKey, nValue) -> "BOOL": ...
    def AddValue(self, strKey, fValue) -> "BOOL": ...
    def RemoveValue(self, strKey) -> "BOOL": ...

    def GetValue(self, strKey, nValue) -> "BOOL": ...
    def GetValue(self, strKey, v2dValue) -> "BOOL": ...
    def GetValue(self, strKey, fValue) -> "BOOL": ...
    def GetValue(self, strKey, colorValue) -> "BOOL": ...
    def GetValue(self, strKey, fValue1, fValue2) -> "BOOL": ...
    def GetValue(self, strKey, nValue1, nValue2) -> "BOOL": ...
    def GetValue(self, strKey, uValue) -> "BOOL": ...
    def GetValue(self, strKey, uValue1, uValue2, uValue3, uValue4) -> "BOOL": ...
    def GetValue(self, strKey, strValue) -> "BOOL": ...
    def GetValue(self, strKey, pBuffer, nBufferSize) -> "BOOL": ...
    def GetValue(self, strKey, pBuffer, nBufferSize) -> "BOOL": ...

    def SetName(self, strName) -> None: ...
    def SetType(self, strType) -> None: ...

    def GetName(self) -> "str": ...
    def GetType(self) -> "str": ...

    def GetSize(self) -> "int": ...

    def Clear(self) -> None: ...

    VALUEMAP = dict
    self.m_mapValue: "VALUEMAP" = None  #/< 데이타를 가지고 있는 맵

    # protected:  (we are all consenting adults here)

    self.m_strName: "str" = None
    self.m_strType: "str" = None

class CParticleItem:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    class eItemType(IntEnum):
        ITEM_COMMON = auto()
        ITEM_EMITTER = auto()
        ITEM_GRAVITY = auto()
        ITEM_COLOR = auto()
        ITEM_PATH = auto()

        ITEM_NUMS = auto()
        INVALID_ITEM = 0xFF

    def SetName(self, strName) -> None: ...
    def GetName(self) -> "str": ...

    def AddValue(self, eType, strKey, strValue) -> "BOOL": ...
    def RemoveValue(self, eType, strKey) -> "BOOL": ...
    def GetValueItem(self, eType) -> "CValueItem": ...

    def SetValueItemName(self, eType, strName) -> "BOOL": ...
    def SetValueItemType(self, eType, strType) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    self.m_strName: "str" = None

    self.m_itemValue = [None] * ITEM_NUMS  # was CValueItem[ITEM_NUMS]

class CParticleGroup:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetName(self) -> "str": ...
    def SetName(self, strName) -> None: ...

    def GetSize(self) -> "int": ...

    def AddParticle(self, parname) -> "CParticleItem": ...
    def GetParticle(self, parname) -> "CParticleItem": ...
    def GetReplaceItemKey(self, parname, replacename) -> "CParticleItem": ...

    def DelParticle(self, parname) -> "BOOL": ...

    def GetFirstParticle(self) -> "CParticleItem": ...
    def GetNextParticle(self) -> "CParticleItem": ...
    def GetCurrentParticle(self) -> "CParticleItem": ...

    # public:  (we are all consenting adults here)
    MAPPARTICLE = dict
    MAPPARTICLEIT = dict.iterator
    self.m_mapParticle: "MAPPARTICLE" = None
    self.m_itCurrent: "MAPPARTICLEIT" = None

    self.m_strGroupName: "str" = None

class CParticleDoc:
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # File Interface
    # public:  (we are all consenting adults here)
    def RegisterHandler(self) -> None: ...

    def Load(self, filename) -> None: ...
    def LoadFromPack(self, filename) -> None: ...
    def Save(self, filename) -> None: ...

    def Clear(self) -> None: ...

    # Edit Interface
    # public:  (we are all consenting adults here)
    def AddParticleGroup(self, groupname) -> "CParticleGroup": ...
    def AddParticle(self, groupname, parname) -> "CParticleItem": ...
    def DelParticleGroup(self, groupname) -> "BOOL": ...
    def DelParticle(self, groupname, parname) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def GetParticleGroup(self, pGroupName) -> "CParticleGroup": ...
    def GetReplaceGroupKey(self, pGroupName, pReplaceName) -> "CParticleGroup": ...

    # Iterator
    # public:  (we are all consenting adults here)
    def GetFirstGroup(self) -> "CParticleGroup": ...
    def GetNextGroup(self) -> "CParticleGroup": ...
    def GetCurrentGroup(self) -> "CParticleGroup": ...

    def GetInstance(self) -> "CParticleDoc":
        instance: "CParticleDoc" = None
        return &instance

    # protected:  (we are all consenting adults here)
    def __init__(self): ...

    def ParseGroupHandler(self, pLineBuffer) -> "BOOL": ...
    def ParseParticleHandler(self, pLineBuffer) -> "BOOL": ...
    def ParseEmitterHandler(self, pLineBuffer) -> "BOOL": ...
    def ParseAffectorHandler(self, pLineBuffer) -> "BOOL": ...
    def ParsePathHandler(self, pLineBuffer) -> "BOOL": ...

    self.m_pCurrentGroup: "CParticleGroup" = None
    self.m_pCurrentItem: "CParticleItem" = None
    self.m_byCurrentValueType: "BYTE" = None

    # protected:  (we are all consenting adults here)
    # 주어진 키워드에 따라서 호출될 핸들러 함수들을 미리 정의한다.
    # typedef BOOL (CParticleDoc::*ParsingCall)(char*)
    HMapHandler = dict
    self.m_hmapHandler: "HMapHandler" = None

    MAPGROUP = dict
    MAPGROUPIT = dict.iterator
    self.m_mapGroup: "MAPGROUP" = None
    self.m_itCurrent: "MAPGROUPIT" = None

def GetParticleDoc() -> "CParticleDoc":
    return CParticleDoc.GetInstance()

END_GUI

# #endif
