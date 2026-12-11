# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsNodeAction_DWC_reward.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsNodeAction_DWC_reward.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_DWC_REWARD__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_DWC_REWARD__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CWpsNodeAction_DWC_reward(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def CheckParameter(self) -> "bool":
        return True

    def AddParam(self, pNode) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_dwcTblidx: "TBLIDX" = None
    self.m_byMissionIndex: "BYTE" = None  # index into sDWC_TBLDAT::aMissionTblidx, the script counts from 1



# #endif
