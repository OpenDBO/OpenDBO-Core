# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobHTBSkillAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobHTBSkillAttr.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobHTBSkillAttr.h
# Author		: Peessi
# Copyright		: (주)NTL
# Date			: 2006. 8. 1
# Abstract		: Simulation object skill attribute base class
#
# Desc          : NtlSobSkillAttr에서 분리
#

# #ifndef __NTL_SOB_HTBSKILL_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOB_HTBSKILL_ATTR_H__ = True

from NtlSobAttr import *  # noqa: F403 (it is fine)

class CNtlSobHTBSkillAttr(CNtlSobAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_pHTBSkillTbl: "sHTB_SET_TBLDAT" = None
    /** skill table data pointer */

    # public:  (we are all consenting adults here)

    def __init__(self):
        m_pHTBSkillTbl = None

    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_HTBSKILL)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def SetHTBSkillTbl(self, pSkillTbl) -> None: ...
    def GetHTBSkillTbl(self) -> "sHTB_SET_TBLDAT": ...

def SetHTBSkillTbl(self, pHTBSkillTbl) -> None:
    m_pHTBSkillTbl = sHTB_SET_TBLDAT(pHTBSkillTbl)

def GetHTBSkillTbl(self) -> "sHTB_SET_TBLDAT":
    return m_pHTBSkillTbl


# #endif
