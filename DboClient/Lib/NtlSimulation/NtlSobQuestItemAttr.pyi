# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobQuestItemAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobQuestItemAttr.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobQuestItemAttr.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 11. 08
# Abstract		: Simulation object quest item attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOBQUESTITEM_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOBQUESTITEM_ATTR_H__ = True

from NtlSobAttr import *  # noqa: F403 (it is fine)

class CNtlSobQuestItemAttr(CNtlSobAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_pQuestItemTbl: "sQUESTITEM_TBLDAT" = None
    self.m_byStackNum: "RwUInt8" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        m_pQuestItemTbl = None
        m_byStackNum = 0

    def __del__(self):
        pass
    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_SLOT_QUESTITEM)
        return True
    def Destroy(self) -> None:
        pass
    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def SetQuestItemTbl(self, pQuestItemTbl) -> None: ...
    def GetQuestItemTbl(self) -> "sQUESTITEM_TBLDAT": ...

    def SetStackNum(self, byStackNum) -> None: ...
    def GetStackNum(self) -> "RwUInt8": ...


def SetQuestItemTbl(self, pQuestItemTbl) -> None:
    m_pQuestItemTbl = sQUESTITEM_TBLDAT(pQuestItemTbl)

def GetQuestItemTbl(self) -> "sQUESTITEM_TBLDAT":
    return m_pQuestItemTbl

def SetStackNum(self, byStackNum) -> None:
    m_byStackNum = byStackNum

def GetStackNum(self) -> "RwUInt8":
    return m_byStackNum

# #endif
