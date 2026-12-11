# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TQSManager.cpp` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TQSManager import *  # noqa: F403 (it is fine)

from ServerTimeQuestScript import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, lpszScriptPath, eLoadFileType, lpszScriptFileExt, lpszScriptPackFileExt, lpszScriptEncryptFileExt) -> "bool":
    m_strPath = lpszScriptPath
    m_strScriptFileExt = lpszScriptFileExt  #tqs
    m_strScriptPackFileExt = lpszScriptPackFileExt  #tqe
    m_strScriptEncryptFileExt = lpszScriptEncryptFileExt  #tqc

    if CServerTimeQuestScript.LuaBind():
        if not Load(lpszScriptPath, eLoadFileType):
            return False

        return True

    return False

def CreateControlScript(self, lpszScriptFileName) -> "CControlScript":
    return CServerTimeQuestScript(self, lpszScriptFileName)


def AttachScript(self, pControlState, pFactory, dwScriptNumber, dwStageNumber) -> "bool":
    pScript = FindScript(dwScriptNumber)
    if pScript:
        pServerScript = CServerTimeQuestScript(pScript)
        if pServerScript:
            return pServerScript.AttachScript(pControlState, pFactory, dwStageNumber)
        else:
            ERR_LOG(LOG_SCRIPT, "CServerTimeQuestScript is NULL")
    else:
        ERR_LOG(LOG_SCRIPT, "CControlScript is NULL")

    return False
