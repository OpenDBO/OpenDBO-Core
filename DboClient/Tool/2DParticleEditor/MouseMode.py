# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/MouseMode.py

Python module, lovingly hand-ported from `DboClient/Tool/2DParticleEditor/MouseMode.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from MouseMode import *  # noqa: F403 (it is fine)

def __init__(self):
    m_byMode = 0xFF

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetMode(self, byMode) -> None:
    m_byMode = byMode

def GetMode(self) -> "RwUInt8":
    return m_byMode
