# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ServerNaviLog.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ServerNaviLog.cpp` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ServerNaviLog import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    Destroy()



def Create(self) -> "bool":
    return True

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    pass  # TODO(snake): port the rest of this

def Log(self, pLog, *args) -> None:
    pFile: "FILE" = None
    fopen_s(pFile, "pelog.txt", "a")
    if pFile:
        fprintf_s(pFile, "%s\n", pLog)

        fclose(pFile)
