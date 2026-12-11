# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTLSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTLSystem.h` (57 lines of C++)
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
# File			: DboTLSystem.h
# Author		: JeongHo, Rho
# Copyright		: (주)NTL
# Date			: 2008. 4. 22
# Abstract		:
#
# Desc         :
#

# #ifndef __NTL_DBO_TL_SYSTEM_H__  (preprocessor? i barely know her)
__NTL_DBO_TL_SYSTEM_H__ = True


from ceventhandler import *  # noqa: F403 (it is fine)


CDboTLLoader = object  # forward declaration (python: "what is a forward declaration")
CDboTLController = object  # forward declaration (python: "what is a forward declaration")


class CDboTLSystem:
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bActive: "RwBool" = None

    self.m_pTLLoader: "CDboTLLoader" = None
    self.m_pTLController: "CDboTLController" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def SetActive(self, bActive) -> None: ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> None: ...
    def Delete(self) -> None: ...

    def Skip(self) -> None: ...

    def IsSkipping(self) -> "RwBool": ...

    def HandleEvents(self, pMsg) -> None: ...


# #endif
