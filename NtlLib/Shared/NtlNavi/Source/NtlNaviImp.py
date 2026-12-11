# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviImp.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviImp.cpp` (734 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviImp import *  # noqa: F403 (it is fine)
from NtlNaviLog import *  # noqa: F403 (it is fine)
from NtlNaviPathEngine import *  # noqa: F403 (it is fine)
from NtlNaviLoadingQueue import *  # noqa: F403 (it is fine)
from NtlNaviPEDataExportMng import *  # noqa: F403 (it is fine)
from NtlNaviPEDataImportMng import *  # noqa: F403 (it is fine)
from NtlNaviPEWorld import *  # noqa: F403 (it is fine)


REG_BASIG_ATTR_CHECK_FALG = lambda  group, basic : m_aruiBasicAttributeCheckFlag[basic] |= 0x00000001 << group


def GetInstance(self) -> "CNtlNaviImp":
    g_clNaviImp: "CNtlNaviImp" = None
    return &g_clNaviImp

def __init__(self):
    memset( m_aruiBasicAttributeCheckFlag, 0, len( m_aruiBasicAttributeCheckFlag ) )

    m_pLoadingQueue = None

    m_pNaviPEDataExporter = None
    m_pNaviPEDataImporter = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pLog, pPathDllName, bThreadLoading) -> "bool":
    Delete()

    memset( m_aruiBasicAttributeCheckFlag, 0, len( m_aruiBasicAttributeCheckFlag ) )

    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_TOWN, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE )
    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_TOWN, DBO_WORLD_ATTR_BASIC_FORBID_VEHICLE )
    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_TOWN, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE )
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_TOWN, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE)


    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE )
    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP )
    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE )
    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_ENABLE_SWIM )
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE)

    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_FORBID_PC_BATTLE, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE )
    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_FORBID_PC_BATTLE, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE )
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_FORBID_PC_BATTLE, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE)

    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_FORBID_PC_SHOP, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP )

    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_FORBID_ALL_MOVE, DBO_WORLD_ATTR_BASIC_FORBID_PC_MOVE )
    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_FORBID_ALL_MOVE, DBO_WORLD_ATTR_BASIC_FORBID_NPC_MOVE )
    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_FORBID_ALL_MOVE, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE )

    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_FORBID_MOB_MOVE, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE )

    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP)
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_DAMAGE_SMALL)

    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE)
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE)
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP)
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_ENABLE_SWIM)
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_DAMAGE_LARGE)
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE)

    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_DRAGONBALL_SCRAMBLE_SAFE_ZONE, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE)

    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FREE_PVP_ZONE)
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FORBID_VEHICLE)
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP)
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE)
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE)
    REG_BASIG_ATTR_CHECK_FALG(DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE)

    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_MINI_INDOOR_TILE, DBO_WORLD_ATTR_BASIC_MINI_INDOOR )

    REG_BASIG_ATTR_CHECK_FALG( DBO_WORLD_ATTR_GROUP_MINI_INDOOR_GATE, DBO_WORLD_ATTR_BASIC_MINI_INDOOR )

    CNtlNaviLog.GetInstance().SetLog( pLog )

    if not CNtlNaviPathEngine.GetInstance().Create( pPathDllName ):
        CNtlNaviLog.GetInstance().Log( "[PATHENGINE] Creating path engine failed. %s", pPathDllName )

        return False

    if bThreadLoading:
        m_pLoadingQueue = CNtlLoadingQueue

        if not m_pLoadingQueue.Create():
            CNtlNaviLog.GetInstance().Log( "[PATHENGINE] Creating loading queue failed." )

            return False
    else:
        m_pLoadingQueue = None

    return True

