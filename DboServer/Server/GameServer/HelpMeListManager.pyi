# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/HelpMeListManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/HelpMeListManager.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_HELPMELISTMANAGER_H__  (preprocessor? i barely know her)
__INC_DBOG_HELPMELISTMANAGER_H__ = True


CNpc = object  # forward declaration (python: "what is a forward declaration")
CCharacter = object  # forward declaration (python: "what is a forward declaration")
from NtlSharedType import *  # noqa: F403 (it is fine)

class CHelpMeListManager:
    @dataclass  # was a struct
    class sHELPMEDATA:
        self.hTarget: "HOBJECT" = None
        self.hCallMe: "HOBJECT" = None
        self.bSend: "bool" = None

    HELPME_MAP = dict
    HELPME_VAL = HELPME_MAP.value_type


    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pNpc) -> "bool": ...
    def AddHelpMeObj(self, hTarget, hCallMe) -> None: ...
    def SendBotCautionHelpMe(self, hTarget, bIsRequester) -> None: ...
    def SetSend(self, hTarget) -> None: ...
    def FindHelpMeObj(self, hTarget) -> "HOBJECT": ...
    def DeleteHelpMeObj(self, hTarget) -> None: ...
    def AllDeleteHelpMeObj(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_bIsDestroy: "bool" = None
    self.m_mapHelpMeList: "HELPME_MAP" = None
    self.m_pBotNpc: "CNpc" = None


# #endif
