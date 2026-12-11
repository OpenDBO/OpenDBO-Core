# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviFieldGroup_WE.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviFieldGroup_WE.cpp` (625 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviWorld_WE import *  # noqa: F403 (it is fine)
from ...NtlNaviDefine import *  # noqa: F403 (it is fine)
from NtlNaviUtility import *  # noqa: F403 (it is fine)
from NtlNaviFieldGroup_WE import *  # noqa: F403 (it is fine)
from NtlNaviFieldHeight_WE import *  # noqa: F403 (it is fine)
from NtlNaviEntityFactory import *  # noqa: F403 (it is fine)
from NtlNaviPathEngine import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_ppNaviFieldHeightList( NULL )

def __del__(self):
    Delete()

def Create(self, clWorldRgn, fWorldTileSize) -> "bool":
    m_clWorldRgn = clWorldRgn

    m_fWorldTileSize = fWorldTileSize

    m_nFieldCrossCnt = ((m_clWorldRgn.maxPos.x - m_clWorldRgn.minPos.x) / FIELD_SIZE)

    m_nFieldCnt = ((clWorldRgn.maxPos.x - clWorldRgn.minPos.x) / FIELD_SIZE * (clWorldRgn.maxPos.z - clWorldRgn.minPos.z) / FIELD_SIZE)

    m_ppNaviFieldHeightList = CNtlNaviFieldHeight_WE* [m_nFieldCnt]

    if None == m_ppNaviFieldHeightList:
        return False

    memset( m_ppNaviFieldHeightList, 0, len(CNtlNaviFieldHeight_WE*) * m_nFieldCnt )

    return True

def Delete(self) -> None:
    if m_ppNaviFieldHeightList:
        del m_ppNaviFieldHeightList
        m_ppNaviFieldHeightList = None

    it = m_defFieldHeightList.begin()
    while True:  # was: for(; it != m_defFieldHeightList.end(); ++it)  TODO(snake): figure out what this loop does
        (*it).Unload()
    m_defFieldHeightList.clear()

def IsValid(self, fX, fZ) -> "bool":
    nFieldIdx = ((fX - m_clWorldRgn.minPos.x) / FIELD_SIZE) + ((fZ - m_clWorldRgn.minPos.z) / FIELD_SIZE) * m_nFieldCrossCnt

    if nFieldIdx < 0 or nFieldIdx >= m_nFieldCnt:
        return False

    if None == m_ppNaviFieldHeightList[nFieldIdx]:
        return False

    return m_ppNaviFieldHeightList[nFieldIdx].IsValid( fX, fZ )

def GetHeight(self, fX, fZ) -> "float":
    fX -= m_fWorldTileSize
    fZ -= m_fWorldTileSize

    nHeightSumCnt = 0
    fHeightSum = 0.

    for z in range(0, 2):
        for x in range(0, 2):
            fVertXPos = fX + m_fWorldTileSize * x
            fVertZPos = fZ + m_fWorldTileSize * z

            nFieldIdx = ((fVertXPos - m_clWorldRgn.minPos.x) / FIELD_SIZE) +
            ((fVertZPos - m_clWorldRgn.minPos.z) / FIELD_SIZE) * m_nFieldCrossCnt

            if nFieldIdx < 0 or nFieldIdx >= m_nFieldCnt:
                continue

            if None == m_ppNaviFieldHeightList[nFieldIdx]:
                continue

            fHeight = m_ppNaviFieldHeightList[nFieldIdx].GetHeight( fVertXPos, fVertZPos )

            if NAVI_FLT_MAX != fHeight:
                nHeightSumCnt += 1
                fHeightSum += fHeight

    if 0 == nHeightSumCnt:
        return NAVI_FLT_MAX

    return fHeightSum / nHeightSumCnt

def AttachField(self, pNaviFieldHeight) -> "bool":
    if not pNaviFieldHeight.Load():
        return False

    m_ppNaviFieldHeightList[pNaviFieldHeight.GetFieldID()] = pNaviFieldHeight

    m_defFieldHeightList.push_back( pNaviFieldHeight )

    return True

