# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BuffLinkedObject.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BuffLinkedObject.cpp` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BuffLinkedObject import *  # noqa: F403 (it is fine)


def __init__(self, pBuff):
    Init()
    m_pBuffRef = pBuff

def __del__(self):
    Destroy()


def Init(self) -> None:
    m_pBuffRef = None
    m_bIsBuffRemoved = False

def Destroy(self) -> None:
    m_pBuffRef = None

def GetBuffRef(self) -> "CBuff":
    return m_pBuffRef
