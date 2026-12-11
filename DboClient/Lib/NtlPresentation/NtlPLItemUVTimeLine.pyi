# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLItemUVTimeLine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLItemUVTimeLine.h` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


@dataclass  # was a struct
class sTIME_BLOCK_NODE:
    self._Vision: "RwBool" = None
    self._TimeDelay: "RwReal" = None


dEMUV_UPGRADE01LVL_TBN_NUM = (4)
dEMUV_UPGRADE02LVL_TBN_NUM = (6)
dEMUV_UPGRADE03LVL_TBN_NUM = (1)
dEMUV_UPGRADE04LVL_TBN_NUM = (1)
dEMUV_UPGRADE05LVL_TBN_NUM = (1)
dEMUV_UPGRADE06LVL_TBN_NUM = (1)
dEMUV_UPGRADE07LVL_TBN_NUM = (1)
dEMUV_UPGRADE08LVL_TBN_NUM = (1)


using list
import vector  # surely this is on PyPI


class CNtlPLItemEMUVController:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_pEnvTex: "RwTexture" = None
    self.m_TexMat: "RwMatrix" = None
    self.m_ID: "RwInt32" = None
    self.m_vecTBN: "vector<sTIME_BLOCK_NODE>" = None
    self.m_UVSpeed: "RwReal" = None
    self.m_CurTBNAccumulatedTime: "RwReal" = None
    self.m_CurTBNIdx: "RwInt32" = None
    self.m_CurEMUVRefresh: "RwBool" = None

    # public:  (we are all consenting adults here)
    @abstractmethod
    def Update(self, _ElapsedTime) -> "VOID": ...

    def SetActiveController(self, _pCurController, _UpgradeIdx) -> "VOID": ...

    def GetEnvTex(self) -> "RwTexture":
        return m_pEnvTex
    def GetTexMat(self) -> "RwMatrix":
        return &m_TexMat
    def GetActivation(self) -> "RwBool":
        return m_vecTBN[m_CurTBNIdx]._Vision

class CNtlPLItemEMUV_Upgrade01Lvl(CNtlPLItemEMUVController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self):
        pass
    # public:  (we are all consenting adults here)
    def Update(self, _ElaspedTime) -> "VOID": ...

class CNtlPLItemEMUV_Upgrade02Lvl(CNtlPLItemEMUVController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self):
        pass
    # public:  (we are all consenting adults here)
    def Update(self, _ElaspedTime) -> "VOID": ...

class CNtlPLItemEMUV_Upgrade03Lvl(CNtlPLItemEMUVController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self):
        pass
    # public:  (we are all consenting adults here)
    def Update(self, _ElaspedTime) -> "VOID": ...

class CNtlPLItemEMUV_Upgrade04Lvl(CNtlPLItemEMUVController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self):
        pass
    # public:  (we are all consenting adults here)
    def Update(self, _ElaspedTime) -> "VOID": ...

class CNtlPLItemEMUV_Upgrade05Lvl(CNtlPLItemEMUVController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self):
        pass
    # public:  (we are all consenting adults here)
    def Update(self, _ElaspedTime) -> "VOID": ...

class CNtlPLItemEMUV_Upgrade06Lvl(CNtlPLItemEMUVController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self):
        pass
    # public:  (we are all consenting adults here)
    def Update(self, _ElaspedTime) -> "VOID": ...

class CNtlPLItemEMUV_Upgrade07Lvl(CNtlPLItemEMUVController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)
    def Update(self, _ElapsedTime) -> "VOID": ...

class CNtlPLItemEMUV_Upgrade08Lvl(CNtlPLItemEMUVController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)
    def Update(self, _ElapsedTime) -> "VOID": ...
