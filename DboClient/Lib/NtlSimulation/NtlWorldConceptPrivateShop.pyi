# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptPrivateShop.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptPrivateShop.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlWorldConceptController import *  # noqa: F403 (it is fine)

#
# \ingroup NtlSimulation
# \brief 개인상점 이용 할때의 제어 클래스 (현재는 아무것도 제어하지 않는다)
# \date 2007-07-11
# \author Cz

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CNtlWorldConceptPrivateShop : 판매자
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
class CNtlWorldConceptPrivateShop(CNtlWorldConceptController):
    self.m_uiPrivateShopState: "RwUInt32" = None  # ePRIVATESHOP_STATE
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def IsEnableAction(self, eAction) -> "RwBool": ...

    def GetPrivateShopState(self) -> "RwUInt32": ...
    def SetPrivateShopState(self, uiPrivateShopState) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CNtlWorldConceptPrivateShopVisitor : 구매자
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
class CNtlWorldConceptPrivateShopVisitor(CNtlWorldConceptController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def ChangeState(self, iState) -> None: ...
    def IsEnableAction(self, eAction) -> "RwBool": ...