def ClearField(self) -> None:
    memset( m_ppNaviFieldHeightList, 0, len(CNtlNaviFieldHeight_WE*) * m_nFieldCnt )

    it = m_defFieldHeightList.begin()
    while True:  # was: for(; it != m_defFieldHeightList.end(); ++it)  TODO(snake): figure out what this loop does
        (*it).Unload()
    m_defFieldHeightList.clear()


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_fWorldTileSize( 4.f )
    def m_pFieldGroup(arg0) -> ",":
        def m_nVertCrossCnt() -> ",":
            def m_nVertVerticalCnt() -> ",":
                def m_nVertCnt() -> ",":
                    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Build(self) -> None:
    m_defFaceList.clear()

    m_nVertCrossCnt = ((m_clGroupRgn.maxPos.x - m_clGroupRgn.minPos.x) / m_fWorldTileSize + 1.)

    m_nVertVerticalCnt = ((m_clGroupRgn.maxPos.z - m_clGroupRgn.minPos.z) / m_fWorldTileSize + 1.)

    m_nVertCnt = (((m_clGroupRgn.maxPos.x - m_clGroupRgn.minPos.x) / m_fWorldTileSize + 1.) * ((m_clGroupRgn.maxPos.z - m_clGroupRgn.minPos.z) / m_fWorldTileSize + 1.))

    face: "sFace" = None

    for z in range(0, m_nVertVerticalCnt - 1):
        for x in range(0, m_nVertCrossCnt - 1):
            if IsValid( (x) + (z) * m_nVertCrossCnt ):
                m_defFaceList.push_back( sFace( (x) + (z) * m_nVertCrossCnt, (x+1) + (z+1) * m_nVertCrossCnt, (x+1) + (z) * m_nVertCrossCnt ) )

                m_defFaceList.push_back( sFace( (x) + (z) * m_nVertCrossCnt, (x) + (z+1) * m_nVertCrossCnt, (x+1) + (z+1) * m_nVertCrossCnt ) )

def IsValid(self, vertex) -> "bool":
    fX = (vertex % m_nVertCrossCnt) * m_fWorldTileSize + m_clGroupRgn.minPos.x
    fZ = (vertex / m_nVertCrossCnt) * m_fWorldTileSize + m_clGroupRgn.minPos.z

    return m_pFieldGroup.IsValid( fX, fZ )


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pParent( NULL )
    def m_nGroupSize() -> ",":
        def m_fGroupOverlap(f) -> ",":
            pass  # TODO(snake): port the rest of this

def __del__(self):
    Destroy()

def GetParent(self) -> "CNtlNaviWorld_WE":
    return m_pParent

def SetParent(self, pParent) -> None:
    m_pParent = pParent

def GetGroupSize(self) -> "int":
    return m_nGroupSize

def SetGroupSize(self, nGroupSize) -> None:
    m_nGroupSize = nGroupSize

def GetGroupOverlap(self) -> "float":
    return m_fGroupOverlap

def SetGroupOverlap(self, fGroupOverlap) -> None:
    m_fGroupOverlap = fGroupOverlap

def AttachAgent(self, lRadius) -> "bool":
    if None == CNtlNaviPathEngine.GetInstance().GetPathEngine():
        return False

    arAgentCoord = [None] * NAVI_AGENT_COORD_COUNT  # was tSigned32[NAVI_AGENT_COORD_COUNT]

    arAgentCoord[0] = WORLD_COORD_TO_PATH_COORD( lRadius )
    arAgentCoord[1] = 0

    arAgentCoord[2] = 0
    arAgentCoord[3] = -WORLD_COORD_TO_PATH_COORD( lRadius )

    arAgentCoord[4] = -WORLD_COORD_TO_PATH_COORD( lRadius )
    arAgentCoord[5] = 0

    arAgentCoord[6] = 0
    arAgentCoord[7] = WORLD_COORD_TO_PATH_COORD( lRadius )

    sAgent: "sAGENT" = None

    sAgent.lRadius = lRadius

    sAgent.pShape = CNtlNaviPathEngine.GetInstance().GetPathEngine().newShape( len( arAgentCoord ) / len( *arAgentCoord ) / 2, arAgentCoord )

    if None == sAgent.pShape:
        return False

    m_defAgentList.push_back( sAgent )

    return True

