# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsScriptAlgoAction_CCBD_Leave.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsScriptAlgoAction_CCBD_Leave.cpp` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_CCBD_Leave import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    # HERE WE END THE CCBD. CCBD SCRIPT WILL BE ERASED BY ITSELF ONCE ALL PLAYERS TELEPORTED OUT OF CCBD
    #Important: never update the m_status of this function otherwise it will break.

    #printf("CWpsScriptAlgoAction_CCBD_Leave: state %u \n", m_status);

    return m_status