def Delete(self) -> None:
    if m_pNaviPEDataExporter:
        del m_pNaviPEDataExporter
        m_pNaviPEDataExporter = None

    if m_pNaviPEDataImporter:
        del m_pNaviPEDataImporter
        m_pNaviPEDataImporter = None

    if m_pLoadingQueue:
        del m_pLoadingQueue
        m_pLoadingQueue = None

    CNtlNaviPathEngine.GetInstance().Delete()

    CNtlNaviLog.GetInstance().SetLog( None )

def ImportWorldToolData(self, pRootFolder) -> "bool":
    # 기존의 CNtlNaviPEDataExportMng가 있으면 삭제
    if m_pNaviPEDataExporter:
        del m_pNaviPEDataExporter
        m_pNaviPEDataExporter = None

    # 새로운 CNtlNaviPEDataExportMng 생성
    m_pNaviPEDataExporter = CNtlNaviPEDataExportMng

    if not m_pNaviPEDataExporter.Create():
        CNtlNaviLog.GetInstance().Log( "[IMPORT] Creating path engine data export manager failed." )

        del m_pNaviPEDataExporter
        m_pNaviPEDataExporter = None

        return False

    if not m_pNaviPEDataExporter.ImportWorldAll( pRootFolder ):
        CNtlNaviLog.GetInstance().Log( "[IMPORT] Import world tool data failed. [%s]", pRootFolder )

        del m_pNaviPEDataExporter
        m_pNaviPEDataExporter = None

        return False

    return True

def GetListImportedWorldIDList(self, vecOut) -> None:
    if m_pNaviPEDataExporter == None:
        # 아직 Data Export manager가 생성되어 있지 않다.
        return

    m_pNaviPEDataExporter.GetListImportedWorldIDList( vecOut )

def ExportPathEngineData(self, pRootFolder) -> "bool":
    if None == m_pNaviPEDataExporter:
        CNtlNaviLog.GetInstance().Log( "[EXPORT] path engine data to export does not exist. [%s]", pRootFolder )

        return False

    return m_pNaviPEDataExporter.ExportWorldAll( pRootFolder )

def ExportPathEngineDataSelect(self, pRootFolder, list) -> "bool":
    if None == m_pNaviPEDataExporter:
        CNtlNaviLog.GetInstance().Log( "[EXPORT] path engine data to export does not exist. [%s]", pRootFolder )

        return False

    return m_pNaviPEDataExporter.ExportWorldList( pRootFolder, list )

def UpdateToolData(self) -> "bool":
    if m_pNaviPEDataExporter:
        return m_pNaviPEDataExporter.UpdateToolData()

    return True

def GetWorldVertexCount(self, hHandle) -> "int":
    if None == m_pNaviPEDataImporter:
        return -1

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( hHandle )
    if pPEWorld == None:
        return -1

    return pPEWorld.GetGroundVertexCount()

def GetWorldVertexCount(self, uiWorldID) -> "int":
    if None == m_pNaviPEDataImporter:
        return -1

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( uiWorldID )
    if pPEWorld == None:
        return -1

    return pPEWorld.GetGroundVertexCount()

def GetWorldVertexToBuffer(self, hHandle, pBuffer) -> "bool":
    if None == m_pNaviPEDataImporter:
        return False

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( hHandle )
    if pPEWorld == None:
        return False

    return pPEWorld.GetGroundVertexToBuffer( pBuffer )

def GetWorldVertexToBuffer(self, uiWorldID, pBuffer) -> "bool":
    if None == m_pNaviPEDataImporter:
        return False

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( uiWorldID )
    if pPEWorld == None:
        return False

    return pPEWorld.GetGroundVertexToBuffer( pBuffer )

def GetNearestMesh(self, hHandle, vPos) -> "iMesh":
    if None == m_pNaviPEDataImporter:
        return None

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( hHandle )
    if pPEWorld == None:
        return None

    CNtlNaviVector3 vNaviPos( vPos.x, vPos.y, vPos.z )

    return pPEWorld.GetNearestMesh( vNaviPos )

