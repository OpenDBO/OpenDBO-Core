# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusPlayerEventManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusPlayerEventManager.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusPlayerEventManager.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

import vector  # surely this is on PyPI
from ..venusplayerevent import *  # noqa: F403 (it is fine)

from VenusEventBall import *  # noqa: F403 (it is fine)

from NtlResourceFileManager import *  # noqa: F403 (it is fine)

from VenusEventEnemy import *  # noqa: F403 (it is fine)


EVENT_FILE_EXE = "ent"

class CVenusPlayerEventManager:
    # public:  (we are all consenting adults here)
    FILE_HEADER = "event"
    FILE_VERSION = 0x0000000


    svdef_VenusPlayerEvent = list
    self.m_svVenusPlayerEvent: "svdef_VenusPlayerEvent" = None

    self.m_pSelectPlayerEvent: "CVenusPlayerEvent" = None

    self.m_strClumpTexturePath: "str" = None
    self.m_ClumpFileManager: "CNtlResourceFileManager" = None
    self.m_AnimationFileManager: "CNtlResourceFileManager" = None

    sldef_EventBall = list
    self.m_slEventBall: "sldef_EventBall" = None

    self.m_bCopyPlayerEvent: "RwBool" = None
    self.m_pCopyPlayerEvent: "CVenusPlayerEvent" = None

    self.m_EventEmemy: "CVenusEventEnemy" = None

    sldef_PLEntity = list
    self.m_slDamageEntity: "sldef_PLEntity" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CVenusPlayerEventManager": ...

    def Delete(self) -> None: ...
    def Create(self) -> None: ...
    def Update(self, fElapsedTime) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def GetPlayerEvent(self, strName) -> "CVenusPlayerEvent": ...
    def CreatePlayerEvent(self, strName, pSrcPlayerEvent=None) -> "CVenusPlayerEvent": ...
    def DeletePlayerEvent(self, strName) -> "RwBool": ...

    def SetSelectPlayerEvent(self, pPlayerEvent) -> None: ...
    def DeleteEffectEntity(self) -> None: ...

    def Save(self, strPathName) -> "RwBool": ...
    def Load(self, strPathName) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def SetCopyPlayerEvent(self, bCopy, pCopyPlayerEvent=None) -> None: ...

def SetCopyPlayerEvent(self, bCopy, pCopyPlayerEvent) -> None:
    m_bCopyPlayerEvent = bCopy
    m_pCopyPlayerEvent = pCopyPlayerEvent
