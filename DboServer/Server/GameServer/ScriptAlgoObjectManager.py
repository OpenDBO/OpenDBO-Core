# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoObjectManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoObjectManager.cpp` (193 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoObjectManager import *  # noqa: F403 (it is fine)
from WpsAlgoObject import *  # noqa: F403 (it is fine)
from TqsAlgoObject import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from World import *  # noqa: F403 (it is fine)
from WorldPlayScriptManager import *  # noqa: F403 (it is fine)
from TimeQuestScriptManager import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)


def __init__(self):
    m_dwHandle = 0
    m_setScriptObjects.clear()

def __del__(self):
    pass  # TODO(snake): port the rest of this



def TickProcess(self, dwTickDiff) -> None:
    for d in :vector<CScriptAlgoObject*>.iterator it = m_setRemoveScriptObjects.begin(); it != m_setRemoveScriptObjects.end(); it += 1:
        pScript = *it

        m_setScriptObjects.erase(pScript.GetHandle())
        m_vecHandle.push_back(pScript.GetHandle())
        SAFE_DELETE(pScript)
    m_setRemoveScriptObjects.clear()

    for d in :map<DWORD, CScriptAlgoObject*>.iterator it = m_setScriptObjects.begin(); it != m_setScriptObjects.end(); it += 1:
        pObject = it.second
        if not pObject.IsPaused():
            pObject.OnUpdate(dwTickDiff)

def GenerateHandle(self) -> "DWORD":
    dwHandle = INVALID_DWORD

    if m_vecHandle.size() > 0:
        dwHandle = m_vecHandle.front()
        m_vecHandle.erase(m_vecHandle.begin())
    else:
        dwHandle = m_dwHandle += 1

    if dwHandle == INVALID_DWORD:
        ERR_LOG(LOG_SCRIPT, "ERROR: FAILED TO CREATE HANDLE !!!")

    return dwHandle


def CreateWpsObject(self, scriptTblidx, rbStart, pPlayer=None*/) -> "CWpsAlgoObject":
    pWorldPlayTbldat = g_pTableContainer.GetWorldPlayTable().FindData(scriptTblidx)  #check if script exist in table
    if pWorldPlayTbldat == None:
        ERR_LOG(LOG_SYSTEM, "ERROR: WPS-Script %u does not exist in table\n", scriptTblidx)
        return None

    if g_pWorldPlayScriptManager.FindScript(scriptTblidx) == None:
        ERR_LOG(LOG_SYSTEM, "ERROR: WPS-Script %u is not loaded\n", scriptTblidx)
        return None

    pObject = None

    pObject = GetWpsObject(scriptTblidx)  #check if script already exist and is shared
    if pObject:
        if pObject.GetExecuterType() == WORLDPLAY_EXECUTER_TS and pObject.GetWorld() and pObject.GetWorld().GetTbldat().bDynamic == False:  #only share if not in dynamic(dungeon) world. If share in dungeon then summoning the objects at master class(wps 6005) does not work
            return pObject
        elif pPlayer and pPlayer.GetParty() and pPlayer.GetTMQ():  # To avoid quest start multiple WPS script for TMQ.
            if pPlayer.GetParty().MemberHasScript(scriptTblidx, SSD_SCRIPT_TYPE_WPS):
                return pObject

    dwHandle = GenerateHandle()
    if dwHandle == INVALID_DWORD:
        return None

    pObject = CWpsAlgoObject(scriptTblidx, pWorldPlayTbldat, dwHandle)
    if pObject == None:
        return None

    rbStart = True
    #	ERR_LOG(LOG_SYSTEM, "CScriptAlgoObjectManager::CreateWpsObject: scriptTblidx %u \n", scriptTblidx);
    m_setScriptObjects.insert(

    return pObject


def CreateTqsObject(self, scriptTblidx, pTimeQuestTbldat) -> "CTqsAlgoObject":
    if g_pTimeQuestScriptManager.FindScript(scriptTblidx) == None:
        ERR_LOG(LOG_SYSTEM, "ERROR: TQS-Script %u is not loaded\n", scriptTblidx)
        return None

    pObject = None

    dwHandle = GenerateHandle()
    if dwHandle == INVALID_DWORD:
        return None

    pObject = CTqsAlgoObject(scriptTblidx, pTimeQuestTbldat, dwHandle)
    if pObject == None:
        return None


    #ERR_LOG(LOG_SYSTEM, "CScriptAlgoObjectManager::CreateTqsObject: scriptTblidx %u \n", scriptTblidx);
    m_setScriptObjects.insert(

    return pObject


def DestroyScript(self, pScript) -> None:
    if pScript:
        if pScript.GetPlayersCount() > 0:
            ERR_LOG(LOG_GENERAL, "IMPORTANT-ERROR: TRYING TO DELETE SCRIPT WHILE PLAYERS STILL INSIDE")
        m_setRemoveScriptObjects.push_back(pScript)


def GetWpsObject(self, scriptTblidx) -> "CWpsAlgoObject":
    for d in :map<DWORD, CScriptAlgoObject*>.iterator it = m_setScriptObjects.begin(); it != m_setScriptObjects.end(); it += 1:
        pObject = it.second
        if pObject:
            if pObject.GetScriptID() == scriptTblidx:
                if pObject.GetShareType() == WORLDPLAY_SHARE_PARTY:  #return script only if it is shared
                    return pObject

                break

    return None

def Find(self, dwHandle) -> "CScriptAlgoObject":
    dict.iterator it = m_setScriptObjects.find(dwHandle)
    if it != m_setScriptObjects.end():
        return it.second

    return None

from World import *  # noqa: F403 (it is fine)
def LogAllActiveScripts(self) -> None:
    for d in :map<DWORD, CScriptAlgoObject*>.iterator it = m_setScriptObjects.begin(); it != m_setScriptObjects.end(); it += 1:
        pObject = it.second
        if pObject:
            if pObject.GetWorld():
                ERR_LOG(LOG_GENERAL, "WPS: %u Running. Playercount %u, WorldTblidx %u, WorldID %u", pObject.GetScriptID(), pObject.GetPlayersCount(), pObject.GetWorld().GetIdx(), pObject.GetWorld().GetID())
            else:
                ERR_LOG(LOG_GENERAL, "WPS: %u Running. Playercount %u", pObject.GetScriptID(), pObject.GetPlayersCount())
