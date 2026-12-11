# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPathDataLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPathDataLoader.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_PATH_DATA_LAODER_H_  (preprocessor? i barely know her)
_NTL_NAVI_PATH_DATA_LAODER_H_ = True


from ...NtlNaviDefine import *  # noqa: F403 (it is fine)


CNtlNaviWorld_PE = object  # forward declaration (python: "what is a forward declaration")


class CNtlNaviPathDataLoader:
    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_NaviWorldList = dict


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defNaviWorldList: "mapdef_NaviWorldList" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def Update(self) -> "bool":
        return True
    def Load(self, pRootFolder, defWorldIDList, byLoadFlags) -> "bool": ...

    def FindNaviWorld(self, uiWorldID) -> "CNtlNaviWorld_PE": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def Destroy(self) -> None: ...


# #endif
