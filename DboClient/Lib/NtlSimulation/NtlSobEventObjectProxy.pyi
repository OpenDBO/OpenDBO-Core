# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobEventObjectProxy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobEventObjectProxy.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: CNtlSobEventObjectProxy
# Author		: agebreak
# Copyright		: (주)NTL
# Date			: 2007. 9. 4
# Abstract		: Simulation Event object Proxy
#
# Desc         :
#

# pragma once: Python only imports a module once, so this is now a feature

CNtlPLObject = object  # forward declaration (python: "what is a forward declaration")

from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)

class CNtlSobEventObjectProxy(CNtlSobProxy):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)

    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Create(self, uiCompType) -> "RwBool": ...
    def Destroy(self, arg1) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, msg) -> None: ...

    #-------------------------------------------------------------------------------
    # event handler
    #-------------------------------------------------------------------------------
    def SobCreateEventHandler(self, pMsg) -> None: ...

    #---------------------------------------------------
    # main presentation entity에 관련된 함수
    #---------------------------------------------------

    #
    # transform에 관현된 함수.

    def SetPosition(self, pPos) -> None: ...
    def SetDirection(self, pDir) -> None: ...
    def SetAngleY(self, fAngle) -> None: ...

    #
    # entity 정보에 관한 함수.
    def GetPLMainEntity(self) -> "CNtlPLEntity": ...  #/< presentation main entity
    def GetPLEntityWidth(self) -> "RwReal": ...  #/< pl entity의 폭을 얻어온다.
    def GetPLEntityHeight(self) -> "RwReal": ...  #/< pl entity의 높이를 얻어온다.
    def GetPLEntityDepth(self) -> "RwReal": ...  #/< pl entity의 depth을 얻어온다.

    # protected:  (we are all consenting adults here)

    #
    # trigger object 이름 생성.
    def CreatePLObjectName(self) -> None: ...
    def DeletePLObjectName(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pPLObject: "CNtlPLObject" = None
    /** trigger object */
    self.m_fObjectWidth: "RwReal" = None
    /** trigger object width */
    self.m_fObjectHeight: "RwReal" = None
    /** trigger object height */
    self.m_fObjectDepth: "RwReal" = None
    /** trigger object depth */

def GetPLMainEntity(self, arg1) -> "CNtlPLEntity":
    return CNtlPLEntity( m_pPLObject )
