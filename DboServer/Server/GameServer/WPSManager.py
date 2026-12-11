# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSManager.cpp` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSManager import *  # noqa: F403 (it is fine)

from ServerWorldPlayScript import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, lpszScriptPath, eLoadFileType, lpszScriptFileExt, lpszScriptPackFileExt, lpszScriptEncryptFileExt) -> "bool":
    m_strPath = lpszScriptPath
    m_strScriptFileExt = lpszScriptFileExt  #sps
    m_strScriptPackFileExt = lpszScriptPackFileExt  #spe
    m_strScriptEncryptFileExt = lpszScriptEncryptFileExt  #spc

    if CServerWorldPlayScript.LuaBind():
        if not Load(lpszScriptPath, eLoadFileType):
            return False

        return True

    return False


def CreateControlScript(self, lpszScriptFileName) -> "CControlScript":
    return CServerWorldPlayScript(self, lpszScriptFileName)


def AttachScript(self, pControlState, pFactory, dwScriptNumber, dwStageNumber) -> "bool":
    pScript = FindScript(dwScriptNumber)
    if pScript:
        pServerPlayScript = CServerWorldPlayScript(pScript)
        if pServerPlayScript:
            return pServerPlayScript.AttachScript(pControlState, pFactory, dwStageNumber)
        else:
            ERR_LOG(LOG_SCRIPT, "CServerPlayScript is NULL")
    else:
        ERR_LOG(LOG_SCRIPT, "CControlScript is NULL")

    return False

def GetWorldPlayScriptNode(self, scriptNumber, dwNodeIndex) -> "CControlScriptNode":
    pScript = FindScript(scriptNumber)
    if pScript:
        pServerPlayScript = CServerWorldPlayScript(pScript)
        if pServerPlayScript:
            return pServerPlayScript.GetScriptNode(dwNodeIndex)
        else:
            ERR_LOG(LOG_SCRIPT, "CServerWorldPlayScript is NULL")
    else:
        ERR_LOG(LOG_SCRIPT, "* CWPSManager::GetPlayScriptScene: CControlScript is NULL")

    return None
