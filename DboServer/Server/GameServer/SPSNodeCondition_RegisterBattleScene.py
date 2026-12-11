# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeCondition_RegisterBattleScene.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeCondition_RegisterBattleScene.cpp` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeCondition_RegisterBattleScene import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(SPS_NODE_CONDITION_REGISTER_BATTLE_SCENE, lpszName)
    m_ePlayType = SPS_BS_PLAY_UNLIMIT

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "play type") == 0:
        sub = pNode.GetName()

        if _stricmp(sub, "unlimit") == 0:
            m_ePlayType = SPS_BS_PLAY_UNLIMIT
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(sub, "once") == 0:
            m_ePlayType = SPS_BS_PLAY_ONCE
            return CControlScriptNode.AddParam(pNode)

        print("CSPSNodeCondition_RegisterBattleScene: sub [%s] not exist \n", sub)
        return False

    print("CSPSNodeCondition_RegisterBattleScene: [%s] not exist \n", name)
    return False
