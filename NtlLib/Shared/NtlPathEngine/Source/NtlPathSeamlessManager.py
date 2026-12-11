# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathSeamlessManager.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathSeamlessManager.cpp` (653 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlPathSeamlessManager import *  # noqa: F403 (it is fine)

# Define
from NtlPathEngineDef import *  # noqa: F403 (it is fine)

# PathEngine
from NtlPathEngine import *  # noqa: F403 (it is fine)

# Log
from NtlPathEngineLog import *  # noqa: F403 (it is fine)

# MeshFederation
from NtlMeshFederation import *  # noqa: F403 (it is fine)
from NtlMeshFederationContainer import *  # noqa: F403 (it is fine)

# Helper
from NtlPathEngineHelper import *  # noqa: F403 (it is fine)

# Test
from PerformanceChecker import *  # noqa: F403 (it is fine)

# STL
import fstream  # surely this is on PyPI
import sstream  # surely this is on PyPI



#////////////////////////////////////////////////////////////////////////
# CNtlPathSeamlessManager class
#////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_nCurrentWorldIndex = NTLPE_INVALID_WORLDINDEX
    m_nSeamlessRange = NTLPE_DEFAULT_SEAMLESSRANGE
    m_bIsStart = False
    m_nCurrentPositionX = 0
    m_nCurrentPositionY = 0

def __del__(self):
    Destroy()

def Create(self) -> "bool":
    if not CNtlPathSeamlessLoadingManager.GetInstance().Create():

        return False

    return True

def Update(self, fElapsed) -> None:
    CNtlPathSeamlessLoadingManager.GetInstance().Update( fElapsed )

    # 로딩이 완료된 메시가 있다.
    pMesh = CNtlPathSeamlessLoadingManager.GetInstance().GetLoadedMesh()
    if pMesh:
        # 현재 같은 타일이 로드되어 있다면 삭제하고 리턴한다.
        if IsLoadedMesh( pMesh ):
            del pMesh
            pMesh = None

            return

        # 현재 World Index와 다른 곳의 타일이라면 삭제
        if m_nCurrentWorldIndex != pMesh.GetWorldIndex():
            del pMesh
            pMesh = None

            return

        # 현재 Seamless Range에서 벗어나 있다면 삭제하고 리턴한다.
        if IsSeamlessRangeOver( pMesh ):
            del pMesh
            pMesh = None

            return

        m_listMesh.push_back( pMesh )

    # Test
    fTimer = 0.0
    fTimer += fElapsed

    # 1초에 한번씩 정보 출력
    if fTimer > 5.0:
        fTimer = 0.0

        CNtlPathEngineLog.GetInstance().Log( "Current loaded mesh : %d", m_listMesh.size() )

        # CNtlPathSeamlessLoadingManager::GetInstance()->
        # printf_s( "[TICK] Current loaded mesh : %d\tTotal Memory allocated : %u byte\n", m_listMesh.size(), GetNtlPathEngine()->GetPathEngine()->totalMemoryAllocated() );

def Destroy(self) -> None:
    ClearSeamlessMesh()
    ClearMeshFederationContainer()

    CNtlPathSeamlessLoadingManager.GetInstance().Destroy()

def ClearMeshFederationContainer(self) -> None:
    # Federation list를 지워준다.
    for each( std.pair < int, CNtlMeshFederationContainer* > pair in m_mapWorldPath )
        if pair.second:
            del pair.second
            pair.second = None

    m_mapWorldPath.clear()

def ClearSeamlessMesh(self) -> None:
    for each( CNtlSeamlessMesh* mesh in m_listMesh )
        if mesh:
            del mesh
            mesh = None

    m_listMesh.clear()

def AddAgentSize(self, nAgnetSize) -> None:
    # 검사해보고 없으면 넣는다.
    for each( int nOldSize in m_vecAgentSize )
        if nOldSize == nAgnetSize:
            return

    m_vecAgentSize.push_back( nAgnetSize )


def Start(self, nWorldIndex) -> None:
    if m_bIsStart == False:
        m_bIsStart = True

    ChangeWorld( nWorldIndex )

def Stop(self) -> None:
    if m_bIsStart == True:
        m_bIsStart = False

