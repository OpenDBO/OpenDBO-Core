# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederationContainer.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederationContainer.cpp` (178 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlMeshFederationContainer import *  # noqa: F403 (it is fine)

# Standard
import stdlib  # surely this is on PyPI
import sstream  # surely this is on PyPI

# NtlPathEngine
from NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlPathEngineLog import *  # noqa: F403 (it is fine)

# Federation
from NtlMeshFederation import *  # noqa: F403 (it is fine)
from NtlMeshFederationBuilder import *  # noqa: F403 (it is fine)

# Func
from NtlPathEngineHelper import *  # noqa: F403 (it is fine)

def __init__(self, nIdx):
    super().__init__()  # was a C++ initializer list: m_nWorldIdx(nIdx)

def __del__(self):
    Destroy()

def Destroy(self) -> None:
    for each( std.pair< str, CNtlMeshFederation* > pair in m_mapFederation )
        if pair.second:
            del pair.second
            pair.second = None

    m_mapFederation.clear()

def GetWorldIndex(self) -> "int":
    return m_nWorldIdx

def AddFederation(self, nFieldIdx) -> None:
    acFieldIdx = [None] * NTLPE_MAX_FILENAME_LENGTH+1  # was char[NTLPE_MAX_FILENAME_LENGTH+1]
    _itoa_s( nFieldIdx, acFieldIdx, NTLPE_MAX_FILENAME_LENGTH+1, 10 )

    it = m_mapFederation.find( acFieldIdx )
    if it == m_mapFederation.end():
        federation = CNtlMeshFederation()

        acWorldIndex = [None] * NTLPE_MAX_FILENAME_LENGTH+1  # was char[NTLPE_MAX_FILENAME_LENGTH+1]
        _itoa_s( m_nWorldIdx, acWorldIndex, NTLPE_MAX_FILENAME_LENGTH+1, 10 )

        filename: "std.ostringstream" = None
        filename << acWorldIndex
        filename << "/"
        filename << acFieldIdx
        filename << NTLPE_FEDERATION_APPEND_HEADER
        filename << NTLPE_DATA_EXTENSION

        federation.SetFieldIndex( nFieldIdx )

        buffer: "char" = None
        size: "long" = None
        buffer = NTLPE_LoadBinary_AllocatedBuffer( filename.str().c_str(), size )
        mf = GetNtlPathEngine().GetPathEngine().loadFederation( NTLPE_DATA_FORMAT, buffer, size )
        federation.SetMeshFederation( mf )
        NTLPE_FreeBuffer(buffer)

        # Insert
        m_mapFederation.insert( std.make_pair( filename.str(), federation ) )

def AddFederation(self, fname) -> None:
    # 중복된 Federation Header 정보가 아닌지 확인한다.
    it = m_mapFederation.find( fname )
    if it == m_mapFederation.end():
        ntlFederation: "CNtlMeshFederationBuilder" = None
        federation = CNtlMeshFederation()

        # World Index로 Path를 지정해준다.
        acWorldIndex = [None] * NTLPE_MAX_FILENAME_LENGTH+1  # was char[NTLPE_MAX_FILENAME_LENGTH+1]
        _itoa_s( m_nWorldIdx, acWorldIndex, NTLPE_MAX_FILENAME_LENGTH+1, 10 )

        filename: "std.ostringstream" = None
        filename << acWorldIndex
        filename << "/"
        filename << fname
        filename << NTLPE_FEDERATION_APPEND_HEADER
        filename << NTLPE_DATA_EXTENSION

        federation.SetFieldIndex( atoi( fname ) )

        buffer: "char" = None
        size: "long" = None
        buffer = NTLPE_LoadBinary_AllocatedBuffer( filename.str().c_str(), size )
        mf = GetNtlPathEngine().GetPathEngine().loadFederation( NTLPE_DATA_FORMAT, buffer, size )
        federation.SetMeshFederation( mf )
        NTLPE_FreeBuffer(buffer)

        # Insert
        m_mapFederation.insert( std.make_pair( filename.str(), federation ) )

def GetFederation(self, nFieldIdx) -> "CNtlMeshFederation":
    acFieldIdx = [None] * NTLPE_MAX_FILENAME_LENGTH+1  # was char[NTLPE_MAX_FILENAME_LENGTH+1]
    _itoa_s( nFieldIdx, acFieldIdx, NTLPE_MAX_FILENAME_LENGTH+1, 10 )

    return GetFederation( acFieldIdx )

def GetFederation(self, fname) -> "CNtlMeshFederation":
    it = m_mapFederation.find( fname )
    if it == m_mapFederation.end():
        return None

    return (*it).second

# 포함되는 영역의 리스트를 포함해서 리턴한다.
def GetOverlappedFederation(self, nPositionX, nPositionY, outList) -> None:
    for each( std.pair< str, CNtlMeshFederation* > pair in m_mapFederation )
        federation = pair.second
        if federation.IsInRangeAtPosition( nPositionX, nPositionY ):
            outList.push_back( federation )
            continue

def FindOverlappedMeshFederation(self, nPositionX, nPositionY, listOverlapped) -> None:
    for each( std.pair< str, CNtlMeshFederation* > pair in m_mapFederation )
        federation = pair.second
        if federation.IsInRangeAtPosition( nPositionX, nPositionY ):
            listOverlapped.push_back( federation )
            continue

def FindOverlappedMeshFederationByRange(self, range, listOverlapped) -> None:
    for each( std.pair < str, CNtlMeshFederation* > pair in m_mapFederation )
        federation = pair.second

        for i in range(0, federation.GetTileCount()):
            tileRange: "cHorizontalRange" = None
            federation.getRepresentedRegion_World( i, tileRange )

            if NTLPE_RangesOverlap( range, tileRange ):
                listOverlapped.push_back( federation )
                break
