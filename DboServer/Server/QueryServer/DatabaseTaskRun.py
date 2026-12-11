# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/DatabaseTaskRun.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/DatabaseTaskRun.cpp` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from DatabaseTaskRun import *  # noqa: F403 (it is fine)
from QueryServer import *  # noqa: F403 (it is fine)

taskRunMutex: "CNtlMutex" = None


def __init__(self):
    if taskRunMutex == None:
        taskRunMutex = CNtlMutex

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "int":
    return NTL_SUCCESS

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def Run(self) -> None:
    while IsRunnable():
        taskRunMutex.Lock()

        GetCharDB.QueryTaskRun()
        GetAccDB.QueryTaskRun()

        taskRunMutex.Unlock()

        Wait(1)

    # end of while( m_bRunning )

def Close(self) -> None:
    CNtlRunObject.Close()
