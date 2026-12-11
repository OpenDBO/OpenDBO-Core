# -*- coding: utf-8 -*-
"""
DboClient/Client/Thread/GameLoadingThread.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Thread/GameLoadingThread.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: GameLoadingThread.h
# Author		: Jeong Ho, Rho
# Copyright		: (주)NTL
# Date			: 2006. 1. 3
# Abstract		: Game loading scene
#
# Desc         :
#

# #ifndef __GAME_LOADING_THREAD_H__  (preprocessor? i barely know her)
__GAME_LOADING_THREAD_H__ = True


from Thread import *  # noqa: F403 (it is fine)

CGameStage = object  # forward declaration (python: "what is a forward declaration")


class CGameLoadingThread(CThread):
    # Declarations
    # public:  (we are all consenting adults here)
    class eGAME_LOAD_STATE(IntEnum):
        eGAME_LOAD_STATE_WAIT = auto()
        eGAME_LOAD_STATE_LOADING = auto()
        eGAME_LOAD_STATE_LOADED = auto()

    # Member variables
    # protected:  (we are all consenting adults here)

    self.m_pGameStage: "CGameStage" = None

    self.m_clCSLoaded: "CCriticalSection" = None
    self.m_eGameLoadState: "eGAME_LOAD_STATE" = None

    self.m_pDevice: "LPDIRECT3DDEVICE9" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pGameStage): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def ThreadCallBackFunc(self, pParam) -> "int": ...

    def GetLoadState(self) -> "eGAME_LOAD_STATE": ...

    # Implementations
    # protected:  (we are all consenting adults here)

    def SetLoadState(self, eState) -> None: ...

# #endif