def ChangeWorld(self, nWorldIndex) -> None:
    if not m_bIsStart:
        m_bIsStart = True

    # 로드 되지 않았던 WorldIndex라면 MeshFederation header를 읽어들여온다.
    if not IsLoadedWorld( nWorldIndex ):
        LoadWorldMeshFederation( nWorldIndex )

    # 현재 있던 World와 Change되는 World 의 Index가 다르다면
    if m_nCurrentWorldIndex != nWorldIndex:
        m_nCurrentWorldIndex = nWorldIndex
        ClearSeamlessMesh()


def IsLoadedWorld(self, nWorldIndex) -> "bool":
    it = m_mapWorldPath.find( nWorldIndex )
    if it == m_mapWorldPath.end():
        return False

    return True

def GetLoadedWorldSize(self) -> "int":
    return m_mapWorldPath.size()

def IsLoadedMesh(self, pMesh) -> "bool":
    for each( CNtlMesh* mesh in m_listMesh )
        if mesh:
            if mesh.GetWorldIndex() == pMesh.GetWorldIndex() and mesh.GetFieldIndex() == pMesh.GetFieldIndex() and mesh.GetTileIndex() == pMesh.GetTileIndex():
                return True

    return False

def IsLoadedMesh(self, nWorldIndex, nFieldIndex, nTileIndex) -> "bool":
    for each( CNtlMesh* mesh in m_listMesh )
        if mesh:
            if nWorldIndex == mesh.GetWorldIndex() and nFieldIndex == mesh.GetFieldIndex() and nTileIndex == mesh.GetTileIndex():
                return True

    return False

def IsSeamlessRangeOver(self, pMesh) -> "bool":
    seamRange: "cHorizontalRange" = None
    seamRange.maxX = m_nCurrentPositionX + m_nSeamlessRange
    seamRange.maxY = m_nCurrentPositionY + m_nSeamlessRange
    seamRange.minX = m_nCurrentPositionX - m_nSeamlessRange
    seamRange.minY = m_nCurrentPositionY - m_nSeamlessRange

    # 레인지가 겹치는지 안 겹치는지 확인한다.
    return not NTLPE_RangesOverlap( pMesh.GetRangeAtWorld(), seamRange )

def UpdatePosition(self, nPositionX, nPositionY, nPositionZ=0*/) -> "bool":
    # SeamlessManager가 구동되고 있지 않거나 World가 INVALID 를 가르키고 있다면 Update를 하지 못한다.
    if not m_bIsStart:
        return False

    if NTLPE_INVALID_WORLDINDEX == m_nCurrentWorldIndex:
        return False

    # UpdatePosition
    m_nCurrentPositionX = nPositionX
    m_nCurrentPositionY = nPositionY
    m_nCurrentPositionZ = nPositionZ

    # Overlapped되는 MeshFederation Header들을 World내에서 읽어온다.
    list < CNtlMeshFederation* > listOverlapped

    # Agent의 Seamless 영역을 설정하고 각 Tile들과 겹치는 지 확인한다.
    cHorizontalRange agentRange, tileRange, tileLocalRange
    agentRange.maxX = nPositionX + m_nSeamlessRange
    agentRange.maxY = nPositionY + m_nSeamlessRange
    agentRange.minX = nPositionX - m_nSeamlessRange
    agentRange.minY = nPositionY - m_nSeamlessRange

    FindOverlappedMeshFederationByRange( agentRange, listOverlapped )

    nTotalCount = 0
    nLoadCount = 0
    nOverlapCount = 0

    nAllCount = 0
    nOneCount = 0

    for each( CNtlMeshFederation* mf in listOverlapped )
        nAllCount += mf.GetTileCount()

    listSeam: "listdef_NtlSeamlessMesh" = None
    # 겹치는 타일의 리스트를 작성한다.
    for each( CNtlMeshFederation* mf in listOverlapped )
        for i in range(0, mf.GetTileCount()):
            # 타일의 영역을 갖고 온다.
            mf.getRepresentedRegion_World( i, tileRange )
            mf.getRepresentedRegion_Local( i, tileLocalRange )

            nCenterAtWorldX: "long" = None
            nCenterAtWorldY: "long" = None
            mf.getTileCenter( i, nCenterAtWorldX, nCenterAtWorldY )

            # 타일의 영역이 겹치는지 확인한다.
            if NTLPE_RangesOverlap( agentRange, tileRange ):
                nOverlapCount += 1

                # 이미 존재 한다면 리스트에 담지 않고 넘어간다.
                if IsLoadedMesh( m_nCurrentWorldIndex, mf.GetFieldIndex(), i ):
                    continue

                # 리스트에 담는다.
                pMesh = CreateSeamlessMesh( m_nCurrentWorldIndex, mf.GetFieldIndex(), i, tileRange, tileLocalRange ,nCenterAtWorldX, nCenterAtWorldY)

                for each( int nAgentSize in m_vecAgentSize )
                    pMesh.AddAgent( nAgentSize )

                pMesh.SetLoadRange( NTLPE_RangesLengthTo( agentRange, tileRange ))

                listSeam.push_back( pMesh )

    # 주어진 비교 함수로 알맞게 정렬한다.
    listSeam.sort(CNtlPathSeamlessManager.SortSeamlessMeshCompare)

    # 실제로 로딩 Queue에 담아준다.
    for each( CNtlSeamlessMesh* pMesh in listSeam )
    CNtlPathSeamlessLoadingManager.GetInstance().LoadReservation( pMesh )

    # 현재 로드되어 있는 Mesh중에서 거리가 벗어난 것들 삭제
    it = m_listMesh.begin()
    while it != m_listMesh.end():
        pMesh = (*it)

        if not pMesh.IsRangeOverlapped( agentRange ):
            del pMesh
            pMesh = None

            it = m_listMesh.erase( it )
        else:
            it += 1

    # 로딩 예약 되어 있는 것들 중에서 거리가 벗어난 것들 삭제
    CNtlPathSeamlessLoadingManager.GetInstance().RemoveReservationByRangeOver( agentRange )

    return True


