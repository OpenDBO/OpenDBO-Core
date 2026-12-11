# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/PartyHelpData.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/PartyHelpData.cpp` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from PartyHelpData import *  # noqa: F403 (it is fine)


def __init__(self):
    hTarget = INVALID_HOBJECT
    dwAggroPoint = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this



def IsSaveCallObj(self, hCallObj) -> "bool":
    it = mapCallObj.find(hCallObj)
    if it != mapCallObj.end():
        return True

    return False


def AddCallObj(self, hCallObj) -> None:
    if not IsSaveCallObj(hCallObj):
        mapCallObj.insert(CALLOBJ_VAL(hCallObj, hCallObj))


def DeleteCallObj(self, hCallObj) -> None:
    mapCallObj.erase(hCallObj)
