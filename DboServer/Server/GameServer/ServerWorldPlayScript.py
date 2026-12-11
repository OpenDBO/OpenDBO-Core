# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ServerWorldPlayScript.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ServerWorldPlayScript.cpp` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ServerWorldPlayScript import *  # noqa: F403 (it is fine)

from WPSScript import *  # noqa: F403 (it is fine)
from NtlLuaState import *  # noqa: F403 (it is fine)


def LuaBind(self) -> "bool":
    WPSLua_Setup()

    return True


def __init__(self, pManager, lpszFileName):
    super().__init__()  # was a C++ initializer list: CControlScript(pManager, lpszFileName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Init(self) -> None:
    m_gameStageList.clear()


def Load(self, lpszScriptFile) -> "bool":
    s_pCurScriptWPS = self
    s_pCurNodeWPS = None

    if GetWPSLuaState().RunScript(lpszScriptFile):
        if s_pCurNodeWPS:
            pNode = None

            if s_pCurNodeWPS.GetParent():
                pNode = s_pCurNodeWPS.GetParent()
            else:
                pNode = s_pCurNodeWPS

            print("CServerWorldPlayScript: %s: The node is not over. (Make sure that the node that is to be closed, End().) \n", pNode.GetName())

            return False

        return True
    else:
        s_pCurScriptWPS = None
        s_pCurNodeWPS = None
        print("WPS Run fail. script file[%s] \n", lpszScriptFile)

    return False

def CheckIntegrity(self) -> "bool":
    for d in :map<BYTE, CControlScriptNodeState*>.iterator it = m_gameStageList.begin(); it != m_gameStageList.end(); it += 1:
        pStage = it.second

        if not pStage.CheckIntegrity():
            return False

    return True


def Find(self, byStageNumber) -> "CControlScriptNodeState":
    dict.iterator it = m_gameStageList.find(byStageNumber)
    if it == m_gameStageList.end():
        #	printf("CServerWorldPlayScript: Cant find dwStageNumber %u from file %s \n", byStageNumber, GetFileName());
        return None

    return it.second

def AddStage(self, byStageNumber, pScene) -> "bool":
    dict.iterator it = m_gameStageList.find(byStageNumber)
    if it != m_gameStageList.end():
        print("CServerWorldPlayScript: %s : Add Stage fail. StageNumber[%d]\n", GetFileName(), byStageNumber)
        return False

    m_gameStageList.insert(std.make_pair(byStageNumber, pScene))
    return True


def AttachScript(self, pControlState, pFactory, byStageNumber) -> "bool":
    pScene = Find(byStageNumber)
    if pScene:
        if not pScene.AttachScript(pControlState, pFactory, False):
            ERR_LOG(LOG_SCRIPT, "Attach stage fail. StageNumber[%u]", byStageNumber)
            return False

        return True

    return False
