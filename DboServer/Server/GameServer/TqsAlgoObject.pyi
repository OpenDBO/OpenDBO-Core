# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoObject.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_OBJECT_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_OBJECT_H__ = True

from ScriptAlgoObject import *  # noqa: F403 (it is fine)
from TimeQuestTable import *  # noqa: F403 (it is fine)

CTimeQuest = object  # forward declaration (python: "what is a forward declaration")

class CTqsAlgoObject(CScriptAlgoObject):

    # public:  (we are all consenting adults here)

    def __init__(self, tblidx, pTimeQuestTbldat, dwHandle): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Start(self) -> None: ...
    def Stop(self, bEnterFailStage=False, bRemoveFromWorld=True) -> None: ...  # !IMPORTANT! ONLY CALL BY MAIN-THREAD

    # public:  (we are all consenting adults here)

    def GetTimeQuestTbldat(self) -> "sTIMEQUEST_TBLDAT":
        return m_pTimeQuestTbldat

    def SetTimeQuest(self, pTqs) -> None:
        m_pTimeQuest = pTqs

    def GetTimeQuest(self) -> "CTimeQuest":
        return m_pTimeQuest

    # private:  (we are all consenting adults here)

    self.m_pTimeQuestTbldat: "sTIMEQUEST_TBLDAT" = None

    self.m_pTimeQuest: "CTimeQuest" = None



# #endif
