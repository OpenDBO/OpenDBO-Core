# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupSystem.cpp` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlStorageGroupSystem import *  # noqa: F403 (it is fine)

from NtlStorageMTContainer import *  # noqa: F403 (it is fine)
from NtlStorageBinarySerializer import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self):
    SetStorageGroupType( eNTL_STORAGE_GROUP_SYSTEM )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "bool":
    pGraphicUnit = NTL_NEW CNtlStorageUnit()
    if not pGraphicUnit.Create( eNTL_STORAGE_GRAPHIC ):
        pGraphicUnit.Destroy()
        NTL_DELETE( pGraphicUnit )
    m_mapStorageUnit.insert( std.make_pair( eNTL_STORAGE_GRAPHIC, pGraphicUnit ) )

    pSoundUnit = NTL_NEW CNtlStorageUnit()
    if not pSoundUnit.Create( eNTL_STORAGE_SOUND ):
        pSoundUnit.Destroy()
        NTL_DELETE( pSoundUnit )
    m_mapStorageUnit.insert( std.make_pair( eNTL_STORAGE_SOUND, pSoundUnit ) )

    pEtcUnit = NTL_NEW CNtlStorageUnit()
    if not pEtcUnit.Create(eNTL_STORAGE_SYSTEM_ETC):
        pEtcUnit.Destroy()
        NTL_DELETE(pEtcUnit)
    m_mapStorageUnit.insert(std.make_pair(eNTL_STORAGE_SYSTEM_ETC, pEtcUnit))

    return True
