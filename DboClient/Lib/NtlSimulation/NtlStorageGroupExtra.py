# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupExtra.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupExtra.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlStorageGroupExtra import *  # noqa: F403 (it is fine)

from NtlStorageMTContainer import *  # noqa: F403 (it is fine)
from NtlStorageBinarySerializer import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self):
    SetStorageGroupType(eNTL_STORAGE_GROUP_EXTRA)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "bool":
    pDropFilter = NTL_NEW CNtlStorageUnit()
    if not pDropFilter.Create(eNTL_STORAGE_EXTRAFILTER):
        pDropFilter.Destroy()

        NTL_DELETE(pDropFilter)

        return False
    m_mapStorageUnit.insert(std.make_pair(eNTL_STORAGE_EXTRAFILTER, pDropFilter))

    return True
