# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobDynamicObjectAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobDynamicObjectAttr.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobDynamicObjectAttr.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 12. 15
# Abstract		: Simulation Dynamic object attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOB_DYNAMICOBJECT_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOB_DYNAMICOBJECT_ATTR_H__ = True

from NtlSobAttr import *  # noqa: F403 (it is fine)
from DynamicObjectTable import *  # noqa: F403 (it is fine)

class CNtlSobDynamicObjectAttr(CNtlSobLifeAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_pDynamicObjTbl: "sDYNAMIC_OBJECT_TBLDAT" = None  #/< Dynamic object table pointer

    # Dynamic Object Type
    self.m_byDynamicObjectType: "RwUInt8" = None

    # Dynamic Object Table Index
    self.m_idxTableForType: "TBLIDX" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_DYNAMIC_OBJECT)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)
    def SetDynamicObjectTbl(self, pDynamicObjTbl) -> None: ...

    def GetDynamicObjectTbl(self) -> "sDYNAMIC_OBJECT_TBLDAT": ...

    def GetDynamicObjectType(self) -> "RwUInt8": ...

    def GetTableIndexForType(self) -> "TBLIDX": ...

def GetDynamicObjectTbl(self) -> "sDYNAMIC_OBJECT_TBLDAT":
    return m_pDynamicObjTbl

# #endif
