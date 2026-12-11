# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeGameStage.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeGameStage.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TQSNodeGameStage import *  # noqa: F403 (it is fine)



def __init__(self, dwStageNumber, ctrlScrNodeID=TQS_NODE_STATE_GAME_STAGE*/, lpszName="TQS_NODE_STATE_GAME_STAGE"*/):
    super().__init__()  # was a C++ initializer list: m_dwStageNumber(dwStageNumber), CControlScriptNodeState(ctrlScrNodeID, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
