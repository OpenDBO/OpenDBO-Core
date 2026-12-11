# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobWorldItemProxy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobWorldItemProxy.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: CNtlSobWorldItemProxy
# Author		: Peessi
# Copyright		: (주)NTL
# Date			: 2006. 7. 12
# Abstract		: Simulation World Item Proxy
#
# Desc         :
#

# #ifndef __NTL_SOB_WORLDITEM_PROXY_H__  (preprocessor? i barely know her)
__NTL_SOB_WORLDITEM_PROXY_H__ = True

CNtlPLPlayerName = object  # forward declaration (python: "what is a forward declaration")
CNtlPLDecal = object  # forward declaration (python: "what is a forward declaration")
CNtlPLItem = object  # forward declaration (python: "what is a forward declaration")

from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)

class CNtlSobWorldItemProxy(CNtlSobProxy):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_pWorldItem: "CNtlPLItem" = None
    /** Item **/

    # protected:  (we are all consenting adults here)

    #
    # character 생성
    def CreatePLWorldItem(self, msg) -> "VOID": ...
    def DeletePLWorldItem(self, arg1) -> "VOID": ...

    # public:  (we are all consenting adults here)

    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Create(self, uiCompType) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # public:  (we are all consenting adults here)

    #---------------------------------------------------
    # main presentation entity에 관련된 함수
    #---------------------------------------------------

    #
    # world에 add 및 remove 관련된 함수.

    def AddWorld(self) -> None: ...
    def RemoveWorld(self) -> None: ...

    #
    # transform에 관현된 함수.

    def SetPosition(self, pPos) -> None: ...
    def SetDirection(self, pDir) -> None: ...
    def SetAngleY(self, fAngle) -> None: ...


    # animation
    def SetBaseAnimation(self, uiAnimKey, bLoop=True, fStartTime=0.0) -> None: ...

    #
    def EnableVisible(self, bEnable) -> None: ...

    # presentation main entity
    def GetPLMainEntity(self, arg1) -> "CNtlPLEntity": ...

def GetPLMainEntity(self, arg1) -> "CNtlPLEntity":
    return CNtlPLEntity( m_pWorldItem )


# #endif
