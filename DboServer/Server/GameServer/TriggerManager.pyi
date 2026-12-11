# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TriggerManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TriggerManager.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_Trigger_MANAGER__  (preprocessor? i barely know her)
__SERVER_Trigger_MANAGER__ = True


from DboTSMain import *  # noqa: F403 (it is fine)
from NtlSingleton import *  # noqa: F403 (it is fine)


class CTriggerManager(CDboTSMain, CNtlSingleton<CTriggerManager>):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    def Init(self, bLoadEncrypt) -> None: ...


    def LoadAllTriggers(self) -> "BOOL": ...
    def LoadAllEncTriggers(self) -> "BOOL": ...

    #/////////////////////////////////////////////////////////////////////////////////


    # private:  (we are all consenting adults here)
    # Path
    self.m_strQuestPath: "CNtlString" = None
    self.m_strTriggerPath: "CNtlString" = None
    self.m_strObjectPath: "CNtlString" = None

    # public:  (we are all consenting adults here)
    self.m_defQuest: "CNtlTSMain.mapdef_TLIST" = None
    self.m_defTrigger: "CNtlTSMain.mapdef_TLIST" = None
    self.m_defObject: "CNtlTSMain.mapdef_TLIST" = None


    #//////////////////////////////////////////////////////////////////////////////////



    # public:  (we are all consenting adults here)
    def FindQuestFromTS(self, tId) -> "CNtlTSTrigger": ...
    def FindPcFromTS(self, tId) -> "CNtlTSTrigger": ...
    def FindObjectFromTS(self, tId) -> "CNtlTSTrigger": ...


GetTriggerManager = lambda : CTriggerManager.GetInstance()
g_pTriggerManager = GetTriggerManager()

# #endif
