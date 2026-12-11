# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsNodeAction_CCBD_stage.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsNodeAction_CCBD_stage.cpp` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WpsNodeAction_CCBD_stage import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_CCBD_STAGE, lpszName)
    m_byStage = INVALID_BYTE
    m_bDirectPlay = True

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "stage") == 0:
        m_byStage = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWpsNodeAction_CCBD_stage: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()
    value = pNode.GetValue()


    if _stricmp(name, "direct play") == 0:
        if _stricmp(value, "false") == 0:
            m_bDirectPlay = False
        else:
            m_bDirectPlay = True

        return CControlScriptNode.AddParam(pNode)

    print("CWpsNodeAction_CCBD_stage: [%s] not exist \n", name)
    return False
