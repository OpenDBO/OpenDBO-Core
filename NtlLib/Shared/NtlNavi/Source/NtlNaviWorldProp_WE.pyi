# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWorldProp_WE.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWorldProp_WE.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_WORLD_PROP_WE_H_  (preprocessor? i barely know her)
_NTL_NAVI_WORLD_PROP_WE_H_ = True


from NtlNaviEntity import *  # noqa: F403 (it is fine)


CNtlNaviWorld_WE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviFieldProp_WE = object  # forward declaration (python: "what is a forward declaration")


class CNtlNaviWorldProp_WE(CNtlNaviEntity_WE):
    # Declarations
    # public:  (we are all consenting adults here)
    listdef_FieldPropList = list


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pParent: "CNtlNaviWorld_WE" = None

    self.m_defFieldPropList: "listdef_FieldPropList" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def GetParent(self) -> "CNtlNaviWorld_WE": ...
    def SetParent(self, pParent) -> None: ...

    def ImportWorldData(self, pPath) -> "bool": ...
    def ExportPathData(self, pPath) -> "bool": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def Destroy(self) -> None: ...


# #endif
