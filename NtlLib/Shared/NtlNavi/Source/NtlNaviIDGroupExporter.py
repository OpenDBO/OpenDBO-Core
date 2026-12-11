# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviIDGroupExporter.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviIDGroupExporter.cpp` (659 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviIDGroupExporter import *  # noqa: F403 (it is fine)
from NtlNaviLog import *  # noqa: F403 (it is fine)
from NtlNaviPathEngine import *  # noqa: F403 (it is fine)
from NtlNaviResMng import *  # noqa: F403 (it is fine)
from NtlNaviDataMng import *  # noqa: F403 (it is fine)
from NtlConvexHull import *  # noqa: F403 (it is fine)
from NtlNaviPENaviFVMesh import *  # noqa: F403 (it is fine)


def __init__(self, pExportPath, pNaviResMng, pNaviDataMng, sInputParam):
    m_eCurState = eEXPORT_STATE_PREPARE

    m_strExportPath = pExportPath
    m_pNaviResMng = pNaviResMng
    m_pNaviDataMng = pNaviDataMng
    m_sInputParam = sInputParam

    m_pMesh = None
    m_pColContext = None

def __del__(self):
    Destroy()

def Update(self) -> "bool":
    SetCurState( eEXPORT_STATE_PREPARE )

    if not ProcessIDInfoData():
        return False

    if not ProcessPrePEData():
        return False

    if not ProcessPEData():
        return False

    if not ProcessPostPEData():
        return False

    SetCurState( eEXPORT_STATE_COMPLTE )

    return True

def GetCurState(self) -> "CNtlNaviIDGroupExporter.eEXPORT_STATE":
    return m_eCurState

def SetCurState(self, eState) -> None:
    m_eCurState = eState

def Destroy(self) -> None:
    ClearPEAgent()
    ClearPEObstacle()
    ClearPEGroundFVMesh()
    ClearAllNaviEntityRes()

    ClearObsMeshInfo()
    ClearNaviMeshInfo()

    if m_pColContext:
        m_pColContext.destroy()
        m_pColContext = None

    if m_pMesh:
        m_pMesh.destroy()
        m_pMesh = None

def AttachNaviMeshInfo(self, pNaviObjInfo) -> None:
    m_defNaviMeshInfoList.push_back( pNaviObjInfo )

def ClearNaviMeshInfo(self) -> None:
    m_defNaviMeshInfoList.clear()

def AttachObsMeshInfo(self, pNaviObjInfo) -> None:
    m_defObsMeshInfoList.push_back( pNaviObjInfo )

def ClearObsMeshInfo(self) -> None:
    m_defObsMeshInfoList.clear()

def LoadNaviEntityRes(self, pFullPath) -> "iContentChunkInstance":
    it = m_defNaviEntityResList.find( pFullPath )

    if it == m_defNaviEntityResList.end():
        sMeshChunk = LoadFileChunk( pFullPath )

        if 0xffffffff == sMeshChunk.lChunkSize or 0 == sMeshChunk.lChunkSize:
            CNtlNaviLog.GetInstance().Log( "[IMPORT] Can not find navigation entity resource. [%s]", pFullPath )

            UnloadFileChunk( sMeshChunk )
            return None

        pContChunk = CNtlNaviPathEngine.GetInstance().GetPathEngine().loadContentChunk( sMeshChunk.pChunk, sMeshChunk.lChunkSize )

        if None == pContChunk:
            CNtlNaviLog.GetInstance().Log( "[IMPORT] Can not load the content chunk. [%s]", pFullPath )

            UnloadFileChunk( sMeshChunk )
            return None

        UnloadFileChunk( sMeshChunk )

        sResEntity: "sNAVI_RES_ENTITY" = None
        sResEntity.pContChunk = pContChunk
        sResEntity.pContChunkInst = pContChunk.instantiate( 0, 1, 0, 0, 0, -1 )

        m_defNaviEntityResList[pFullPath] = sResEntity

        return sResEntity.pContChunkInst
    else:
        sResEntity = it.second

        return sResEntity.pContChunkInst

def ClearAllNaviEntityRes(self) -> None:
    it = m_defNaviEntityResList.begin()
    while True:  # was: for(; it != m_defNaviEntityResList.end(); ++it)  TODO(snake): figure out what this loop does
        sResEntity = it.second
        sResEntity.pContChunkInst.destroy()
        sResEntity.pContChunk.destroy()
    m_defNaviEntityResList.clear()

