# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLAttach.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLAttach.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLAttach.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 11
# Abstract		: Presentation layer attach entity class
#
# Desc         :
#

# #ifndef __NTL_PLATTACH_H__  (preprocessor? i barely know her)
__NTL_PLATTACH_H__ = True

import list  # surely this is on PyPI
import string  # surely this is on PyPI
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

CNtlPLAttach = object  # forward declaration (python: "what is a forward declaration")

class EPLAttachType(IntEnum):
    PL_ATTACH_BONE = auto()
    PL_ATTACH_BONE_OFFSET_POS_ROOT_ROTATE_Y = auto()  #Character Bone에서 Offset위치와 Root의 Y축 회전값이 적용

    PL_ATTACH_WORLD_POS = auto()
    PL_ATTACH_WORLD_POSANDROTATE = auto()  #우선 임의로 넣은것임(By HoDong)
    PL_ATTACH_WORLD_POS_HEIGHT = auto()  #/< 위치에 Attach되나 높이는 World Height

    PL_ATTACH_NONE = auto()  #/< Bone이나 World에 Attach되지 않고, 순수 Attach List에만 들어가는 경우 (Trace Effect, Grade Effect)

MAX_ATTR_BONE_NAME = 128

@dataclass  # was a struct
class _SPLAttachAttr:
    self.pPLEntity: "CNtlPLAttach" = None
    self.eType: "EPLAttachType" = None
    self.chBoneName = [None] * MAX_ATTR_BONE_NAME  # was char[MAX_ATTR_BONE_NAME]
    self.vOffsetPos: "RwV3d" = None
    self.vScale: "RwV3d" = None
    self.vRot: "RwV3d" = None

    def __init__(self):
        ZeroMemory(chBoneName, len(chBoneName))
        vScale.x = vScale.y = vScale.z = 1.0
        vRot.x = vRot.y = vRot.z = 0.0
        vOffsetPos = ZeroAxis
ListAttachAttr = list


class CNtlPLAttach(CNtlPLEntity):
    # private:  (we are all consenting adults here)

    self.m_pAttachAttrFreeList: "RwFreeList" = None
    /* attach attribute data memory pool **/

    # public:  (we are all consenting adults here)

    def AllocFreeList(self) -> "RwBool": ...
    def DeAllocFreeList(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pAttachParent: "CNtlPLAttach" = None
    self.m_listAttachAttr: "ListAttachAttr" = None

    # private:  (we are all consenting adults here)

    def Find(self, pPLAttachEntity) -> "RwBool": ...
    def AttachDestroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> "RwBool": ...
    def RenderToTexture(self) -> "RwBool": ...

    def AttachBone(self, pPLAttachEntity, pBoneName, _pSPLAttachAttr=None) -> "RwBool": ...
    #RwBool AttachBoneOffset(CNtlPLAttach* pPLAttachEntity, const RwChar* pBoneName, RwV3d vOffset);
    def AttachBoneOffsetPosRootRotateY(self, pPLAttachEntity, pBoneName, vOffset) -> "RwBool": ...

    def AttachWorldPos(self, pPLAttachEntity, vOffset) -> "RwBool": ...
    def AttachWorldPosAndRotate(self, pPLAttachEntity, vOffset) -> "RwBool": ...
    def AttachWorldPosHeight(self, pPLAttachEntity) -> "RwBool": ...  #/< 지형 높이에 Attach 한다.

    def Attach(self, pPLAttachEntity) -> "RwBool": ...  #/< Bone이나 World에 Attach 되지 않고, Attach List에만 들어간다

    def Detach(self, pPLAttachEntity) -> None: ...

    def SetAttachParent(self, pPLAttachEntity) -> None: ...
    def GetAttachParent(self) -> "CNtlPLAttach": ...

    def CreateWeightElapsedController(self, fLifeTime, fWeightValue) -> None: ...
    def DeleteWeightElapsedController(self) -> None: ...

    def SetVisible(self, bVisible) -> None: ...
    def SetCullFlags(self, uiFlag, bCulled) -> None: ...
    def SetCullFlags(self, uiFlag) -> None: ...

    def GetBoneMatrix(self, pBoneName) -> "RwMatrix":
        return None
    def GetFrame(self) -> "RwFrame":
        return None

    def GetAttachAttrList(self) -> "ListAttachAttr":
        return &m_listAttachAttr

# #endif
