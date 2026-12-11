# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobPetAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobPetAttr.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobPetAtt.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 30
# Abstract		: Simulation object player attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOBPET_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOBPET_ATTR_H__ = True

from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)


class CNtlSobPetAttr(CNtlSobBattleAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_bySummonSourceType: "RwUInt8" = None
    /** skill or item */
    self.m_uiSourceTblId: "RwUInt32" = None
    /** skill or item table id */
    self.m_pNpcTbl: "sNPC_TBLDAT" = None
    /** mob table data pointer */

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_PET)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def GetNpcTbl(self) -> "sNPC_TBLDAT": ...

# #endif