def FindShortestPath(self, nAgentSize, nSrcPositionX, nSrcPositionY, nSrcPositionZ, nDestPositionX, nDestPositionY, nDestPositionZ, listPath) -> "iPath":
    # 현재 로딩 된 Tile 중에 src 와 dest를 다 포함하고 있는 Tile을 찾아낸다.
    # Src X 와 Dest X 로 Min Max X 를 가리고
    rangeTarget: "cHorizontalRange" = None

    if nSrcPositionX < nDestPositionX:
        rangeTarget.maxX = nDestPositionX
        rangeTarget.minX = nSrcPositionX
    else:
        rangeTarget.maxX = nSrcPositionX
        rangeTarget.minX = nDestPositionX

    if nSrcPositionY < nDestPositionY:
        rangeTarget.maxY = nDestPositionY
        rangeTarget.minY = nSrcPositionY
    else:
        rangeTarget.maxY = nSrcPositionY
        rangeTarget.minY = nDestPositionY

    for each( CNtlSeamlessMesh* pMesh in m_listMesh )
        if not pMesh.IsLoad():
            continue

        # 만약 Source와 Dest가 포함된 영역을 다 포함하고 있는 타일이 있다면
        if NTLPE_RangesInclusion( pMesh.GetRangeAtWorld(), rangeTarget ):
            # Source 의 포지션을 구한다. Tile을 각각 Local좌표를 가지고 있으므로 Local 좌표로 전환해준다.
            nSrcPositionX = nSrcPositionX - pMesh.GetTileCenterAtWorldX()
            nSrcPositionY = nSrcPositionY - pMesh.GetTileCenterAtWorldY()
            # 높이값은 전환하지 않는다.


            point = [nSrcPositionX,nSrcPositionY,nSrcPositionZ]
            cSourcePos = pMesh.GetMesh().positionNear3DPoint(point, NTLPE_DEFAULT_HORIZ_RANGE, NTLPE_DEFAULT_VERT_RANGE)
            if cSourcePos.cell==-1:
                CNtlPathEngineLog.GetInstance().handle( "NonFatal", "Incorrect position from positionFor3DPoint().", 0)
                return None

            # Dest의 포지션 ( 로컬로 변환 )
            nDestPositionX = nDestPositionX - pMesh.GetTileCenterAtWorldX()
            nDestPositionY = nDestPositionY - pMesh.GetTileCenterAtWorldY()

            destPoint = [nDestPositionX, nDestPositionY, nDestPositionZ ]
            cTargetPos = pMesh.GetMesh().positionNear3DPoint( destPoint, NTLPE_DEFAULT_HORIZ_RANGE, NTLPE_DEFAULT_VERT_RANGE)
            if cTargetPos.cell==-1:
                CNtlPathEngineLog.GetInstance().handle( "NonFatal", "Incorrect position from positionFor3DPoint().", 0)
                return None

            pPath = pMesh.FindShortestPath( nAgentSize, cSourcePos, cTargetPos )

            if pPath:
                while True:  # was: for(unsigned int i =0; i < pPath->size(); ++i)  TODO(snake): figure out what this loop does
                    pos = pPath.position( i )

                    # World로 변환
                    pos.x += pMesh.GetTileCenterAtWorldX()
                    pos.y += pMesh.GetTileCenterAtWorldY()

                    listPath.push_back( pos )

            return pPath

    return None

