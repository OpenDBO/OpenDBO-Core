# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillHTBRpResult.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SkillHTBRpResult.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: SkillHTBRpResult.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2008. 11. 26
# Abstract		: HTB Skill RP Result
#
# Desc         :
#


# #ifndef __NTL_HTBSKILL_RPRESULT_H__  (preprocessor? i barely know her)
__NTL_HTBSKILL_RPRESULT_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

class CSkillHTBRpResult(CNtlPLGui, RWS.CEventHandler):
    # private:  (we are all consenting adults here)

    self.m_pflaResult: "gui.CFlash" = None
    self.m_bAddUpdate: "RwBool" = None

    # protected:  (we are all consenting adults here)

    self.m_slotMovieEnd: "gui.CSlot" = None

    # private:  (we are all consenting adults here)

    def LoadFlash(self, pFlashName) -> None: ...
    def DestroyFlash(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...

    def Destroy(self) -> None: ...

    #! Operation
    def Update(self, fElapsed) -> None: ...

    #! Attibutes

    #! Event
    def HandleEvents(self, msg) -> None: ...

    # public:  (we are all consenting adults here)

    def OnMovieEnd(self, pComponent) -> None: ...

# #endif
