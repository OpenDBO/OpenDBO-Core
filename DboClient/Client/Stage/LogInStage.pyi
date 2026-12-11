# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/LogInStage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Stage/LogInStage.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: LogInStage.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 17
# Abstract		: Login stage class
#
# Desc         :
#

# #ifndef __LOGIN_STAGE_H__  (preprocessor? i barely know her)
__LOGIN_STAGE_H__ = True

from NtlStage import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from eventtimer import *  # noqa: F403 (it is fine)

CLogInGuiGroup = object  # forward declaration (python: "what is a forward declaration")
CLogInStageState = object  # forward declaration (python: "what is a forward declaration")

class CLogInStage(CNtlStage, RWS.CEventHandler):
    # private:  (we are all consenting adults here)

    self.m_bAutoLogIn: "RwBool" = None
    self.m_pState: "CLogInStageState" = None
    self.m_pGuiGroup: "CLogInGuiGroup" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pStageName): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    # event handler
    # private:  (we are all consenting adults here)

    def EventProcUpdateTick(self, fElapsed) -> None: ...
    def LogInServerConnect(self, pMsg) -> None: ...
    def LobbyServerConnect(self, pMsg) -> None: ...
    def LoginStageStateEnter(self, pMsg) -> None: ...
    def LoginStageStateExit(self, pMsg) -> None: ...
    def LogInStageTimeOutEventHandler(self, msg) -> None: ...
    def LogInMessageEventHandler(self, msg) -> None: ...

    # public:  (we are all consenting adults here)
    def ActionGameExit(self) -> "int": ...

# #endif
