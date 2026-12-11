# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeScene.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeScene.cpp` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeScene import *  # noqa: F403 (it is fine)



def __init__(self, dwSceneNumber, lpszSceneName):
    super().__init__()  # was a C++ initializer list: m_dwSceneNumber(dwSceneNumber), CControlScriptNodeState(SPS_NODE_STATE_SCENE, lpszSceneName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
