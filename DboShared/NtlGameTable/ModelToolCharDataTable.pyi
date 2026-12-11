# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ModelToolCharDataTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/ModelToolCharDataTable.h` (160 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	ModelToolCharDataTable.h
#
#	Begin		:	2007-03-5
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hong Ho Dong   ( battery@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************
# pragma once: Python only imports a module once, so this is now a feature

from GraphicDataTable import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI
import string  # surely this is on PyPI
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)
CNtlFileSerializer = object  # forward declaration (python: "what is a forward declaration")

NTL_MAX_SIZE_HIT = 16
NTL_ST_CHAIN_SEQUENCE = 1

NTL_MAX_SIZE_ANIM_COMMON = (COMMON_ANIMATION_END - COMMON_ANIMATION_START)
NTL_MAX_SIZE_ANIM_BATTLE = (BATTLE_ANIMATION_END - BATTLE_ANIMATION_START)
NTL_MAX_SIZE_ANIM_ATTACK = (ATTACK_ANIMATION_END - ATTACK_ANIMATION_START)
NTL_MAX_SIZE_ANIM_SOCIAL = (SOCIAL_ANIMATION_END - SOCIAL_ANIMATION_START)
NTL_MAX_SIZE_ANIM_SKILL = (SKILL_ANIMATION_END - SKILL_ANIMATION_START)
NTL_MAX_SIZE_ANIM_HTB = (HTB_ANIMATION_END - HTB_ANIMATION_START)
NTL_MAX_SIZE_ANIM_TRIGGER = (PC_TRIGGER_ANIMATION_END - PC_TRIGGER_ANIMATION_START)
NTL_MAX_SIZE_ANIM_TRANSFORM = (TRANSFORM_ANIMATION_END - TRANSFORM_ANIMATION_START)
NTL_MAX_SIZE_ANIM_VEHICLE_SRP1 = (VEHICLE_SRP1_ANIMATION_END - VEHICLE_SRP1_ANIMATION_START)
NTL_MAX_SIZE_ANIM_VEHICLE_SRP2 = (VEHICLE_SRP2_ANIMATION_END - VEHICLE_SRP2_ANIMATION_START)
NTL_MAX_SIZE_ANIM_ITEM_USE = (ITEM_USE_ANIMATION_END - ITEM_USE_ANIMATION_START)
NTL_MAX_SIZE_ANIM_ALL = 1029

NTL_ST_INDEX_ANIM_COMMON = 0
NTL_ST_INDEX_ANIM_BATTLE = (NTL_ST_INDEX_ANIM_COMMON + NTL_MAX_SIZE_ANIM_COMMON)
NTL_ST_INDEX_ANIM_ATTACK = (NTL_ST_INDEX_ANIM_BATTLE + NTL_MAX_SIZE_ANIM_BATTLE)

NTL_ST_INDEX_ANIM_ATTACK_DEF = (NTL_ST_INDEX_ANIM_ATTACK)
NTL_ST_INDEX_ANIM_ATTACK_GLOVE = (NTL_ST_INDEX_ANIM_ATTACK + ATTACK_ANIMATION_SET_NUM)
NTL_ST_INDEX_ANIM_ATTACK_GUN = (NTL_ST_INDEX_ANIM_ATTACK + ATTACK_ANIMATION_SET_NUM*2)
NTL_ST_INDEX_ANIM_ATTACK_STAFF = (NTL_ST_INDEX_ANIM_ATTACK + ATTACK_ANIMATION_SET_NUM*3)
NTL_ST_INDEX_ANIM_ATTACK_DUALGUN = (NTL_ST_INDEX_ANIM_ATTACK + ATTACK_ANIMATION_SET_NUM*4)

NTL_ST_INDEX_ANIM_SOCIAL = (NTL_ST_INDEX_ANIM_ATTACK + NTL_MAX_SIZE_ANIM_ATTACK)
NTL_ST_INDEX_ANIM_SKILL = (NTL_ST_INDEX_ANIM_SOCIAL + NTL_MAX_SIZE_ANIM_SOCIAL)
NTL_ST_INDEX_ANIM_HTB = (NTL_ST_INDEX_ANIM_SKILL + NTL_MAX_SIZE_ANIM_SKILL)
NTL_ST_INDEX_ANIM_TRIGGER = (NTL_ST_INDEX_ANIM_HTB + NTL_MAX_SIZE_ANIM_HTB)
NTL_ST_INDEX_ANIM_TRANSFORM = (NTL_ST_INDEX_ANIM_TRIGGER + NTL_MAX_SIZE_ANIM_TRIGGER)
NTL_ST_INDEX_ANIM_VEHICLE_SRP1 = (NTL_ST_INDEX_ANIM_TRANSFORM + NTL_MAX_SIZE_ANIM_TRANSFORM)
NTL_ST_INDEX_ANIM_VEHICLE_SRP2 = (NTL_ST_INDEX_ANIM_VEHICLE_SRP1 + NTL_MAX_SIZE_ANIM_VEHICLE_SRP1)
NTL_ST_INDEX_ANIM_ITEM_USE = (NTL_ST_INDEX_ANIM_VEHICLE_SRP2 + NTL_MAX_SIZE_ANIM_ITEM_USE)

