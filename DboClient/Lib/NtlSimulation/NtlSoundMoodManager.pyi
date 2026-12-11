# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSoundMoodManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSoundMoodManager.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSoundMoodManager.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			:
# Update		: 2009. 3. 11
# Abstract		: Simulation sound mood manager
#
# Desc         : 사운드의 단순 play가 아닌 데이터에 따른 상황 연출을 관리한다

# #ifndef __NTL_SOUND_MOOD_MANAGER_H__  (preprocessor? i barely know her)
__NTL_SOUND_MOOD_MANAGER_H__ = True

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSoundNode import *  # noqa: F403 (it is fine)

sWORLD_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sGU_PLAY_BGM = object  # forward declaration (python: "what is a forward declaration")
CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CNtlSoundNode = object  # forward declaration (python: "what is a forward declaration")


class CNtlSoundMoodManager(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sPLAY_BGM:
        self.hHandle: "SOUND_HANDLE" = None

    LIST_SOUND_NODE = list

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlSoundMoodManager":
        return m_pInstance
    def CreateInstance(self) -> "RwBool": ...
    def DestroyInstance(self) -> "VOID": ...

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> "VOID": ...

    def Condition_EnterWorld(self, pWorldTblData) -> "VOID": ...
    def Condition_AskPlay_from_Server(self, pPlayBGM) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, pMsg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CNtlSoundMoodManager" = None

    self.m_tTMQ_BGM: "sPLAY_BGM" = None
    self.m_listSoundNode: "LIST_SOUND_NODE" = None


def GetNtlSoundMoodManager() -> "CNtlSoundMoodManager":
    return CNtlSoundMoodManager.GetInstance()

# #endif
