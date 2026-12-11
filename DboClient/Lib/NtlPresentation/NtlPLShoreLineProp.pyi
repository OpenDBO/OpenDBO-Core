# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLShoreLineProp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLShoreLineProp.h` (136 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlPLProperty import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

using str
using list
import string  # surely this is on PyPI
import vector  # surely this is on PyPI



class eSHORELINE_TYPE(IntEnum):
    eST_NOTHING = 0
    eST_UV_SINGLE = auto()
    eST_UV_DUAL = auto()
    eST_SEQUENCE = auto()


dSHORELINE_PROP_MAX_STRING_SIZE = (32)


class CShoreLineContainer:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)
    self.m_KeyName = [None] * dSHORELINE_PROP_MAX_STRING_SIZE  # was RwChar[dSHORELINE_PROP_MAX_STRING_SIZE]
    self.m_TexName0 = [None] * dSHORELINE_PROP_MAX_STRING_SIZE  # was RwChar[dSHORELINE_PROP_MAX_STRING_SIZE]
    self.m_Size: "RwReal" = None

class CUVSingleShoreLineContainer(CShoreLineContainer):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_MPS: "RwReal" = None
    self.m_UVRange: "RwReal" = None
    self.m_pTex: "RwTexture" = None
    self.m_AccumulatedDist: "RwReal" = None
    self.m_FlowDirControlFlg: "RwBool" = None
    self.m_mTex: "D3DXMATRIXA16" = None

    # public:  (we are all consenting adults here)
    def Update(self, _ElapsedTime) -> "VOID": ...

class CUVDualShoreLineContainer(CShoreLineContainer):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_TexName1 = [None] * dSHORELINE_PROP_MAX_STRING_SIZE  # was RwChar[dSHORELINE_PROP_MAX_STRING_SIZE]
    self.m_MPS0: "RwReal" = None
    self.m_MPS1: "RwReal" = None
    self.m_UVRange = [None] * 2  # was RwReal[2]
    self.m_pTex = [None] * 2  # was RwTexture[2]
    self.m_AccumulatedDist = [None] * 2  # was RwReal[2]
    self.m_FlowDirControlFlg = [None] * 2  # was RwBool[2]
    self.m_mTex = [None] * 2  # was D3DXMATRIXA16[2]

    # public:  (we are all consenting adults here)
    def Update(self, _ElapsedTime) -> "VOID": ...

class CSequenceShoreLineContainer(CShoreLineContainer):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_ppTexPack: "RwTexture" = None
    self.m_FrameCnt: "RwInt32" = None
    self.m_FrameIdx: "RwInt32" = None
    self.m_FPS: "RwInt32" = None
    self.m_AccumulatedTime: "RwReal" = None

    # public:  (we are all consenting adults here)
    def Update(self, _ElapsedTime) -> "VOID": ...

class CNtlPLShoreLineCurProp:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_CurShoreLineType: "eSHORELINE_TYPE" = None
    self.m_pUVSingleSLC: "CUVSingleShoreLineContainer" = None
    self.m_pUVDualSLC: "CUVDualShoreLineContainer" = None
    self.m_pSequenceSLC: "CSequenceShoreLineContainer" = None

class CNtlPLShoreLineProp(CNtlPLProperty):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_ShoreLineCurProp: "CNtlPLShoreLineCurProp" = None

    # public:  (we are all consenting adults here)
    vector<CUVSingleShoreLineContainer*> m_vecUVSingleSLC
    vector<CUVDualShoreLineContainer*> m_vecUVDualSLC
    vector<CSequenceShoreLineContainer*> m_vecSequenceSLC

    # public:  (we are all consenting adults here)
    def Update(self, _ElapsedTime) -> "VOID": ...
    def Load(self, pDoc, pNode) -> "RwBool":
        return True
    def Save(self, pDoc, pNode) -> "RwBool":
        return True
    def SetCurProp(self, _eShoreLineType, KeyName) -> "VOID": ...
    def LoadUVSingleShoreLineContainer(self, pDoc, pNode) -> "RwBool": ...
    def LoadUVDualShoreLineContainer(self, pDoc, pNode) -> "RwBool": ...
    def LoadSequenceShoreLineContainer(self, pDoc, pNode) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def GetContainer(self, pScriptName) -> "CShoreLineContainer": ...
    def GetCurType(self) -> "eSHORELINE_TYPE":
        return m_ShoreLineCurProp.m_CurShoreLineType
    def GetUVSContainer(self) -> "CUVSingleShoreLineContainer":
        return m_ShoreLineCurProp.m_pUVSingleSLC
    def GetUVDContainer(self) -> "CUVDualShoreLineContainer":
        return m_ShoreLineCurProp.m_pUVDualSLC
    def GetSeqContainer(self) -> "CSequenceShoreLineContainer":
        return m_ShoreLineCurProp.m_pSequenceSLC
