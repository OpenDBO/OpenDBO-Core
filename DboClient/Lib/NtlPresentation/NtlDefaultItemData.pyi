# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlDefaultItemData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlDefaultItemData.h` (212 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlPLItemProperty import *  # noqa: F403 (it is fine)
from NtlXmlDoc import *  # noqa: F403 (it is fine)


DEF_ITEM_XML_FILE = ".\\script\\DefaultItemList.XML"


class eRACE_GENDER_CLASS_TYPE(IntEnum):
    HUMAN_ADULT_MALE_FIGHTER = 0
    HUMAN_ADULT_MALE_MYSTIC = auto()
    HUMAN_ADULT_MALE_ENGINEER = auto()
    HUMAN_CHILD_MALE_FIGHTER = auto()
    HUMAN_CHILD_MALE_MYSTIC = auto()
    HUMAN_CHILD_MALE_ENGINEER = auto()
    HUMAN_ADULT_FEMALE_FIGHTER = auto()
    HUMAN_ADULT_FEMALE_MYSTIC = auto()
    HUMAN_ADULT_FEMALE_ENGINEER = auto()
    HUMAN_CHILD_FEMALE_FIGHTER = auto()
    HUMAN_CHILD_FEMALE_MYSTIC = auto()
    HUMAN_CHILD_FEMALE_ENGINEER = auto()

    NAMEK_ADULT_FIGHTER = auto()
    NAMEK_ADULT_MYSTIC = auto()
    NAMEK_CHILD_FIGHTER = auto()
    NAMEK_CHILD_MYSTIC = auto()

    MAJIN_ADULT_MALE_MIGHTY = auto()
    MAJIN_ADULT_MALE_WONDER = auto()
    MAJIN_CHILD_MALE_MIGHTY = auto()
    MAJIN_CHILD_MALE_WONDER = auto()
    MAJIN_ADULT_FEMALE_MIGHTY = auto()
    MAJIN_ADULT_FEMALE_WONDER = auto()
    MAJIN_CHILD_FEMALE_MIGHTY = auto()
    MAJIN_CHILD_FEMALE_WONDER = auto()

    RGCT_TOT_CNT = auto()
    RACE_GENDER_CLASS_TYPE_INVALID = auto()

class EClassGenderType(IntEnum):
    CLASS_GENDER_INVALID = auto()

    HUMAN_ADULT_MALE = auto()
    HUMAN_ADULT_FEMALE = auto()
    HUMAN_CHILD_MALE = auto()
    HUMAN_CHILD_FEMALE = auto()

    NAMEK_ADULT = auto()
    NAMEK_CHILD = auto()

    MAJIN_ADULT_MALE = auto()
    MAJIN_ADULT_FEMALE = auto()
    MAJIN_CHILD_MALE = auto()
    MAJIN_CHILD_FEMALE = auto()

CREATE_DEF_ITEM_HEAD = lambda EClassGenderType, HEAD_TYPE: (EClassGenderType << 16) | HEAD_TYPE
CREATE_DEF_ITEM_FACE = lambda EClassGenderType, FACE_TYPE: (EClassGenderType << 16) | FACE_TYPE

CREATE_DEF_ITEM_BODY = lambda EClassGenderType, COLOR_TYPE, ATTACH_SLOT: (EClassGenderType << 16) | (COLOR_TYPE << 8) | ATTACH_SLOT
CREATE_DEF_ITEM_TEX = lambda EClassGenderType, FACE_TYPE, SKIN_COLOR_TYPE: (EClassGenderType << 16) | (FACE_TYPE << 8) | SKIN_COLOR_TYPE

CREATE_DEF_ITEM_SKIN_COLOR = lambda EClassGenderType, SKIN_COLOR_TYPE: (EClassGenderType << 16) | SKIN_COLOR_TYPE
CREATE_DEF_ITEM_HEAD_COLOR = lambda EClassGenderType, HEAD_COLOR_TYPE: (EClassGenderType << 16) | HEAD_COLOR_TYPE

DEF_ITEM_START = 1
DEF_ITEM_END = 5

