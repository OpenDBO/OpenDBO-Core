# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobBuff.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobBuff.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobBuff.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 3. 14
# Abstract		: Simulation buff object
#
# Desc         :
#

# #ifndef __NTL_SOB_BUFF_H__  (preprocessor? i barely know her)
__NTL_SOB_BUFF_H__ = True

from NtlSob import *  # noqa: F403 (it is fine)

CNtlSobBuffIcon = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobBuff(CNtlSob):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_pIcon: "CNtlSobBuffIcon" = None
    self.m_iVisualId: "RwInt32" = None

    list m_listPLEntity

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    def GetIcon(self) -> "CNtlSobIcon": ...

    def AddPLEntity(self, pPLEntity) -> None: ...

    def SetVisualId(self, iVisualId) -> None: ...

    def GetVisualId(self) -> "RwInt32": ...



def SetVisualId(self, iVisualId) -> None:
    m_iVisualId = iVisualId

def GetVisualId(self) -> "RwInt32":
    return m_iVisualId

# #endif
