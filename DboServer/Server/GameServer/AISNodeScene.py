# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeScene.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AISNodeScene.cpp` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AISNodeScene import *  # noqa: F403 (it is fine)

from AISNodeState import *  # noqa: F403 (it is fine)



def __init__(self, dwSceneNumber, lpszSceneName):
    super().__init__()  # was a C++ initializer list: m_dwSceneNumber(dwSceneNumber), m_bIsDestroy(false), CControlScriptNodeState(AIS_NODE_STATE_SCENE, lpszSceneName)

def __del__(self):
    pass  # TODO(snake): port the rest of this



def AddState(self, pState) -> "bool":
    it = m_mapState.find(pState.GetStateID())
    if it != m_mapState.end():
        print("CAISNodeScene::AddState: %s dwNodexIndex %u already exist\n", self.GetName(), pState.GetStateID())
        return False

    m_mapState.insert(std.make_pair(pState.GetStateID(), pState))

    return True

def FindState(self, nStateID) -> "CAISNodeState":
    it = m_mapState.find(nStateID)
    if it == m_mapState.end():
        return None

    return it.second