def ClearAgent(self) -> None:
    it = m_defAgentList.begin()
    while True:  # was: for(; it != m_defAgentList.end(); ++it)  TODO(snake): figure out what this loop does
        pShape = (*it).pShape

        if pShape:
            pShape.destroy()
    m_defAgentList.clear()

def AttachFieldHeight(self, pFieldHeight) -> "bool":
    it = m_defFieldHeightList.find( pFieldHeight.GetFieldID() )
    if it != m_defFieldHeightList.end():
        return False

    m_defFieldHeightList[pFieldHeight.GetFieldID()] = pFieldHeight

    return True

def ClearFieldHeightList(self) -> None:
    it = m_defFieldHeightList.begin()

    while True:  # was: for(; it != m_defFieldHeightList.end(); ++it)  TODO(snake): figure out what this loop does
        CNtlNaviEntityFactory.DeleteEntity_WE( it.second )

    m_defFieldHeightList.clear()

def ImportWorldData(self, pPath) -> "bool":
    hFind: "HANDLE" = None
    FindFileData: "WIN32_FIND_DATA" = None

    strHeightFolder = pPath
    AttachBackSlash( strHeightFolder )

    strHeightFolder += WE_FIELD_HEGIHT_FOLDER
    AttachBackSlash( strHeightFolder )

    hFind = FindFirstFile( (strHeightFolder + "*.*").c_str(), FindFileData )
    if hFind == INVALID_HANDLE_VALUE:
        Destroy()

        return False

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and (FindFileData.cFileName[0] != '.'):
            strHeightFileName = strHeightFolder
            strHeightFileName += FindFileData.cFileName

            pNaviFieldHeight = CNtlNaviEntityFactory.CreateEntity_FieldHeight_WE()

            if None == pNaviFieldHeight:
                FindClose( hFind )

                Destroy()

                return False

            if pNaviFieldHeight.ImportWorldData( strHeightFileName.c_str() ):
                pNaviFieldHeight.SetParent( self )

                if not AttachFieldHeight( pNaviFieldHeight ):
                    CNtlNaviEntityFactory.DeleteEntity_WE( pNaviFieldHeight )

                    FindClose( hFind )

                    Destroy()

                    return False
            else:
                CNtlNaviEntityFactory.DeleteEntity_WE( pNaviFieldHeight )

                FindClose( hFind )

                Destroy()

                return False
    while FindNextFile( hFind, FindFileData ) != 0:

        FindClose( hFind )

    return True