def LoadSeamlessMesh(self, nWorldIndex, nFieldIndex, nTileIndex, rangeAtWorld, rangeAtLocal, nCenterAtWorldX, nCenterAtWorldY) -> "CNtlSeamlessMesh":
    acTileName = [None] * NTLPE_MAX_FILENAME_LENGTH+1  # was char[NTLPE_MAX_FILENAME_LENGTH+1]
    sprintf_s( acTileName, NTLPE_MAX_FILENAME_LENGTH+1, "%d/%d_f%d", nWorldIndex, nFieldIndex, nTileIndex )

    # (WorldIndex)/(FieldIdx)_f(TileIndex).mf
    filename: "std.ostringstream" = None
    filename << acTileName
    filename << NTLPE_DATA_EXTENSION

    buffer: "char" = None
    size: "long" = None

    # Load Tile
    buffer = NTLPE_LoadBinary_AllocatedBuffer( filename.str().c_str(), size )
    if not buffer:
        return None

    mesh = GetNtlPathEngine().GetPathEngine().loadMeshFromBuffer( NTLPE_DATA_FORMAT, buffer, size, 0 )
    NTLPE_FreeBuffer( buffer )

    # Load Preprocess Infos
    for each ( int nAgentSize in m_vecAgentSize )
        # Load collision preprocess data
        # (WorldIndex)/(FieldIdx)_f(TileIndex)_(agentSize).cf
        cfname: "std.ostringstream" = None
        cfname << acTileName
        cfname << "_" << nAgentSize
        cfname << NTLPE_DATA_EXTENSION_PRE_COLLISION

        cfBuffer: "char" = None
        cfSize: "long" = None
        cfBuffer = NTLPE_LoadBinary_AllocatedBuffer( cfname.str().c_str(), cfSize )

        if not cfBuffer:
            CNtlPathEngineLog.GetInstance().Log( "failed to load collision preprocess infomantion by %s", cfname.str().c_str() )
            continue
        NTLPE_FreeBuffer( cfBuffer )

        # Load pathfind preprocess data
        # (WorldIndex)/(FieldIdx)_f(TileIndex)_(agentSize).pf
        pfname: "std.ostringstream" = None
        pfname << acTileName
        pfname << "_" << nAgentSize
        pfname << NTLPE_DATA_EXTENSION_PRE_PATHFIND

        pfBuffer: "char" = None
        pfSize: "long" = None
        pfBuffer = NTLPE_LoadBinary_AllocatedBuffer( pfname.str().c_str(), pfSize )

        if not pfBuffer:
            CNtlPathEngineLog.GetInstance().Log( "failed to load pathfind preprocess infomantion by %s", pfname.str().c_str() )
            continue
        NTLPE_FreeBuffer( pfBuffer )

    # Create collision context
    pCollisionContext = mesh.newContext()

    pMesh = CNtlSeamlessMesh( nWorldIndex, nFieldIndex, nTileIndex, rangeAtWorld, rangeAtLocal, nCenterAtWorldX, nCenterAtWorldY, mesh, pCollisionContext )

    return pMesh

def CreateSeamlessMesh(self, nWorldIndex, nFieldIndex, nTileIndex, rangeAtWorld, rangeAtLocal, nCenterAtWorldX, nCenterAtWorldY) -> "CNtlSeamlessMesh":
    pMesh = CNtlSeamlessMesh( nWorldIndex, nFieldIndex, nTileIndex, rangeAtWorld, rangeAtLocal, nCenterAtWorldX, nCenterAtWorldY)

    return pMesh