#
# \brief 패스 엔진 데이타를 로드한다.
# \param pRootFolder		패스엔진 Data가 들어 있는 상위 폴더
# \param defWorldIDList		월드의 Resource ID list
# \param byLoadFlags		Load flags
# \return 성공여부
def LoadPathEngineData(self, pRootFolder, defWorldIDList, byLoadFlags) -> "bool":
    if m_pNaviPEDataImporter:
        del m_pNaviPEDataImporter
        m_pNaviPEDataImporter = None

    m_pNaviPEDataImporter = CNtlNaviPEDataImportMng

    if not m_pNaviPEDataImporter.Create():
        CNtlNaviLog.GetInstance().Log( "[IMPORT] Import path engine data failed. [%s, %d, %d]", pRootFolder, defWorldIDList.size(), byLoadFlags )

        del m_pNaviPEDataImporter
        m_pNaviPEDataImporter = None

        return False

    if not m_pNaviPEDataImporter.ImportWorlds( pRootFolder, defWorldIDList, byLoadFlags ):
        CNtlNaviLog.GetInstance().Log( "[IMPORT] Import path engine data failed. [%s, %d, %d]", pRootFolder, defWorldIDList.size(), byLoadFlags )

        del m_pNaviPEDataImporter
        m_pNaviPEDataImporter = None

        return False

    return True

def WaitUntilLoadingFinish(self, uiWaitTime, uiResult) -> "bool":
    if m_pNaviPEDataImporter:
        return m_pNaviPEDataImporter.WaitUntilLoadingFinish( uiWaitTime, uiResult )

    return True

def GetLoadingTime(self) -> "int":
    if m_pNaviPEDataImporter:
        return m_pNaviPEDataImporter.GetLoadingTime()

    return 0xffffffff

def GetTotalMemory(self) -> "long":
    return CNtlNaviPathEngine.GetInstance().GetPathEngine().totalMemoryAllocated()

def CreateInstanceHandler(self, uiWorldID) -> "NAVI_INST_HANDLE":
    if m_pNaviPEDataImporter:
        return m_pNaviPEDataImporter.CreateInstanceHandler( uiWorldID )

    return None

def DeleteInstanceHandler(self, hHandle) -> None:
    if m_pNaviPEDataImporter:
        m_pNaviPEDataImporter.DeleteInstanceHandler( hHandle )

def IsPropDataLoaded(self, uiWorldID) -> "bool":
    if None == m_pNaviPEDataImporter:
        return False

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( uiWorldID )

    if None == pPEWorld:
        return False

    if pPEWorld.GetCurState() != CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
        return False

    if pPEWorld.GetLoadedFlags() & ePATH_DATA_LOAD_FLAG_LOAD_ONLY_PROPERTY:
        return True

    return False

def IsPathDataLoaded(self, uiWorldID) -> "bool":
    if None == m_pNaviPEDataImporter:
        return False

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( uiWorldID )

    if None == pPEWorld:
        return False

    if pPEWorld.GetCurState() != CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
        return False

    if pPEWorld.GetLoadedFlags() & ePATH_DATA_LOAD_FLAG_LOAD_ONLY_WORLD:
        return True

    return False

def CanSupportAgent(self, hHandle, fAgentRadius) -> "bool":
    if None == m_pNaviPEDataImporter:
        return False

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( hHandle )

    if None == pPEWorld:
        return False

    if pPEWorld.GetCurState() != CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
        return False

    return pPEWorld.CanSupportAgent( fAgentRadius )

#
# \brief World 의
# \param x		World의 X 좌표
# \param z		World의 Z 좌표
# \return
def GetTextAllIndex(self, hHandle, x, z) -> "int":
    if None == m_pNaviPEDataImporter:
        return 0xffffffff

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( hHandle )

    if None == pPEWorld:
        return 0xffffffff

    if pPEWorld.GetCurState() != CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
        return 0xffffffff

    return pPEWorld.GetTextAllIndex( x, z )