def ExportPathData(self, pPath) -> "bool":
    if None == CNtlNaviPathEngine.GetInstance().GetPathEngine():
        return False

    #////////////////////////////////////////////////////////////////////////
    # Make export directory
    #////////////////////////////////////////////////////////////////////////

    strPathEngineFolder = pPath
    AttachBackSlash( strPathEngineFolder )

    strPathEngineFolder += PE_WORLD_PATHENGINE_FOLDER
    AttachBackSlash( strPathEngineFolder )

    CreateDirectory( strPathEngineFolder.c_str(), None )

    #////////////////////////////////////////////////////////////////////////
    # Export
    #////////////////////////////////////////////////////////////////////////

    szTempBuffer = [None] * 128  # was char[128]

    clWorldRgn = m_pParent.GetWorldRgn()
    fWorldTileSize = m_pParent.GetWorldTileSize()
    nWorldFieldCrossCnt = ((clWorldRgn.maxPos.x - clWorldRgn.minPos.x) / FIELD_SIZE)
    fStepSize = m_nGroupSize * FIELD_SIZE
    uiGroupID = 0

    clFieldGroup: "CFieldGroup" = None
    if not clFieldGroup.Create( clWorldRgn, fWorldTileSize ):
        return False

    clGroupEntity: "CGroupEntity" = None

    while True:  # was: for(float fZ = clWorldRgn.minPos.z; fZ < clWorldRgn.maxPos.z; fZ += fStepSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(float fX = clWorldRgn.minPos.x; fX < clWorldRgn.maxPos.x; fX += fStepSize)  TODO(snake): figure out what this loop does
            CNaviVec3 vMinPos( fX - m_fGroupOverlap, 0., fZ - m_fGroupOverlap )
            vMinPos.x = vMinPos.x < clWorldRgn.minPos.x ? clWorldRgn.minPos.x : vMinPos.x
            vMinPos.z = vMinPos.z < clWorldRgn.minPos.z ? clWorldRgn.minPos.z : vMinPos.z

            CNaviVec3 vMaxPos( fX + fStepSize + m_fGroupOverlap, 0., fZ + fStepSize + m_fGroupOverlap )
            vMaxPos.x = vMaxPos.x > clWorldRgn.maxPos.x ? clWorldRgn.maxPos.x : vMaxPos.x
            vMaxPos.z = vMaxPos.z > clWorldRgn.maxPos.z ? clWorldRgn.maxPos.z : vMaxPos.z

            if vMinPos.x == vMaxPos.x or vMinPos.z == vMaxPos.z:
                continue

            #////////////////////////////////////////////////////////////////////////
            # Build field group
            #////////////////////////////////////////////////////////////////////////

            nXMinFieldID = ((vMinPos.x - clWorldRgn.minPos.x) / FIELD_SIZE)
            nXMaxFieldID = ((vMaxPos.x - 1. - clWorldRgn.minPos.x) / FIELD_SIZE)
            nZMinFieldID = ((vMinPos.z - clWorldRgn.minPos.z) / FIELD_SIZE)
            nZMaxFieldID = ((vMaxPos.z - 1. - clWorldRgn.minPos.z) / FIELD_SIZE)

            for z in range(nZMinFieldID, nZMaxFieldID + 1):
                for x in range(nXMinFieldID, nXMaxFieldID + 1):
                    nFieldID = z * nWorldFieldCrossCnt + x

                    it = m_defFieldHeightList.find( nFieldID )

                    if it != m_defFieldHeightList.end():
                        if not clFieldGroup.AttachField( it.second ):
                            return False

            #////////////////////////////////////////////////////////////////////////
            # Build group entity
            #////////////////////////////////////////////////////////////////////////

            clGroupEntity.m_clGroupRgn.SetData( vMinPos, vMaxPos )
            clGroupEntity.m_fWorldTileSize = fWorldTileSize
            clGroupEntity.m_pFieldGroup = clFieldGroup

            clGroupEntity.Build()

            if clGroupEntity.faces() != 0:
                #////////////////////////////////////////////////////////////////////////
                # Build path engine
                #////////////////////////////////////////////////////////////////////////

                pGroupVertexMesh = &clGroupEntity

                pGroupMesh = CNtlNaviPathEngine.GetInstance().GetPathEngine().buildMeshFromContent( (const iFaceVertexMesh *const *)&pGroupVertexMesh, 1, 0 )

                if None == pGroupMesh:
                    return False

                itAgent = m_defAgentList.begin()
                while True:  # was: for(; itAgent != m_defAgentList.end(); ++itAgent)  TODO(snake): figure out what this loop does
                    sAgent = *itAgent

                    pGroupMesh.generateCollisionPreprocessFor( sAgent.pShape, 0 )
                    pGroupMesh.generatePathfindPreprocessFor( sAgent.pShape, 0 )

                    #////////////////////////////////////////////////////////////////////////
                    # Collision preprocess export
                    #////////////////////////////////////////////////////////////////////////

                    if True:  # scoped block (python does not have those, so here is an if)
                        strColPreFileName = strPathEngineFolder
                        AttachBackSlash( strColPreFileName )

                        sprintf_s( szTempBuffer, 128, "%d_%d.%s", uiGroupID, sAgent.lRadius, PE_FIELD_GROUP_COL_PRE_EXT )
                        strColPreFileName += szTempBuffer

                        CPathDataOutStream clColPreOutStream( strColPreFileName.c_str() )
                        pGroupMesh.saveCollisionPreprocessFor( sAgent.pShape, clColPreOutStream )

                    #////////////////////////////////////////////////////////////////////////
                    # Path find preprocess export
                    #////////////////////////////////////////////////////////////////////////

                    if True:  # scoped block (python does not have those, so here is an if)
                        strPFPreFileName = strPathEngineFolder
                        AttachBackSlash( strPFPreFileName )

                        sprintf_s( szTempBuffer, 128, "%d_%d.%s", uiGroupID, sAgent.lRadius, PE_FIELD_GROUP_PATH_FIND_PRE_EXT )
                        strPFPreFileName += szTempBuffer

                        CPathDataOutStream clPFPreOutStream( strPFPreFileName.c_str() )
                        pGroupMesh.savePathfindPreprocessFor( sAgent.pShape, clPFPreOutStream )

                #////////////////////////////////////////////////////////////////////////
                # IMesh export
                #////////////////////////////////////////////////////////////////////////

                if True:  # scoped block (python does not have those, so here is an if)
                    strMeshFileName = strPathEngineFolder
                    AttachBackSlash( strMeshFileName )

                    sprintf_s( szTempBuffer, 128, "%d.%s", uiGroupID, PE_FIELD_GROUP_MESH_EXT )
                    strMeshFileName += szTempBuffer

                    CPathDataOutStream clMeshStream( strMeshFileName.c_str() )
                    pGroupMesh.saveGround( "tok", True, clMeshStream )


                pGroupMesh.destroy()
            else:
                strMeshFileName = strPathEngineFolder
                AttachBackSlash( strMeshFileName )

                sprintf_s( szTempBuffer, 128, "%d.%s", uiGroupID, PE_FIELD_GROUP_MESH_EXT )
                strMeshFileName += szTempBuffer

                CPathDataOutStream clMeshStream( strMeshFileName.c_str() )

            clFieldGroup.ClearField()

            uiGroupID += 1

    clFieldGroup.Delete()

    #////////////////////////////////////////////////////////////////////////
    # Export world group info
    #////////////////////////////////////////////////////////////////////////

    strWorldGroupInfoFile = strPathEngineFolder
    AttachBackSlash( strWorldGroupInfoFile )

    strWorldGroupInfoFile += PE_WORLD_GROUP_INFO_FILE

    pFile: "FILE" = None
    fopen_s( pFile, strWorldGroupInfoFile.c_str(), "wb" )
    if None == pFile:
        return False

    # Group size
    fwrite( m_nGroupSize, len( m_nGroupSize ), 1, pFile )

    # Group overlap size
    fwrite( m_fGroupOverlap, len( m_fGroupOverlap ), 1, pFile )

    # Agent count
    nAgentCount = m_defAgentList.size()
    fwrite( nAgentCount, len( nAgentCount ), 1, pFile )

    # Agent
    it = m_defAgentList.begin()
    while True:  # was: for(; it != m_defAgentList.end(); ++it)  TODO(snake): figure out what this loop does
        lRadius = (*it).lRadius
        fwrite( lRadius, len( lRadius ), 1, pFile )

    # Group total count
    fwrite( uiGroupID, len( uiGroupID ), 1, pFile )

    fclose( pFile )

    return True

def Destroy(self) -> None:
    ClearAgent()

    ClearFieldHeightList()
