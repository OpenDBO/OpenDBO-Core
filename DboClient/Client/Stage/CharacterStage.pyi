# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/CharacterStage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Stage/CharacterStage.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: CharacterStage.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 11. 28
# Abstract		: Character stage class
#
# Desc         :
#

# #ifndef __CHARACTER_STAGE_H__  (preprocessor? i barely know her)
__CHARACTER_STAGE_H__ = True

from NtlStage import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from eventtimer import *  # noqa: F403 (it is fine)

from NtlPLDummyWorld import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLSky import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from CharGuiGroup import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

from DboEvent import *  # noqa: F403 (it is fine)


CCharStageState = object  # forward declaration (python: "what is a forward declaration")
class CCharacterStage(CNtlStage, RWS.CEventHandler):
    # private:  (we are all consenting adults here)

    self.m_pState: "CCharStageState" = None  # character stage state

    self.m_pWorldEntity: "CNtlPLDummyWorld" = None  # Dummy World
    self.m_pObjectEntity: "CNtlPLObject" = None  # Base Object
    self.m_pSkyEntity: "CNtlPLSky" = None  # Sky

    self.m_pAvatar: "CNtlSobAvatar" = None  # Avatar
    self.m_iAvatarRotState: "RwInt32" = None  # Avatar Rotation State
    self.m_fRotSpeedPerSec: "RwReal" = None  # Avatar Rotation Speed

    self.m_pGuiGroup: "CCharGuiGroup" = None  # Gui Group

    self.m_pLtAmbient: "RpLight" = None  # Ambient Light
    self.m_pLtDirectional: "RpLight" = None  # Directional Light
    self.m_bWorldAddCamera: "RwBool" = None  # World Add/Remove


    # private:  (we are all consenting adults here)
    # event handler
    def EventProcUpdateTick(self, fElapsed) -> None: ...

    # Change Create
    def CreateDummyAvatar(self, byRace, byClass, byGender, byFace, byHair, bySkinColor, byHairColor) -> None: ...
    def CreateDownLoadAvatar(self, pCharInfo) -> None: ...

    def CreateBackGroundStage(self, uiRace) -> None: ...
    def DestroyAvatar(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, pStageName): ...
    def __del__(self): ...

    def Init(self) -> None: ...
    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)
    def OnTimer(self) -> None: ...

# #endif
