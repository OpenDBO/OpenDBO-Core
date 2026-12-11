# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/ntlworldinterface.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/ntlworldinterface.h` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldinterface_h
#
# copyright (c) 2005 ntl-inc Ltd.
#
# author : woody1019
#
# purpose : creates a bsp in a quad-tree arrangement for the interlocking tiles to reside in.
#


# #ifndef ntlworldinterface_h  (preprocessor? i barely know her)
ntlworldinterface_h = True


#
# headers
from ntlworldcommon import *  # noqa: F403 (it is fine)


#
# prototypes

def RpNtlWorldCreate() -> "RpWorld": ...
def RpNtlWorldSectorRender(pRpWorldSector) -> "RpWorldSector": ...
def RpNtlWorldSectorGetHeight(pRpWorldSector, pPos) -> "RwReal": ...
def RpNtlWorldSectorGetHeight(pNtlWorldSector, pPos, pVList) -> "RwReal": ...
def RpNtlWorldRealPropLerp(Src, Dst, SrcTime, DstTime) -> "RwReal": ...
def RpNtlWorldUInt8PropLerp(Src, Dst, SrcTime, DstTime) -> "RwUInt8": ...


def RpNtlWorldGetVisibleSectors(vecVisibleSectors) -> None: ...
def RpNtlWorldGetVisibleSectorsCB(pWorldSector, pData) -> "RpWorldSector": ...


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class eNTL_WORLD_OBJ_VISION_ANLYZER(IntEnum):
    eNWOVA_DOODADS = 0x00000001  # display menu
    eNWOVA_WATER = 0x00000002
    eNWOVA_ANIMATIBLE_DOODAD_DUMMY = 0x00000004
    eNWOVA_PERFORMANCE_SECTORCULL = 0x00000008
    eNWOVA_WIRE_SOLID = 0x00000010
    eNWOVA_EFFECTS = 0x00000020
    eNWOVA_VISIBILTITY_DIST = 0x00000040
    eNWOVA_COLLISION_OBJ = 0x00000080
    eNWOVA_BLOOM_EFFECT = 0x00000100
    eNWOVA_PVS_LOCKING = 0x00000200
    eNWOVA_PROJECTION_SHADOW = 0x00000400
    eNWOVA_FOG_ACTIVATION = 0x00000800
    eNWOVA_PLNAT = 0x00001000
    eNWOVA_OCCLUDER_ACTIVATION = 0x00002000
    eNWOVA_WIRE_OBJECT = 0x00004000
    eNWOVA_WEATHER = 0x00008000
    eNWOVA_HEATHAZE = 0x00010000

    eNWOVA_BSP_SECTOR = 0x00020000  # outdoor
    eNWOVA_BSP_WIREFRAME = 0x00040000
    eNWOVA_BSP_WIREFRAME_NV = 0x00080000

    eNWOVA_LIGHTMAP = 0x00100000  # lightmap visibility toggling
    eNWOVA_OBJECT_ANIMATION = 0x00200000

    eNWOVA_TRIGGER_INFO = 0x00400000

    eNWOVA_MINI_INDOOR_CULL = 0x00800000

    eNWOVA_PSTEX = 0x10000000  # ui

    eNWOVA_SOUND = 0x20000000  # sound
    eNWOVA_BGM = 0x40000000
    eNWOVA_ENV = 0x80000000


class CNtlWorldObjVisionAnalyzer:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_ObjVision: "DWORD" = None

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlWorldObjVisionAnalyzer": ...

    # public:  (we are all consenting adults here)
    def GetCheck(self, eNWOVA_ID) -> "BOOL": ...
    def SetCheck(self, eNWOVA_ID, SetFlag=True) -> "VOID": ...
    def Toggle(self, eNWOVA_ID) -> "VOID": ...

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# #endif /* ntlworldinterface_h */