NTL_ST_INDEX_ANIM_MODULE_SKILL = 1022


@dataclass  # was a struct
class sCHAR_DATA_INFO:
    self.fDurationTime: "float" = None  # Animation 전체 시간
    self.byPushCount: "BYTE" = None  # Push 갯수
    self.byKnockDownCount: "BYTE" = None  # Knock Down 갯수(현재 1개)
    self.bKB2Push: "bool" = None  #/< 넉다운을 Push로 변경하는지 유무
    self.bDataLoaded: "bool" = None  # Data가 Load가 되는지

    self.byHitCount: "BYTE" = None  # Hit의 갯수
    self.aHitTime = [None] * NTL_MAX_SIZE_HIT  # was float[NTL_MAX_SIZE_HIT]  # Hit Time
    self.fSkillCancelTime: "float" = None  #/< 스킬 캔슬 이벤트의 타이밍

    def __init__(self):
        byPushCount(0),
    byKnockDownCount(0),
    byHitCount(0),
    bKB2Push(False),
    fSkillCancelTime(0.0),
    def bDataLoaded(self, false):
        memset(aHitTime, 0, len(aHitTime))


@dataclass  # was a struct
class sMODELTOOL_CHAR_TBLDAT:
    # private:  (we are all consenting adults here)
    self.m_aCharTbldat = [None] * NTL_MAX_SIZE_ANIM_ALL  # was sCHAR_DATA_INFO[ NTL_MAX_SIZE_ANIM_ALL ]
    # public:  (we are all consenting adults here)
    self.m_vMin: "CNtlVector" = None
    self.m_vMax: "CNtlVector" = None
    self.m_fScale: "float" = None

    # protected:  (we are all consenting adults here)
    def GetRemapAnimKeyID(self, nAnimKeyID) -> "int": ...

    # public:  (we are all consenting adults here)

    def Add(self, nAnimKeyID, fDurationTime, byPushCount, byKnockDownCount, byHitCount, pHitTime, bKB2Push=False) -> "bool": ...
    def AddSkillCancelTime(self, nAnimKeyID, fTime) -> "bool": ...

    def GetChainAttack(self, byClass, byWeapon, byChainSequence) -> "sCHAR_DATA_INFO": ...  #ChainAttack의 경우 얻는다.

    def GetAnim(self, byWeapon, AnimKeyID) -> "sCHAR_DATA_INFO": ...  #AnimationKey를 넣으면 Data를 얻는다.(현재 PC의 스킬과 MOB에 관한 ANI만 가능, PC 무기에 따른 다른 애니는 추후 인터페이스 재작성)


    # public:  (we are all consenting adults here)

    # Wrapping Interface

    def GetAnimationLength(self, AnimKeyID) -> "float": ...

    def GetChainAttackDurationTime(self, byClass, byWeapon, byChainSequence) -> "DWORD": ...
    def GetChainAttackPushCount(self, byClass, byWeapon, byChainSequence) -> "BYTE": ...
    def GetChainAttackKnockDown(self, byClass, byWeapon, byChainSequence) -> "bool": ...


    def GetSkillKnockDown(self, skillAnimationId) -> "bool": ...
    def GetSkillKB2Push(self, skillAnimationId) -> "bool": ...  #/< 넉다운을 Push로 적용할지 유무를 반환
    def GetSkillAnimationLength(self, skillAnimationId) -> "float": ...
    def GetSkillAnimationPushCount(self, skillAnimationId) -> "BYTE": ...
    def GetSkillAnimationFirstHitTime(self, skillAnimationId) -> "DWORD": ...
    def GetSkillAnimationSkillCancelTime(self, skillAnimationId) -> "DWORD": ...

    def GetNpcAttackDurationTime(self, byAttackType) -> "DWORD": ...



class CModelToolCharDataTable:
    # public:  (we are all consenting adults here)
    TABLE = dict
    TABLEIT = TABLE.iterator
    TABLEVAL = TABLE.value_type

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_mapTableList: "TABLE" = None

    # protected:  (we are all consenting adults here)
    def LoadPropertyList(self, lpszPath, lpszFileName) -> "bool": ...
    def LoadProperty(self, lpszFullPathFileName) -> "bool": ...
    def Add(self, strModelName, pModelToolCharData) -> "bool": ...

    def LoadPropertySerialize(self, lpszFullPathFileName, bEncrypt, szCryptPassword) -> "bool": ...
    def LoadCharacterProperty(self, nsl) -> "bool": ...
    def LoadAnimTable(self, nsl, pModelToolCharData) -> "bool": ...

    # #ifdef _IS_SERVER_  (preprocessor? i barely know her)
    def LoadAnimHitEvent(self, pEventAnimHit, sIn) -> None: ...
    # #endif

    # public:  (we are all consenting adults here)
    def Create(self, lpszPath, bIsSharedAccess, szCryptPassword) -> "bool": ...
    def Destroy(self) -> None: ...

    def FindData(self, strModelName) -> "sMODELTOOL_CHAR_TBLDAT": ...
