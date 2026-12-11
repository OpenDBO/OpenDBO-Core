# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceAnimData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceAnimData.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlInstanceAnimData.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2006. 4. 11
# Abstract		: NTL NtlInstanceAnimData
#
# Desc         :
#

# #ifndef __NTL_INSTANCE_ANIMDATA_H__  (preprocessor? i barely know her)
__NTL_INSTANCE_ANIMDATA_H__ = True

from NtlAnimEventData import *  # noqa: F403 (it is fine)
from NtlPLResource import *  # noqa: F403 (it is fine)
from NtlTypeAnimData import *  # noqa: F403 (it is fine)

# !
# \Animation
# SInstanceAnimData: 변하는 Data(Read, Write 가능)
# 실제 Resource들(RtAnimAnimation)을 관리
@dataclass  # was a struct
class SInstanceAnimData:
    self.pResource: "CNtlPLResource" = None  #/< Resource
    self.pTypeAnimData: "STypeAnimData" = None  #/< TypeAnimData Reference

    def __init__(self, NULL):
        pass

INSTANCE_ANIM_MAP = dict
INSTANCE_ANIM_MAP_ITER = dict.iterator

class CNtlInstanceAnimTable:
    # public:  (we are all consenting adults here)
    def __init__(self, NULL):
        pass
    def __del__(self):
        pass

    # protected:  (we are all consenting adults here)
    self.m_mapInstanceAnim: "INSTANCE_ANIM_MAP" = None  #/< Instance Animation Table
    self.m_pTypeAnimTable: "CNtlTypeAnimTable" = None  #/< TypeAnimTable Reference

    # public:  (we are all consenting adults here)
    def Get(self, uiKey) -> "SInstanceAnimData": ...
    def Add(self, uiKey) -> "SInstanceAnimData": ...

    def Create(self, pTypeAnimTable) -> None: ...
    def Destroy(self) -> None: ...


# #endif
