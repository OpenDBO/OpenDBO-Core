# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobTriggerObjectAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobTriggerObjectAttr.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobTriggerObjectAttr.h
# Author		: HyungSuk, Jang
# Copyright		: (주)NTL
# Date			: 2006. 11. 21
# Abstract		: Simulation object trigger object attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOB_TRIGGEROBJECT_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOB_TRIGGEROBJECT_ATTR_H__ = True

from NtlSobAttr import *  # noqa: F403 (it is fine)

class CNtlSobTriggerObjectAttr(CNtlSobLifeAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_pTriggerObjTbl: "sOBJECT_TBLDAT" = None
    /** trigger object table data pointer */

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_TRIGGER_OBJECT)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def SetTriggerObjectTbl(self, pTriggerObjTbl) -> None: ...
    def GetTriggerObjectTbl(self) -> "sOBJECT_TBLDAT": ...

    def IsHaveOperating(self) -> "RwBool": ...




def GetTriggerObjectTbl(self) -> "sOBJECT_TBLDAT":
    return m_pTriggerObjTbl

# #endif