def GetSizePEGroundFVMesh(self) -> "int":
    return m_defPEGroundFVMeshList.size()

def AttachPEGroundFVMesh(self, pGroundMesh) -> None:
    m_defPEGroundFVMeshList.push_back( pGroundMesh )

def ClearPEGroundFVMesh(self) -> None:
    it = m_defPEGroundFVMeshList.begin()
    while True:  # was: for(; it != m_defPEGroundFVMeshList.end(); ++it)  TODO(snake): figure out what this loop does
        del *it
    m_defPEGroundFVMeshList.clear()

def AttachPEObstacle(self, pName, fX, fY, fZ, arConvHullList, nConvHullListSize) -> "bool":
    sObsEntity: "sNAVI_OBS_ENTITY" = None

    if pName:
        sObsEntity.strName = pName
    else:
        sObsEntity.strName.clear()

    sObsEntity.fX = fX
    sObsEntity.fY = fY
    sObsEntity.fZ = fZ

    sObsEntity.pObsShape = CNtlNaviPathEngine.GetInstance().GetPathEngine().newShape( nConvHullListSize / 2, arConvHullList )

    if None == sObsEntity.pObsShape:
        CNtlNaviLog.GetInstance().Log( "[EXPORT] Can not create obstacle shape. [%s, %f, %f, %f]", sObsEntity.strName.c_str(), fX, fY, fZ )

        return False

    sObsEntity.pObsAgent = None

    m_defPEObsList.push_back( sObsEntity )

    return True

def ClearPEObstacle(self) -> None:
    it = m_defPEObsList.begin()
    while True:  # was: for(; it != m_defPEObsList.end(); ++it)  TODO(snake): figure out what this loop does
        sObsEntity = *it

        if sObsEntity.pObsShape:
            sObsEntity.pObsShape.destroy()

        if sObsEntity.pObsAgent:
            sObsEntity.pObsAgent.destroy()
    m_defPEObsList.clear()

def AttachPEAgent(self, fRadius) -> None:
    arAgentCoord = [None] * NAVI_AGENT_COORD_COUNT  # was tSigned32[NAVI_AGENT_COORD_COUNT]

    arAgentCoord[0] = WORLD_COORD_TO_PATH_COORD( fRadius )
    arAgentCoord[1] = 0

    arAgentCoord[2] = 0
    arAgentCoord[3] = -WORLD_COORD_TO_PATH_COORD( fRadius )

    arAgentCoord[4] = -WORLD_COORD_TO_PATH_COORD( fRadius )
    arAgentCoord[5] = 0

    arAgentCoord[6] = 0
    arAgentCoord[7] = WORLD_COORD_TO_PATH_COORD( fRadius )

    sAgent: "sNAVI_AGENT_ENTITY" = None

    sAgent.fRadius = fRadius

    sAgent.pShape = CNtlNaviPathEngine.GetInstance().GetPathEngine().newShape( len( arAgentCoord ) / len( *arAgentCoord ) / 2, arAgentCoord )

    if None == sAgent.pShape:
        CNtlNaviLog.GetInstance().Log( "[EXPORT] Can not create agent shape. [%f]", fRadius )

        return

    m_defAgentList.push_back( sAgent )

def ClearPEAgent(self) -> None:
    it = m_defAgentList.begin()
    while True:  # was: for(; it != m_defAgentList.end(); ++it)  TODO(snake): figure out what this loop does
        sAgent = *it

        if sAgent.pShape:
            sAgent.pShape.destroy()
    m_defAgentList.clear()

def ProcessIDInfoData(self) -> "bool":
    # Indoor world group 정보를 읽는다
    # Indoor의 경우 하나의 group만이 존재함
    pIDInfo = m_pNaviDataMng.Load_GroupInDoor()

    if None == pIDInfo:
        return False

    # Main navigation mesh 등록
    m_strWorldModelName = pIDInfo.GetModelName()

    int nCnt, i

    # Navigation mesh 등록

    nCnt = pIDInfo.GetNaviMeshCnt()

    for i in range(0, nCnt):
        AttachNaviMeshInfo( pIDInfo.GetNaviMesh( i ) )

    # Obstacle mesh 등록

    nCnt = pIDInfo.GetObsMeshCnt()

    for i in range(0, nCnt):
        AttachObsMeshInfo( pIDInfo.GetObsMesh( i ) )

    return True