def GetZoneIndex(self, hHandle, x, z) -> "int":
    if None == m_pNaviPEDataImporter:
        return 0xffffffff

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( hHandle )

    if None == pPEWorld:
        return 0xffffffff

    if pPEWorld.GetCurState() != CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
        return 0xffffffff

    return pPEWorld.GetZoneIndex( x, z )

def GetAttribute(self, hHandle, x, z) -> "int":
    if None == m_pNaviPEDataImporter:
        return 0

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( hHandle )

    if None == pPEWorld:
        return 0

    if pPEWorld.GetCurState() != CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
        return 0

    return pPEWorld.GetAttribute( x, z )

def IsBasicAttributeSet(self, hHandle, x, z, eAttrBasic) -> "bool":
    if DBO_WORLD_ATTR_BASIC_FIRST > eAttrBasic or DBO_WORLD_ATTR_BASIC_LAST < eAttrBasic:
        return False

    uiAttribute = GetAttribute( hHandle, x, z )

    if 0 == (uiAttribute & m_aruiBasicAttributeCheckFlag[eAttrBasic] ):
        return False

    return True

def GetHeight(self, hHandle, x, y, z) -> "float":
    if None == m_pNaviPEDataImporter:
        return NAVI_FLT_MAX

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( hHandle )

    if None == pPEWorld:
        return NAVI_FLT_MAX

    if pPEWorld.GetCurState() != CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
        return NAVI_FLT_MAX

    return pPEWorld.GetHeight( x, y, z )

def GetGuaranteedHeight(self, hHandle, x, y, z) -> "float":
    if None == m_pNaviPEDataImporter:
        return NAVI_FLT_MAX

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( hHandle )

    if None == pPEWorld:
        return NAVI_FLT_MAX

    if pPEWorld.GetCurState() != CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
        return NAVI_FLT_MAX

    return pPEWorld.GetGuaranteedHeight( x, y, z )

def FindNearestPos(self, hHandle, fAgentRadius, sSrcPos, nHorizRange, nClosestRange) -> "bool":
    if None == m_pNaviPEDataImporter:
        return False

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( hHandle )

    if None == pPEWorld:
        return False

    if pPEWorld.GetCurState() != CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
        return False

    CNtlNaviVector3 vSrcPos( sSrcPos.x, sSrcPos.y, sSrcPos.z )

    bRet = pPEWorld.FindNearestPos( hHandle, fAgentRadius, vSrcPos, nHorizRange, nClosestRange )

    if bRet:
        sSrcPos.x = vSrcPos.GetX()
        sSrcPos.y = vSrcPos.GetY()
        sSrcPos.z = vSrcPos.GetZ()

    return bRet

def FindNearestPos(self, hHandle, fAgentRadius, sSrcPos) -> "bool":
    return FindNearestPos(hHandle, fAgentRadius, sSrcPos, PATH_HORIZ_RANGE, PATH_CLOSEST_RANGE)

#
# \brief Source position 에서 Target position 까지 충돌 테스트를 한다.
# \remark 이 함수는 충돌이 되었냐 안되었냐만 판단한다. 충돌이 된 곳의 위치가 필요하다면 CNtlNaviImp::FirstCollisionTest 함수를 참조한다.
# \param hHandle WORLD의 ID와 iMesh Data를 가지는 구조체를 ( void* ) 으로 캐스팅하기 위해 사용되는 Handle
# \param lAgentRadius Agent의 반지름
# \param vSourcePos	시작 좌표
# \param vTargetPos 끝 좌표
# \param nHorizRange Max horizontal range search
# \return 충돌 결과를 나타내는 eCOL_TEST_RESULT 열거형
def CollisionTest(self, hHandle, fAgentRadius, sSrcPos, sDestPos, nHorizRange) -> "eCOL_TEST_RESULT":
    if None == m_pNaviPEDataImporter:
        return eCOL_TEST_RESULT_FAILED

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld(hHandle)

    if None == pPEWorld:
        return eCOL_TEST_RESULT_FAILED

    if pPEWorld.GetCurState() != CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
        return eCOL_TEST_RESULT_FAILED

    CNtlNaviVector3 vSrcPos(sSrcPos.x, sSrcPos.y, sSrcPos.z)
    CNtlNaviVector3 vDestPos(sDestPos.x, sDestPos.y, sDestPos.z)

    return pPEWorld.CollisionTest(hHandle, fAgentRadius, vSrcPos, vDestPos, nHorizRange)