def CreateMeshFederationContainer(self, nWorldIndex) -> "CNtlMeshFederationContainer":
    it = m_mapWorldPath.find( nWorldIndex )
    if it == m_mapWorldPath.end():
        # 없으면 생성 추가 하고 리턴
        federation = CNtlMeshFederationContainer(nWorldIndex)
        m_mapWorldPath.insert( std.make_pair( nWorldIndex, federation ) )

        return federation
    else:
        # 있다면 그냥 리턴
        federation = (*it).second

        return federation

def LoadWorldMeshFederation(self, nWorldIndex) -> "bool":
    # nWorldIndex 이름을 가진 폴더에서 worldinfo.txt를 읽어온다.
    filename: "std.ostringstream" = None

    # (WorldIndex)/worldinfo.txt
    acFolder = [None] * NTLPE_MAX_FILENAME_LENGTH+1  # was char[NTLPE_MAX_FILENAME_LENGTH+1]
    _itoa_s( nWorldIndex, acFolder, NTLPE_MAX_FILENAME_LENGTH+1, 10 )
    filename << acFolder
    filename << "/"
    filename << NTLPE_FILE_WORLDINFO
    filename << NTLPE_DATA_EXTENSION_SCRIPT

    worldinfoScript: "CNtlSimpleDOM" = None
        std.ifstream is( filename.str().c_str() )
        if not is.good():
            # Error
            CNtlPathEngineLog.GetInstance().Log("Could not open worldinfo script. %s", filename.str().c_str() )
            return False

        CNtlSimpleDOM.LoadWhiteSpaceDelimited( is, worldinfoScript )

    # Scirpt 에 담긴 필드 정보들을 읽어온다.
    if not LoadWorldMeshFederationByInfoScript( nWorldIndex, worldinfoScript ):
        return False

    return True

def LoadWorldMeshFederationByInfoScript(self, nWorldIndex, worldinfoScript) -> "bool":
    # worldinfoScript._name 정보를 활용해서 Version Check 나 Format 체크 등을 한다.

    # 스크립트가 성공했고 사이즈가 존재한다면 Federation Container를 생성하고
    # 스크립트에 알맞은 Field data들을 로드한다.
    federation = CreateMeshFederationContainer( nWorldIndex )

    for i in range(0, worldinfoScript._children.size()):
        instanceDOM = worldinfoScript._children[i]
        if instanceDOM._name == "field":
            strFieldIndex = instanceDOM.getAttribute("index")
            federation.AddFederation( strFieldIndex.c_str() )

    return True

def FindOverlappedMeshFederation(self, nPositionX, nPositionY, nPositionZ, listOverlapped) -> None:
    if NTLPE_INVALID_WORLDINDEX == m_nCurrentWorldIndex:
        return

    it = m_mapWorldPath.find( m_nCurrentWorldIndex )
    if it == m_mapWorldPath.end():
        CNtlPathEngineLog.GetInstance().Log( "Failed to query find overlapped mesh federationheader [WORLD %d]", m_nCurrentWorldIndex )
        return

    faderationContainer = (*it).second
    faderationContainer.FindOverlappedMeshFederation( nPositionX, nPositionY, listOverlapped )

def FindOverlappedMeshFederationByRange(self, range, listOverlapped) -> None:
    if NTLPE_INVALID_WORLDINDEX == m_nCurrentWorldIndex:
        return

    it = m_mapWorldPath.find( m_nCurrentWorldIndex )
    if it == m_mapWorldPath.end():
        CNtlPathEngineLog.GetInstance().Log( "Failed to query find overlapped mesh federationheader [WORLD %d]", m_nCurrentWorldIndex )
        return

    faderationContainer = (*it).second
    faderationContainer.FindOverlappedMeshFederationByRange( range, listOverlapped )


def GetAgentList(self, listAgent) -> None:
    listAgent = m_vecAgentSize

def SortSeamlessMeshCompare(self, pLeft, pRight) -> "bool":
    return pLeft.GetLoadRange() < pRight.GetLoadRange()
