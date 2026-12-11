# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceTraceSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceTraceSystem.cpp` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlResourceTraceSystem import *  # noqa: F403 (it is fine)

def __init__(self, strName):
    super().__init__()  # was a C++ initializer list: CNtlResourceImVertexSystem(strName)
    m_nSystemType = RESOURCE_SYSTEMTYPE_TRACE
    m_nMaxFrameCount = 0
    m_fLifeTime = 1.0

def __del__(self):
    Destroy()

def Destroy(self) -> None:
    CNtlResourceImVertexSystem.Destroy()

def Load(self, pFile) -> "RwBool":
    CNtlResourceImVertexSystem.Load(pFile)

    return True
