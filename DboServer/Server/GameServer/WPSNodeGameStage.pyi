# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeGameStage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeGameStage.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPS_NODE_GAMESTAGE__  (preprocessor? i barely know her)
__SERVER_WPS_NODE_GAMESTAGE__ = True

from ControlScriptNodeState import *  # noqa: F403 (it is fine)


class CWPSNodeGameStage(CControlScriptNodeState):

    # public:  (we are all consenting adults here)
    def __init__(self, byStageNumber, ctrlScrNodeID=WPS_NODE_STATE_GAME_STAGE, lpszNodeName="WPS_NODE_STATE_GAME_STAGE"): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self) -> "bool":
        return CControlScriptNode.Create(True)

    def GetStageNumber(self) -> "BYTE":
        return m_byStageNumber



    # private:  (we are all consenting adults here)

    self.m_byStageNumber: "BYTE" = None



# #endif
