# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobNpcAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobNpcAttr.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobNpc.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 30
# Abstract		: Simulation object npc attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOBNPC_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOBNPC_ATTR_H__ = True

from NtlSobAttr import *  # noqa: F403 (it is fine)

class CNtlSobNpcAttr(CNtlSobBattleAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_pNpcTbl: "sNPC_TBLDAT" = None
    /** mob table data pointer */

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_NPC)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def GetNpcTbl(self) -> "sNPC_TBLDAT": ...

# #endif
