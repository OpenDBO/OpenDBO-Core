# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupAccount.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupAccount.cpp` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlStorageGroupAccount import *  # noqa: F403 (it is fine)

from NtlStorageMTContainer import *  # noqa: F403 (it is fine)
from NtlStorageBinarySerializer import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self):
    SetStorageGroupType( eNTL_STORAGE_GROUP_ACCOUNT )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "bool":
    pGraphicUnit = NTL_NEW CNtlStorageUnit()
    if not pGraphicUnit.Create( eNTL_STORAGE_ACCOUNT ):
        pGraphicUnit.Destroy()

        NTL_DELETE( pGraphicUnit )
    m_mapStorageUnit.insert( std.make_pair( eNTL_STORAGE_ACCOUNT, pGraphicUnit ) )

    return True