@dataclass  # was a struct
class SScouterAttachInfo:
    self.fScaleX: "RwReal" = None
    self.fScaleY: "RwReal" = None
    self.fScaleZ: "RwReal" = None

    self.fRotX: "RwReal" = None

    self.fOffsetX: "RwReal" = None
    self.fOffsetY: "RwReal" = None
    self.fOffsetZ: "RwReal" = None

    def __init__(self):
        fScaleY(1.),
    fScaleZ(1.),
    fRotX(0.0),
    fOffsetX(0.),
    fOffsetY(0.),
    def fOffsetZ(self, f):
        pass

MAP_CHAR_SKIN_TEX = dict
MAP_CHAR_SKIN_TEX_ITER = dict.iterator

DEF_ITEM_HEAD_COLOR_MAP = dict
DEF_ITEM_HEAD_COLOR_MAP_ITER = dict.iterator

DEF_ITEM_SKIN_COLOR_MAP = dict
DEF_ITEM_SKIN_COLOR_MAP_ITER = dict.iterator

DEF_ITEM_HEAD_KEY_NAME = dict
DEF_ITEM_HEAD_KEY_NAME_ITER = dict.iterator

DEF_ITEM_FACE_KEY_NAME = dict
DEF_ITEM_FACE_KEY_NAME_ITER = dict.iterator

DEF_ITEM_FACE_BASE_TEX_NAME_MAP = dict
DEF_ITEM_FACE_BASE_TEX_NAME_MAP_ITER = dict.iterator

DEF_ITEM_FACE_MULTI_TEX_NAME_MAP = dict
DEF_ITEM_FACE_MULTI_TEX_NAME_MAP_ITER = dict.iterator

DEF_ITEM_HEAD_BASE_TEX_NAME_MAP = dict
DEF_ITEM_HEAD_BASE_TEX_NAME_MAP_ITER = dict.iterator

DEF_ITEM_HEAD_MULTI_TEX_NAME_MAP = dict
DEF_ITEM_HEAD_MULTI_TEX_NAME_MAP_ITER = dict.iterator

DEF_ITEM_PARTS_MAP = dict
DEF_ITEM_PARTS_MAP_ITER = dict.iterator

DEF_ITEM_SCOUTER_ATTACH_INFO_MAP = dict
DEF_ITEM_SCOUTER_ATTACH_INFO_MAP_ITER = dict.iterator