def ProcessPrePEData(self) -> "bool":
    pFullPath: "char" = None

    #////////////////////////////////////////////////////////////////////////
    # Main navigation mesh data => path data
    #////////////////////////////////////////////////////////////////////////

    pFullPath = m_pNaviResMng.BeginNaviRes( m_strWorldModelName.c_str() )

    while pFullPath:
        pNaviEntity = LoadNaviEntityRes( pFullPath )

        if None == pNaviEntity:
            CNtlNaviLog.GetInstance().Log( "[EXPORT] Can not find height map navigation entity. [%s]", pFullPath )

            continue

        # 회전, 이동, 스캐일 Matrix 구성한다
        CNtlNaviMatrix3 matReverse( True )
        matReverse.Scale( 1., 1., -1. )

        CNtlNaviMatrix3 matScale( True )
        matScale.Scale( 1., 1., 1. )

        CNtlNaviMatrix3 matRot( True )
        matRot.MakeEulerRotY( DegreeToRadian( 0. ) )

        matRet = matReverse * matScale * matRot

        CNtlNaviMatrix4 matWorld( True )
        matWorld.SetElem( matRet )

        # Navigation mesh를 구성 및 등록한다
        AttachPEGroundFVMesh( CNtlNaviPENaviFVMesh( pNaviEntity, matWorld ) )

        pFullPath = m_pNaviResMng.NextNaviRes()

    #////////////////////////////////////////////////////////////////////////
    # Navigation mesh data => path data
    #////////////////////////////////////////////////////////////////////////

    itNaviMeshInfoList = m_defNaviMeshInfoList.begin()

    while True:  # was: for(; itNaviMeshInfoList != m_defNaviMeshInfoList.end(); ++itNaviMeshInfoList)  TODO(snake): figure out what this loop does
        pNaviMeshObjInfo = *itNaviMeshInfoList

        pFullPath = m_pNaviResMng.BeginNaviRes( pNaviMeshObjInfo.strModelName.c_str() )

        while pFullPath:
            pNaviEntity = LoadNaviEntityRes( pFullPath )

            if None == pNaviEntity:
                CNtlNaviLog.GetInstance().Log( "[EXPORT] Can not find navigation entity. [%s]", pFullPath )

                continue

            # 회전, 이동, 스캐일 Matrix 구성한다
            CNtlNaviMatrix3 matReverse( True )
            matReverse.Scale( 1., 1., -1. )

            CNtlNaviMatrix3 matScale( True )
            matScale.Scale( pNaviMeshObjInfo.fScaleX, pNaviMeshObjInfo.fScaleY, pNaviMeshObjInfo.fScaleZ )

            CNtlNaviMatrix3 matRot( True )
            matRot.MakeEulerRotY( DegreeToRadian( pNaviMeshObjInfo.fYRotVal ) )

            matRet = matReverse * matScale * matRot

            CNtlNaviMatrix4 matWorld( True )
            matWorld.SetElem( matRet )

            CNtlNaviVector3 vTrans( pNaviMeshObjInfo.fPosX, pNaviMeshObjInfo.fPosY, pNaviMeshObjInfo.fPosZ )
            matWorld.SetRow( 3, vTrans )

            # Navigation mesh를 구성 및 등록한다
            AttachPEGroundFVMesh( CNtlNaviPENaviFVMesh( pNaviEntity, matWorld ) )

            pFullPath = m_pNaviResMng.NextNaviRes()

    #////////////////////////////////////////////////////////////////////////
    # Obstacle mesh data => path data
    #////////////////////////////////////////////////////////////////////////

    itObsMeshInfoList = m_defObsMeshInfoList.begin()

    while True:  # was: for(; itObsMeshInfoList != m_defObsMeshInfoList.end(); ++itObsMeshInfoList)  TODO(snake): figure out what this loop does
        pObsMeshObjInfo = *itObsMeshInfoList

        pFullPath = m_pNaviResMng.BeginObsRes( pObsMeshObjInfo.strModelName.c_str() )

        while pFullPath:
            pNaviEntity = LoadNaviEntityRes( pFullPath )

            if None == pNaviEntity:
                CNtlNaviLog.GetInstance().Log( "[EXPORT] Can not find obstacle entity. [%s]", pFullPath )

                continue

            # 회전, 이동, 스캐일 Matrix 구성한다
            CNtlNaviMatrix3 matReverse( True )
            matReverse.Scale( 1., 1., -1. )

            CNtlNaviMatrix3 matScale( True )
            matScale.Scale( pObsMeshObjInfo.fScaleX, pObsMeshObjInfo.fScaleY, pObsMeshObjInfo.fScaleZ )

            CNtlNaviMatrix3 matRot( True )
            matRot.MakeEulerRotY( DegreeToRadian( pObsMeshObjInfo.fYRotVal ) )

            matRet = matReverse * matScale * matRot

            CNtlNaviMatrix4 matWorld( True )
            matWorld.SetElem( matRet )

            # Navigation mesh를 구성한다
            pObsNaviMesh = CNtlNaviPENaviFVMesh( pNaviEntity, matWorld )

            # 변환된 Vertex 정보를 뽑아낸다
            defPosList: "CNtlConvexHull.vecdef_POS_LIST" = None
            nVertCnt = pObsNaviMesh.vertices()
            for i in range(0, nVertCnt):
                defPosList.push_back
                ( std.make_pair ( PATH_COORD_TO_WORLD_COORD( pObsNaviMesh.vertexX( i ) ), PATH_COORD_TO_WORLD_COORD( pObsNaviMesh.vertexY( i ) ) ) )
            del pObsNaviMesh

            # 컨벡스헐 정보를 구성한다
            CNtlConvexHull clConvHull( defPosList )
            clConvHull.BuildHull()

            pConvHullList = tSigned32[clConvHull.GetHullListSize() * 2]

            float fX, fY
            nConvHullCnt = 0
            pConvHullPos = clConvHull.BeginHull()
            while pConvHullPos:
                fX = pConvHullPos.first
                fY = pConvHullPos.second

                pConvHullList[nConvHullCnt += 1] = WORLD_COORD_TO_PATH_COORD( fX )
                pConvHullList[nConvHullCnt += 1] = WORLD_COORD_TO_PATH_COORD( fY )

                pConvHullPos = clConvHull.NextHull()

            # Obstacle을 등록한다한다
            if not AttachPEObstacle( pFullPath, pObsMeshObjInfo.fPosX, pObsMeshObjInfo.fPosY, pObsMeshObjInfo.fPosZ, pConvHullList, nConvHullCnt ):
                CNtlNaviLog.GetInstance().Log( "[EXPORT] Building obstacle mesh failed. [%s]", pFullPath )

            del pConvHullList

            pFullPath = m_pNaviResMng.NextObsRes()

    #////////////////////////////////////////////////////////////////////////
    # agent data => path data
    #////////////////////////////////////////////////////////////////////////

    itAgent = m_sInputParam.vecdef_AgentList.begin()
    while True:  # was: for(; itAgent != m_sInputParam.vecdef_AgentList.end(); ++itAgent)  TODO(snake): figure out what this loop does
        AttachPEAgent( *itAgent )

    if GetSizePEGroundFVMesh() <= 0:
        return False

    return True


