# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/DynamicFieldSystem.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/DynamicFieldSystem.cpp` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from DynamicFieldSystem import *  # noqa: F403 (it is fine)
from QueryServer import *  # noqa: F403 (it is fine)
from Repository.DynamicFieldRepository import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    Destroy()



def Init(self) -> None:
    # defaults when no progress is stored yet (fresh database)
    m_dwCurCount = 0
    m_dwMaxCount = 0

    item = g_pDynamicFieldRepository.GetCount()
    if item:
        i = item.Fetch()
        if i:
            m_dwCurCount = i.GetDWORD()

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this