class CNtlDefaultItemTable:
    # public:  (we are all consenting adults here)
    def __init__(self):
        Create()
    def __del__(self):
        Destroy()

    # protected:  (we are all consenting adults here)
    self.m_mapCharSkinTex: "MAP_CHAR_SKIN_TEX" = None  # Skin textures for characters

    self.m_mapHeadColor: "DEF_ITEM_HEAD_COLOR_MAP" = None  #/< Head Color
    self.m_mapSkinColor: "DEF_ITEM_SKIN_COLOR_MAP" = None  #/< Skin Color

    self.m_mapHeadKeyName: "DEF_ITEM_HEAD_KEY_NAME" = None  #/< Head Key Name
    self.m_mapHeadBaseTexName: "DEF_ITEM_HEAD_BASE_TEX_NAME_MAP" = None  #/< Head Base Tex Name

    self.m_mapFaceKeyName: "DEF_ITEM_FACE_KEY_NAME" = None  #/< Face Key Name
    self.m_mapFaceBaseTexName: "DEF_ITEM_FACE_BASE_TEX_NAME_MAP" = None  #/< BaseTexName
    self.m_mapFaceMultiTexName: "DEF_ITEM_FACE_MULTI_TEX_NAME_MAP" = None  #/< MultiTexName
    self.m_mapFaceAniMultiTexName: "DEF_ITEM_FACE_MULTI_TEX_NAME_MAP" = None  #/< AniMultiTexName

    self.m_mapParts: "DEF_ITEM_PARTS_MAP" = None  #/< Default Parts
    self.m_mapScouterAttachInfo: "DEF_ITEM_SCOUTER_ATTACH_INFO_MAP" = None  #/< Scouter Attach Info

    # 초사이어인용 데이터
    self.m_mapSuperSaiyanHeadKeyName: "DEF_ITEM_HEAD_KEY_NAME" = None  #/< 초사이어인용 Head
    self.m_mapSuperSaiyanFaceMultiTexName: "DEF_ITEM_FACE_MULTI_TEX_NAME_MAP" = None  #/< 초사이어인용 Face

    # public:  (we are all consenting adults here)
    self.operator = (CNtlDefaultItemTable& _TmpTbl)

    # public:  (we are all consenting adults here)

    def GetInstance(self) -> "CNtlDefaultItemTable": ...
    def GetClassGenderType(self, uiRace, uiGender, bIsAdult) -> "EClassGenderType": ...
    def GetCharType(self, _Class, _Gender, bIsAdult) -> "eRACE_GENDER_CLASS_TYPE": ...

    def GetHeadKeyName(self, eClassGenderType, uiHeadType) -> "str": ...
    def AddHeadKeyName(self, eClassGenderType, uiHeadType, strHeadKeyName) -> "RwBool": ...

    def GetHeadBaseTextureName(self, eClassGenderType, uiHeadType, uiSkinColorType) -> "str": ...
    def AddHeadBaseTextureName(self, eClassGenderType, uiHeadType, uiSkinColorType, strFaceTextureName) -> "RwBool": ...

    def GetFaceKeyName(self, eClassGenderType, uiFaceType) -> "str": ...
    def AddFaceKeyName(self, eClassGenderType, uiFaceType, strFaceKeyName) -> "RwBool": ...

    def GetFaceBaseTextureName(self, eClassGenderType, uiFaceType, uiSkinColorType) -> "str": ...
    def AddFaceBaseTextureName(self, eClassGenderType, uiFaceType, uiSkinColorType, strFaceTextureName) -> "RwBool": ...

    def GetFaceMultiTextureName(self, eClassGenderType, uiFaceType, uiSkinColorType) -> "str": ...
    def AddFaceMultiTextureName(self, eClassGenderType, uiFaceType, uiSkinColortype, strFaceTextureName) -> "RwBool": ...

    def GetFaceAniMultiTextureName(self, eClassGenderType, uiFaceType, uiSkinColorType) -> "str": ...
    def AddFaceAniMultiTextureName(self, eClassGenderType, uiFaceType, uiSkinColorType, strFaceTextureName) -> "RwBool": ...

    def GetBodyKeyName(self, eClassGenderType, uiColorType, uiAttachSlotType) -> "str": ...
    def AddBodyKeyName(self, eClassGenderType, uiColorType, uiAttachSlotType, strPartsName) -> "RwBool": ...

    def GetSkinColor(self, eClassGenderType, uiSkinColorType) -> "RwRGBA": ...
    def AddSkinColor(self, eClassGenderType, uiSkinColorType, byRed, byGreen, byBlue) -> "RwBool": ...
    def GetSkinTex(self, _KeyColor) -> "RwTexture": ...

    def GetHeadColor(self, eClassGenderType, uiHeadColorType) -> "RwRGBA": ...
    def AddHeadColor(self, eClassGenderType, uiHeadColorType, byRed, byGreen, byBlue) -> "RwBool": ...

    def GetScouterAttachInfo(self, eClassGenderType) -> "SScouterAttachInfo": ...
    def AddScouterAttachInfo(self, eClassGenderType, fScaleX, fScaleY, fScaleZ, fRotX, fOffsetX, fOffsetY, fOffsetZ) -> "RwBool": ...

    def GetSuperSaiyanHeadKeyName(self, eClassGenderType, uiHeadType) -> "str": ...
    def AddSuperSaiyanHeadKeyName(self, eClassGenderType, uiHeadType, strHeadKeyName) -> "RwBool": ...

    def GetSuperSaiyanFaceMultiTextureName(self, eClassGenderType, uiFaceType, uiSkinColorType) -> "str": ...
    def AddSuperSaiyanFaceMultiTextureName(self, eClassGenderType, uiFaceType, uiSkinColortype, strFaceTextureName) -> "RwBool": ...

    def Create(self) -> None: ...
    def Destroy(self) -> None: ...
    def Refresh(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def LoadXml(self) -> "RwBool": ...
    def LoadXmlData(self, pDoc) -> "RwBool": ...
