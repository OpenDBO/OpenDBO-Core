# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/MeHaterManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/MeHaterManager.cpp` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from MeHaterManager import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, pChar) -> "bool":
    if pChar:
        m_pChar = pChar
        return m_cContainerMeHater.Create(pChar, self)

    ERR_LOG(LOG_SYSTEM, "fail : NULL == pBot")
    return False


def Destroy(self) -> None:
    m_cContainerMeHater.Destroy()


def Init(self) -> None:
    m_cContainerMeHater.Destroy()
