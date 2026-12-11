# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeGameStage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeGameStage.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSNODEGAME_STAGE__  (preprocessor? i barely know her)
__SERVER_TQSNODEGAME_STAGE__ = True


from ControlScriptNodeState import *  # noqa: F403 (it is fine)


class CTQSNodeGameStage(CControlScriptNodeState):

    # public:  (we are all consenting adults here)
    def __init__(self, dwStageNumber, ctrlScrNodeID=TQS_NODE_STATE_GAME_STAGE, lpszName="TQS_NODE_STATE_GAME_STAGE"): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self) -> "bool":
        return CControlScriptNode.Create(True)

    def GetStageNumber(self) -> "DWORD":
        return m_dwStageNumber


    # private:  (we are all consenting adults here)

    self.m_dwStageNumber: "DWORD" = None


# #endif
