# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroupCharacter.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroupCharacter.cpp` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlStorageGroupCharacter import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)


def __init__(self):
    SetStorageGroupType( eNTL_STORAGE_GROUP_CHARACTER )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "bool":
    pCharacterUnit = NTL_NEW CNtlStorageUnit()
    if not pCharacterUnit.Create( eNTL_STORAGE_CHARACTER ):
        pCharacterUnit.Destroy()
        NTL_DELETE( pCharacterUnit )
        return False
    m_mapStorageUnit.insert( std.make_pair( eNTL_STORAGE_CHARACTER, pCharacterUnit ) )

    pEtcUnit = NTL_NEW CNtlStorageUnit()
    if not pEtcUnit.Create(eNTL_STORAGE_ETC):
        pEtcUnit.Destroy()
        NTL_DELETE(pEtcUnit)
        return False
    m_mapStorageUnit.insert(std.make_pair(eNTL_STORAGE_ETC, pEtcUnit))

    pCharEtcUnit = NTL_NEW CNtlStorageUnit()
    if not pCharEtcUnit.Create(eNTL_STORAGE_CHARACTER_ETC):
        pCharEtcUnit.Destroy()
        NTL_DELETE(pCharEtcUnit)
    m_mapStorageUnit.insert(std.make_pair(eNTL_STORAGE_CHARACTER_ETC, pCharEtcUnit))

    pCharScouterUnit = NTL_NEW CNtlStorageUnit()
    if not pCharScouterUnit.Create(eNTL_STORAGE_CHARACTER_SCOUTER):
        pCharScouterUnit.Destroy()
        NTL_DELETE(pCharScouterUnit)
    m_mapStorageUnit.insert(std.make_pair(eNTL_STORAGE_CHARACTER_SCOUTER, pCharScouterUnit))



    return True
