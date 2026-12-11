# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobActionSkillAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobActionSkillAttr.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobActionSkillAttr.h
# Author		: Peessi
# Copyright		: (주)NTL
# Date			: 2006. 8. 30
# Abstract		: Simulation object skill attribute base class
#
# Desc          : NtlSobSkillAttr에서 분리
#

# #ifndef __NTL_SOB_ACTIONSKILL_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOB_ACTIONSKILL_ATTR_H__ = True

from NtlSobAttr import *  # noqa: F403 (it is fine)

class CNtlSobActionSkillAttr(CNtlSobAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_pActionSkillTbl: "sACTION_TBLDAT" = None
    /** skill table data pointer */

    # public:  (we are all consenting adults here)

    def __init__(self):
        m_pActionSkillTbl = None

    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_ACTIONSKILL)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def SetActionSkillTbl(self, pSkillTbl) -> None: ...
    def GetActionSkillTbl(self) -> "sACTION_TBLDAT": ...

def SetActionSkillTbl(self, pActionSkillTbl) -> None:
    m_pActionSkillTbl = sACTION_TBLDAT(pActionSkillTbl)

def GetActionSkillTbl(self) -> "sACTION_TBLDAT":
    return m_pActionSkillTbl


# #endif