def ProcessPEData(self) -> "bool":
    #////////////////////////////////////////////////////////////////////////
    # Build ground mesh
    #////////////////////////////////////////////////////////////////////////

    nFVMeshListSize = m_defPEGroundFVMeshList.size()
    pparFaceVertMeshList = iFaceVertexMesh* [nFVMeshListSize]
    for idx in range(0, nFVMeshListSize):
        pparFaceVertMeshList[idx] = m_defPEGroundFVMeshList[idx]

    m_pMesh = CNtlNaviPathEngine.GetInstance().GetPathEngine().buildMeshFromContent( pparFaceVertMeshList, nFVMeshListSize, None )

    if None == m_pMesh:
        CNtlNaviLog.GetInstance().Log( "[EXPORT] Building ground mesh failed." )

        return False

    m_pColContext = m_pMesh.newContext()

    if None == m_pColContext:
        CNtlNaviLog.GetInstance().Log( "[EXPORT] Building context failed." )

        return False

    #////////////////////////////////////////////////////////////////////////
    # Build path engine obstacle
    #////////////////////////////////////////////////////////////////////////

    itObs = m_defPEObsList.begin()
    while True:  # was: for(; itObs != m_defPEObsList.end(); ++itObs)  TODO(snake): figure out what this loop does
        sObsEntity = *itObs

        arPos = [None] * 3  # was tSigned32[3]
        arPos[0] = WORLD_COORD_TO_PATH_COORD( sObsEntity.fX )
        arPos[1] = WORLD_COORD_TO_PATH_COORD( sObsEntity.fZ )
        arPos[2] = WORLD_COORD_TO_PATH_COORD( sObsEntity.fY )

        Pos = m_pMesh.positionNear3DPoint( arPos, 0, MAX_PATH_HEIGHT )

        if Pos.cell == -1:
            CNtlNaviLog.GetInstance().Log( "[EXPORT] Can not positioning obstacle. [%s, %f, %f, %f]", sObsEntity.strName.c_str(), sObsEntity.fX, sObsEntity.fY, sObsEntity.fZ )

            continue

        sObsEntity.pObsAgent = m_pMesh.placeAgent( sObsEntity.pObsShape, Pos )

        m_pColContext.addAgent( sObsEntity.pObsAgent )

    m_pMesh.burnContextIntoMesh( m_pColContext )

    return True

