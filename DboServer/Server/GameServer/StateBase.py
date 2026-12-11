# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/StateBase.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/StateBase.cpp` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from StateBase import *  # noqa: F403 (it is fine)

def __init__(self, stateID):
    self.m_stateID = stateID
    self.m_prevStateID = INVALID_BYTE
    self.m_nextStateID = INVALID_BYTE
    self.m_dwTime = 0
    self.m_bFinish = False
    self.m_pvInitialData = None
    self.m_pvReferenceDataForExiting = None

def __del__(self):
    pass  # TODO(snake): port the rest of this
