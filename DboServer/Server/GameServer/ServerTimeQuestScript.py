# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ServerTimeQuestScript.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ServerTimeQuestScript.cpp` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ServerTimeQuestScript import *  # noqa: F403 (it is fine)

from TQSScript import *  # noqa: F403 (it is fine)
from NtlLuaState import *  # noqa: F403 (it is fine)



def LuaBind(self) -> "bool":
    TQSLua_Setup()

    return True


def __init__(self, pManager, lpszFileName):
    super().__init__()  # was a C++ initializer list: CControlScript(pManager, lpszFileName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this



def Init(self) -> None:
    m_gameStageList.clear()

def Load(self, lpszScriptFile) -> "bool":
    s_pCurScriptTQS = self
    s_pCurNodeTQS = None

    if GetTQSLuaState().RunScript(lpszScriptFile):
        if s_pCurNodeTQS:
            pNode = None

            if s_pCurNodeTQS.GetParent():
                pNode = s_pCurNodeTQS.GetParent()
            else:
                pNode = s_pCurNodeTQS

            print("CServerTimeQuestScript: %s: The node is not over. (Make sure that the node that is to be closed, End().) \n", pNode.GetName())

            return False

        return True
    else:
        s_pCurScriptTQS = None
        s_pCurNodeTQS = None
        print("TQS Run fail. script file[%s] \n", lpszScriptFile)

    return False

def CheckIntegrity(self) -> "bool":
    for d in :map<DWORD, CControlScriptNodeState*>.iterator it = m_gameStageList.begin(); it != m_gameStageList.end(); it += 1:
        pStage = it.second

        if not pStage.CheckIntegrity():
            return False

    return True


def Find(self, dwStageNumber) -> "CControlScriptNodeState":
    dict.iterator it = m_gameStageList.find(dwStageNumber)
    if it == m_gameStageList.end():
        #	printf("CServerTimeQuestScript: Cant find dwStageNumber %u from file %s \n", dwStageNumber, GetFileName());
        return None

    return it.second

def AddStage(self, dwStageNumber, pScene) -> "bool":
    dict.iterator it = m_gameStageList.find(dwStageNumber)
    if it != m_gameStageList.end():
        print("CServerTimeQuestScript: %s : Add Stage fail. StageNumber[%d]\n", GetFileName(), dwStageNumber)
        return False

    m_gameStageList.insert(std.make_pair(dwStageNumber, pScene))
    return True


def AttachScript(self, pControlState, pFactory, dwStageNumber) -> "bool":
    pScene = Find(dwStageNumber)
    if pScene:
        if not pScene.AttachScript(pControlState, pFactory, False):
            ERR_LOG(LOG_SCRIPT, "Attach stage fail. StageNumber[%u]", dwStageNumber)
            return False

        return True
    else:
        ERR_LOG(LOG_SCRIPT, "can not find stage. Stage Number[%u]", dwStageNumber)

    return False
