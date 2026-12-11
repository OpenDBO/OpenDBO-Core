# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlTypeAnimData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlTypeAnimData.h` (129 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlTypeAnimData.h
# Author		: HongHoDong
# Copyright	: (占쏙옙)NTL
# Date			: 2006. 4. 11
# Abstract		: NTL NtlTypeAnimData
#
# Desc         :
#


# #ifndef __NTL_TYPE_ANIM_DATA_H__  (preprocessor? i barely know her)
__NTL_TYPE_ANIM_DATA_H__ = True

from NtlAnimEventData import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCharacterData import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

#/ 占시뤄옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙
ANIM_FLAG_CULL_TEST_ALL_ATOMIC = 0x00000001

# !
# \Animation
# STypeAnimData: 占쏙옙占쏙옙占쏙옙 占십댐옙 Data(Read占쏙옙 占쏙옙占쏙옙)
#
class AnimEvent_CompareFunc:
    # public:  (we are all consenting adults here)
    def __operator___(self, lhs, rhs) -> "bool":
        #if(lhs->fTime != ANIM_EVENT_NONE_TIME && rhs->fTime != ANIM_EVENT_NONE_TIME)
        return lhs.fTime < rhs.fTime

        #return false;

@dataclass  # was a struct
class STypeAnimData:
    self.strAnimName: "str" = None  #/< Animation File 占싱몌옙
    self.uiAnimKey: "RwUInt32" = None  #/< Animation Key
    self.fPlayTime: "RwReal" = None  #/< Animation占쏙옙 PlayTime
    self.flagAnim: "RwUInt32" = None  #/< 占쌍니몌옙占싱쇽옙 占쏙옙占시듸옙 占쏙옙占쏙옙 占시뤄옙占쏙옙

    list vecAnimEvent  #/< Animation Event들 (fTime에 정렬이 되어 있어야 한다.)
    self.m_bReLoad: "RwBool" = None  #/< Resource를 새로 읽어야 할 경우

    def __init__(self, flagAnim):
        vecAnimEvent.reserve(15)

    def __del__(self):
        if vecAnimEvent.size():
            for i in range(0, vecAnimEvent.size()):
                if vecAnimEvent[i] != None:
                    # Hit Event에는 Multi Hissidan 데이터가 동적으로 할당되어 있기 때문에
                    # 형변환을 한후에 지워줘야 한다.
                    if vecAnimEvent[i].eEventID == EVENT_ANIM_HIT:
                        pEventAnimHit = vecAnimEvent[i]
                        NTL_DELETE(pEventAnimHit)
                    else:
                        NTL_DELETE (vecAnimEvent[i])

        vecAnimEvent.clear()

    def AnimEventSort(self) -> None:
        cf: "AnimEvent_CompareFunc" = None
        sort(vecAnimEvent.begin(), vecAnimEvent.end(), cf)

    #--------- 占시뤄옙占쏙옙 占쏙옙占쏙옙
    def SetCullTestAllAtomic(self, bFlag) -> None:
        flagAnim |= ANIM_FLAG_CULL_TEST_ALL_ATOMIC
    def IsCullTestAllAtomic(self) -> "RwBool":
        return flagAnim & ANIM_FLAG_CULL_TEST_ALL_ATOMIC


TYPE_ANIM_MAP = dict
TYPE_ANIM_MAP_ITER = dict.iterator

class CNtlTypeAnimTable:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_mapTypeAnim: "TYPE_ANIM_MAP" = None
    self.m_strAnimPath: "str" = None  #/< Animation Folder Path

    # public:  (we are all consenting adults here)
    def Create(self) -> None: ...
    def Destroy(self) -> None: ...

    def Get(self, uiKey) -> "STypeAnimData": ...  #/< Get STypeAnimData
    def Add(self, uiKey, strAnimName) -> "STypeAnimData": ...  #/< Add STypeAnimData
    def Add(self, uiKey, pTypeAnimData) -> "STypeAnimData": ...  #/< Add STypeAnimData
    def Remove(self, uiKey) -> None: ...  #/< 占십울옙占쏙옙 占쏙옙占쏙옙占싶몌옙 占쏙옙占쏙옙占싼댐옙. (by Agebreak. 2006.05.01)

    def GetTypeAnimMap(self) -> "TYPE_ANIM_MAP": ...

    def GetFileName(self, uiKey) -> "str": ...  #/< Get AnimName

    def SetAnimPath(self, strAnimPath) -> None:
        m_strAnimPath = strAnimPath
    def GetAnimPath(self) -> "str":
        return m_strAnimPath

    def SaveSerialize(self, sOut) -> None: ...  #/< Serialize 占쏙옙체占쏙옙 占쏙옙占쏙옙占싶몌옙 占쏙옙占쏙옙占싼댐옙.
    def LoadSerialize(self, sIn) -> None: ...  #/< Serailize 占쏙옙체占쏙옙占쏙옙 占쏙옙占쏙옙占싶몌옙 占싸듸옙占싼댐옙.

# #endif