def CollisionTest(self, hHandle, fAgentRadius, sSrcPos, sDestPos) -> "eCOL_TEST_RESULT":
    return CollisionTest(hHandle, fAgentRadius, sSrcPos, sDestPos, PATH_HORIZ_RANGE)

#
# \brief Source position 에서 Target position 까지 충돌 테스트를 하여 충돌된 곳의 position을 알아낸다.
# \remark 현재 이 함수는 WORLD의 Y 좌표는 정확하지 않으므로 Y의 정확도는 보증할 수 없다.
# \param hHandle WORLD의 ID와 iMesh Data를 가지는 구조체를 ( void* ) 으로 캐스팅하기 위해 사용되는 Handle
# \param lAgentRadius Agent의 반지름
# \param sSrcPos 시작 좌표
# \param sDestPos 끝 좌표
# \param sFirstCollisionPos 충돌된 곳의 좌표가 출력된다.
# \return 충돌 결과를 나타내는 eCOL_TEST_RESULT 열거형
def FirstCollisionTest(self, hHandle, fAgentRadius, sSrcPos, sDestPos, sFirstCollisionPos) -> "eCOL_TEST_RESULT":
    if None == m_pNaviPEDataImporter:
        return eCOL_TEST_RESULT_FAILED

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( hHandle )

    if None == pPEWorld:
        return eCOL_TEST_RESULT_FAILED

    if pPEWorld.GetCurState() != CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
        return eCOL_TEST_RESULT_FAILED

    CNtlNaviVector3 vSrcPos( sSrcPos.x, sSrcPos.y, sSrcPos.z )
    CNtlNaviVector3 vDestPos( sDestPos.x, sDestPos.y, sDestPos.z )
    vFirstCollisionPos: "CNtlNaviVector3" = None

    eTestResult = pPEWorld.FirstCollisionTest( hHandle, fAgentRadius, vSrcPos, vDestPos, vFirstCollisionPos )
    sFirstCollisionPos.x = vFirstCollisionPos.GetX()
    sFirstCollisionPos.y = vFirstCollisionPos.GetY()
    sFirstCollisionPos.z = vFirstCollisionPos.GetZ()

    return eTestResult

def FindPath(self, hHandle, fAgentRadius, sSrcPos, sDestPos, defNaviPosList) -> "bool":
    if None == m_pNaviPEDataImporter:
        return False

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld( hHandle )

    if None == pPEWorld:
        return False

    if pPEWorld.GetCurState() != CNtlNaviPEWorld.eNAVI_PE_STATE_COMPLETE:
        return False

    CNtlNaviVector3 vSrcPos( sSrcPos.x, sSrcPos.y, sSrcPos.z )
    CNtlNaviVector3 vDestPos( sDestPos.x, sDestPos.y, sDestPos.z )

    return pPEWorld.FindPath( hHandle, fAgentRadius, vSrcPos, vDestPos, defNaviPosList )

def IsValidPos(self, hHandle, sSrcPos) -> "bool":
    if None == m_pNaviPEDataImporter:
        return False

    pPEWorld = m_pNaviPEDataImporter.FindNaviWorld(hHandle)

    if None == pPEWorld:
        return False

    return pPEWorld.IsValidPos(sSrcPos)
