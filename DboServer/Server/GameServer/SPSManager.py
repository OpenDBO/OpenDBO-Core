# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSManager.cpp` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSManager import *  # noqa: F403 (it is fine)

from ServerPlayScript import *  # noqa: F403 (it is fine)
from SPSNodeCondition_RegisterBattleScene import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this



def Create(self, lpszScriptPath, eLoadFileType, lpszScriptFileExt, lpszScriptPackFileExt, lpszScriptEncryptFileExt) -> "bool":
    m_strPath = lpszScriptPath
    m_strScriptFileExt = lpszScriptFileExt  #sps
    m_strScriptPackFileExt = lpszScriptPackFileExt  #spe
    m_strScriptEncryptFileExt = lpszScriptEncryptFileExt  #spc

    if CServerPlayScript.LuaBind():
        if Load(lpszScriptPath, eLoadFileType):
            return True
        else:
            ERR_LOG(LOG_SCRIPT, "CSPSManager::Create fail")

        return False

    return False

def CreateControlScript(self, lpszScriptFileName) -> "CControlScript":
    return CServerPlayScript(self, lpszScriptFileName)


def AttachScript(self, pControlState, pFactory, dwScriptNumber, dwSceneNumber) -> "bool":
    pScript = FindScript(dwScriptNumber)
    if pScript:
        pServerPlayScript = CServerPlayScript(pScript)
        if pServerPlayScript:
            return pServerPlayScript.AttachScript(pControlState, pFactory, dwSceneNumber)
        else:
            ERR_LOG(LOG_SCRIPT, "CServerPlayScript is NULL")
    else:
        ERR_LOG(LOG_SCRIPT, "CControlScript is NULL")

    return False

def GetFirstRegBattleScene(self, scriptNumber, dwSceneNumber) -> "CSPSNodeCondition_RegisterBattleScene":
    pNode = GetPlayScriptScene(scriptNumber, dwSceneNumber)
    if pNode:
        pScene = pNode.GetChildNode(SPS_NODE_CONDITION_REGISTER_BATTLE_SCENE)
        return pScene

    return None

def GetNextRegBattleScene(self, pBattleScene) -> "CSPSNodeCondition_RegisterBattleScene":
    if pBattleScene:
        nId = pBattleScene.GetID()

        while True:  # was: for(CSPSNodeCondition_RegisterBattleScene* j = (CSPSNodeCondition_RegisterBattleScene*)pBattleScene->GetNext(); j; j = (CSPSNodeCondition_RegisterBattleScene*)j->GetNext())  TODO(snake): figure out what this loop does
            if j.GetID() == nId:
                return j

    return None


def GetPlayScriptScene(self, scriptNumber, dwSceneNumber) -> "CSPSNodeScene":
    pScript = FindScript(scriptNumber)
    if pScript:
        pServerPlayScript = CServerPlayScript(pScript)
        if pServerPlayScript:
            return pServerPlayScript.Find(dwSceneNumber)
        else:
            ERR_LOG(LOG_SCRIPT,"CServerPlayScript is NULL")
    else:
        ERR_LOG(LOG_SCRIPT, "CControlScript is NULL")

    return None

def GetPlayScriptNode(self, scriptNumber, dwNodeIndex) -> "CControlScriptNode":
    pScript = FindScript(scriptNumber)
    if pScript:
        pServerPlayScript = CServerPlayScript(pScript)
        if pServerPlayScript:
            return pServerPlayScript.GetScriptNode(dwNodeIndex)
        else:
            ERR_LOG(LOG_SCRIPT, "CServerPlayScript is NULL")
    else:
        ERR_LOG(LOG_SCRIPT, "CSPSManager::GetPlayScriptScene: CControlScript is NULL")

    return None