def ProcessPostPEData(self) -> "bool":
    if m_pMesh:
        #////////////////////////////////////////////////////////////////////////
        #
        #	Export ground mesh
        #
        #////////////////////////////////////////////////////////////////////////

        if True:  # scoped block (python does not have those, so here is an if)
            strMeshFileName = m_strExportPath
            AttachBackSlash( strMeshFileName )

            szTempBuffer = [None] * 128  # was char[128]
            sprintf_s( szTempBuffer, 128, "%d.%s", 0, PE_FIELD_GROUP_MESH_EXT )
            strMeshFileName += szTempBuffer

            CPathDataOutStream clMeshStream( strMeshFileName.c_str() )
            m_pMesh.saveGround( "tok", True, clMeshStream )

        #////////////////////////////////////////////////////////////////////////
        #
        #	Export agent
        #
        #////////////////////////////////////////////////////////////////////////

        if True:  # scoped block (python does not have those, so here is an if)
            szTempBuffer = [None] * 128  # was char[128]

            itAgent = m_defAgentList.begin()
            while True:  # was: for(; itAgent != m_defAgentList.end(); ++itAgent)  TODO(snake): figure out what this loop does
                sAgent = *itAgent

                m_pMesh.generateCollisionPreprocessFor( sAgent.pShape, 0 )
                m_pMesh.generatePathfindPreprocessFor( sAgent.pShape, 0 )

                #////////////////////////////////////////////////////////////////////////
                # Collision preprocess export
                #////////////////////////////////////////////////////////////////////////

                if True:  # scoped block (python does not have those, so here is an if)
                    strColPreFileName = m_strExportPath
                    AttachBackSlash( strColPreFileName )

                    sprintf_s( szTempBuffer, 128, "%d_%d.%s", 0, WORLD_COORD_TO_PATH_COORD(sAgent.fRadius), PE_FIELD_GROUP_COL_PRE_EXT )
                    strColPreFileName += szTempBuffer

                    CPathDataOutStream clColPreOutStream( strColPreFileName.c_str() )
                    m_pMesh.saveCollisionPreprocessFor( sAgent.pShape, clColPreOutStream )

                #////////////////////////////////////////////////////////////////////////
                # Path find preprocess export
                #////////////////////////////////////////////////////////////////////////

                if True:  # scoped block (python does not have those, so here is an if)
                    strPFPreFileName = m_strExportPath
                    AttachBackSlash( strPFPreFileName )

                    sprintf_s( szTempBuffer, 128, "%d_%d.%s", 0, WORLD_COORD_TO_PATH_COORD(sAgent.fRadius), PE_FIELD_GROUP_PATH_FIND_PRE_EXT )
                    strPFPreFileName += szTempBuffer

                    CPathDataOutStream clPFPreOutStream( strPFPreFileName.c_str() )
                    m_pMesh.savePathfindPreprocessFor( sAgent.pShape, clPFPreOutStream )

    return True
