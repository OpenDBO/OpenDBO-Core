# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWEWorld.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWEWorld.cpp` (639 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviWEWorld import *  # noqa: F403 (it is fine)
from NtlNaviLog import *  # noqa: F403 (it is fine)


def __init__(self, pNaviResMng):
    m_pNaviResMng = pNaviResMng

    m_pNaviDataMng = CNtlNaviDataMng

def __del__(self):
    Destroy()

    if m_pNaviDataMng:
        del m_pNaviDataMng
        m_pNaviDataMng = None

def ImportWEData(self, pPath) -> "bool":
    Destroy()

    # Navigation data manager 생성
    if not m_pNaviDataMng.Create( pPath ):
        CNtlNaviLog.GetInstance().Log( "[IMPORT] Creating the navi data manager failed. [%s]", pPath )

        return False

    # Navigation world info 로딩
    if None == m_pNaviDataMng.Load_World():
        CNtlNaviLog.GetInstance().Log( "[IMPORT] Can not import world info data. [%s]", pPath )

        return False

    return True

def ExportPEData(self, pPath) -> "bool":
    CreateDirectory( pPath, None )

    match m_pNaviDataMng.GetLoadedWorld().GetType():
        case eNAVI_INFO_WORLD_OUTDOOR:
            # Export world info
            if not ExportODWorldInfo( pPath ):
                return False

            # Export outdoor property
            if not ExportODWorldProperty( pPath ):
                return False

            # Export outdoor world
            if not ExportODWorldGroup( pPath ):
                return False

            return True
        break

        case eNAVI_INFO_WORLD_INDOOR:
            # Export world info
            if not ExportIDWorldInfo( pPath ):
                return False

            # Export indoor property
            if not ExportIDWorldProperty( pPath ):
                return False

            # Export indoor world
            if not ExportIDWorld( pPath ):
                return False

            return True
        break

    return False

def ExportPEData(self, pPath, list) -> "bool":
    CreateDirectory( pPath, None )

    match m_pNaviDataMng.GetLoadedWorld().GetType():
        case eNAVI_INFO_WORLD_OUTDOOR:
            # Export world info
            if not ExportODWorldInfo( pPath ):
                return False

            # Export outdoor property
            if not ExportODWorldProperty( pPath, list ):
                return False

            # Export outdoor world
            if not ExportODWorldGroup( pPath, list ):
                return False

            return True
        break

        case eNAVI_INFO_WORLD_INDOOR:
            # Export world info
            if not ExportIDWorldInfo( pPath ):
                return False

            # Export indoor property
            if not ExportIDWorldProperty( pPath ):
                return False

            # Export indoor world
            if not ExportIDWorld( pPath ):
                return False

            return True
        break

    return False
def UpdateToolData(self) -> "bool":
    itOD = m_defODGroupExporterList.begin()
    while True:  # was: for(; itOD != m_defODGroupExporterList.end();)  TODO(snake): figure out what this loop does
        pExpoter = *itOD

        if pExpoter.Update():
            if pExpoter.GetCurState() == CNtlNaviODGroupExporter.eEXPORT_STATE_COMPLTE:
                del pExpoter
                itOD = m_defODGroupExporterList.erase( itOD )
            else:
                itOD += 1
        else:
            del pExpoter
            itOD = m_defODGroupExporterList.erase( itOD )

    itID = m_defIDGroupExporterList.begin()
    while True:  # was: for(; itID != m_defIDGroupExporterList.end();)  TODO(snake): figure out what this loop does
        pExpoter = *itID

        if pExpoter.Update():
            if pExpoter.GetCurState() == CNtlNaviIDGroupExporter.eEXPORT_STATE_COMPLTE:
                del pExpoter
                itID = m_defIDGroupExporterList.erase( itID )
            else:
                itID += 1
        else:
            del pExpoter
            itID = m_defIDGroupExporterList.erase( itID )

    return True

def GetWorldID(self) -> "int":
    if None == m_pNaviDataMng:
        return 0xffffffff

    pWorldInfo = m_pNaviDataMng.GetLoadedWorld()

    if None == pWorldInfo:
        return 0xffffffff

    return pWorldInfo.GetWorldID()

def Destroy(self) -> None:
    ClearIDGroupExporter()

    ClearODGroupExporter()

    if m_pNaviDataMng:
        m_pNaviDataMng.Delete()

def ExportODWorldInfo(self, pExportPath) -> "bool":
    pWorldOD = m_pNaviDataMng.GetLoadedWorld()

    if None == pWorldOD:
        CNtlNaviLog.GetInstance().Log( "[EXPORT] Exporting the world info failed. [%s]", pExportPath )

        return False

    if not pWorldOD.Export( pExportPath ):
        CNtlNaviLog.GetInstance().Log( "[EXPORT] Exporting the world info failed. [%s]", pExportPath )

        return False

    return True

def ExportIDWorldInfo(self, pExportPath) -> "bool":
    pWorldID = m_pNaviDataMng.GetLoadedWorld()

    if None == pWorldID:
        CNtlNaviLog.GetInstance().Log( "[EXPORT] Exporting the world info failed. [%s]", pExportPath )

        return False

    if not pWorldID.Export( pExportPath ):
        CNtlNaviLog.GetInstance().Log( "[EXPORT] Exporting the world info failed. [%s]", pExportPath )

        return False

    return True

def ExportODWorldGroup(self, pExportPath) -> "bool":
    # Build export path
    strExportPath = pExportPath
    AttachBackSlash( strExportPath )

    strExportPath += PE_PATHENGINE_FOLDER

    # Create export path directory
    .CreateDirectory( strExportPath.c_str(), None )

    # Export world group
    pWorldOD = m_pNaviDataMng.GetLoadedWorld()

    sInputParam: "CNtlNaviODGroupExporter.sINPUT_PARAM" = None

    sInputParam.strWorldName = pWorldOD.GetWorldName()

    nAgencyCnt = pWorldOD.GetAgencyCnt()
    for i in range(0, nAgencyCnt):
        sInputParam.vecdef_AgentList.push_back( pWorldOD.GetAgency( i ) )

    pWorldOD.GetWorldMinPos( sInputParam.fMinWorldPosX, sInputParam.fMinWorldPosZ )
    pWorldOD.GetWorldMaxPos( sInputParam.fMaxWorldPosX, sInputParam.fMaxWorldPosZ )

    sInputParam.fFieldSize = pWorldOD.GetFieldSize()
    sInputParam.fTileSize = pWorldOD.GetTileSize()

    sInputParam.uiCrossFieldCntOfGroup = pWorldOD.GetCrossFieldCntOfGroup()
    sInputParam.uiCrossFieldCntOfWorld = ((sInputParam.fMaxWorldPosX - sInputParam.fMinWorldPosX) / sInputParam.fFieldSize)
    sInputParam.uiCrossGroupCntOfWorld = sInputParam.uiCrossFieldCntOfWorld / sInputParam.uiCrossFieldCntOfGroup
    sInputParam.uiCrossSectorCntOfField = sqrt( CNtlNaviGroupOutDoorInfo.eSECTOR_MAX )
    sInputParam.fOverlapSize = pWorldOD.GetOverlapSize()

    fCrossGroupSize = sInputParam.uiCrossFieldCntOfGroup * sInputParam.fFieldSize

    while True:  # was: for(unsigned int z = 0; z < sInputParam.uiCrossGroupCntOfWorld; ++z)  TODO(snake): figure out what this loop does
        while True:  # was: for(unsigned int x = 0; x < sInputParam.uiCrossGroupCntOfWorld; ++x)  TODO(snake): figure out what this loop does
            sInputParam.fMinGroupPosX = sInputParam.fMinWorldPosX + x * fCrossGroupSize - sInputParam.fOverlapSize
            sInputParam.fMinGroupPosX = sInputParam.fMinGroupPosX < sInputParam.fMinWorldPosX ? sInputParam.fMinWorldPosX : sInputParam.fMinGroupPosX

            sInputParam.fMaxGroupPosX = sInputParam.fMinWorldPosX + (x+1) * fCrossGroupSize + sInputParam.fOverlapSize
            sInputParam.fMaxGroupPosX = sInputParam.fMaxGroupPosX > sInputParam.fMaxWorldPosX ? sInputParam.fMaxWorldPosX : sInputParam.fMaxGroupPosX

            sInputParam.fMinGroupPosZ = sInputParam.fMinWorldPosZ + z * fCrossGroupSize - sInputParam.fOverlapSize
            sInputParam.fMinGroupPosZ = sInputParam.fMinGroupPosZ < sInputParam.fMinWorldPosZ ? sInputParam.fMinWorldPosZ : sInputParam.fMinGroupPosZ

            sInputParam.fMaxGroupPosZ = sInputParam.fMinWorldPosZ + (z+1) * fCrossGroupSize + sInputParam.fOverlapSize
            sInputParam.fMaxGroupPosZ = sInputParam.fMaxGroupPosZ > sInputParam.fMaxWorldPosZ ? sInputParam.fMaxWorldPosZ : sInputParam.fMaxGroupPosZ

            sInputParam.uiMinXGroupID = ((sInputParam.fMinGroupPosX - sInputParam.fMinWorldPosX) / fCrossGroupSize)
            sInputParam.uiMaxXGroupID = ((sInputParam.fMaxGroupPosX - sInputParam.fMinWorldPosX - 0.5) / fCrossGroupSize)

            sInputParam.uiMinZGroupID = ((sInputParam.fMinGroupPosZ - sInputParam.fMinWorldPosZ) / fCrossGroupSize)
            sInputParam.uiMaxZGroupID = ((sInputParam.fMaxGroupPosZ - sInputParam.fMinWorldPosZ - 0.5) / fCrossGroupSize)

            sInputParam.uiGroupID = x + z * sInputParam.uiCrossGroupCntOfWorld

            sInputParam.uiCrossVertexCntOfGroup = ((sInputParam.fMaxGroupPosX - sInputParam.fMinGroupPosX) / sInputParam.fTileSize + 1)
            sInputParam.uiVerticalVertexCntOfGroup = ((sInputParam.fMaxGroupPosZ - sInputParam.fMinGroupPosZ) / sInputParam.fTileSize + 1)

            AttachODGroupExporter( strExportPath.c_str(), m_pNaviResMng, m_pNaviDataMng, sInputParam )

    return True

def ExportODWorldGroup(self, pExportPath, list) -> "bool":
    # Build export path
    strExportPath = pExportPath
    AttachBackSlash( strExportPath )

    strExportPath += PE_PATHENGINE_FOLDER

    # Create export path directory
    .CreateDirectory( strExportPath.c_str(), None )

    # Export world group
    pWorldOD = m_pNaviDataMng.GetLoadedWorld()

    sInputParam: "CNtlNaviODGroupExporter.sINPUT_PARAM" = None

    sInputParam.strWorldName = pWorldOD.GetWorldName()
    CNtlNaviLog.GetInstance().Log("Export world: [%s]", sInputParam.strWorldName.c_str())
    nAgencyCnt = pWorldOD.GetAgencyCnt()
    for i in range(0, nAgencyCnt):
        sInputParam.vecdef_AgentList.push_back( pWorldOD.GetAgency( i ) )

    pWorldOD.GetWorldMinPos( sInputParam.fMinWorldPosX, sInputParam.fMinWorldPosZ )
    pWorldOD.GetWorldMaxPos( sInputParam.fMaxWorldPosX, sInputParam.fMaxWorldPosZ )

    sInputParam.fFieldSize = pWorldOD.GetFieldSize()
    sInputParam.fTileSize = pWorldOD.GetTileSize()

    sInputParam.uiCrossFieldCntOfGroup = pWorldOD.GetCrossFieldCntOfGroup()
    sInputParam.uiCrossFieldCntOfWorld = ((sInputParam.fMaxWorldPosX - sInputParam.fMinWorldPosX) / sInputParam.fFieldSize)
    sInputParam.uiCrossGroupCntOfWorld = sInputParam.uiCrossFieldCntOfWorld / sInputParam.uiCrossFieldCntOfGroup
    sInputParam.uiCrossSectorCntOfField = sqrt( CNtlNaviGroupOutDoorInfo.eSECTOR_MAX )
    sInputParam.fOverlapSize = pWorldOD.GetOverlapSize()

    fCrossGroupSize = sInputParam.uiCrossFieldCntOfGroup * sInputParam.fFieldSize

    while True:  # was: for(unsigned int z = 0; z < sInputParam.uiCrossGroupCntOfWorld; ++z)  TODO(snake): figure out what this loop does
        while True:  # was: for(unsigned int x = 0; x < sInputParam.uiCrossGroupCntOfWorld; ++x)  TODO(snake): figure out what this loop does
            sInputParam.fMinGroupPosX = sInputParam.fMinWorldPosX + x * fCrossGroupSize - sInputParam.fOverlapSize
            sInputParam.fMinGroupPosX = sInputParam.fMinGroupPosX < sInputParam.fMinWorldPosX ? sInputParam.fMinWorldPosX : sInputParam.fMinGroupPosX

            sInputParam.fMaxGroupPosX = sInputParam.fMinWorldPosX + (x+1) * fCrossGroupSize + sInputParam.fOverlapSize
            sInputParam.fMaxGroupPosX = sInputParam.fMaxGroupPosX > sInputParam.fMaxWorldPosX ? sInputParam.fMaxWorldPosX : sInputParam.fMaxGroupPosX

            sInputParam.fMinGroupPosZ = sInputParam.fMinWorldPosZ + z * fCrossGroupSize - sInputParam.fOverlapSize
            sInputParam.fMinGroupPosZ = sInputParam.fMinGroupPosZ < sInputParam.fMinWorldPosZ ? sInputParam.fMinWorldPosZ : sInputParam.fMinGroupPosZ

            sInputParam.fMaxGroupPosZ = sInputParam.fMinWorldPosZ + (z+1) * fCrossGroupSize + sInputParam.fOverlapSize
            sInputParam.fMaxGroupPosZ = sInputParam.fMaxGroupPosZ > sInputParam.fMaxWorldPosZ ? sInputParam.fMaxWorldPosZ : sInputParam.fMaxGroupPosZ

            sInputParam.uiMinXGroupID = ((sInputParam.fMinGroupPosX - sInputParam.fMinWorldPosX) / fCrossGroupSize)
            sInputParam.uiMaxXGroupID = ((sInputParam.fMaxGroupPosX - sInputParam.fMinWorldPosX - 0.5) / fCrossGroupSize)

            sInputParam.uiMinZGroupID = ((sInputParam.fMinGroupPosZ - sInputParam.fMinWorldPosZ) / fCrossGroupSize)
            sInputParam.uiMaxZGroupID = ((sInputParam.fMaxGroupPosZ - sInputParam.fMinWorldPosZ - 0.5) / fCrossGroupSize)

            sInputParam.uiGroupID = x + z * sInputParam.uiCrossGroupCntOfWorld

            it = std.find( list.begin(), list.end(), sInputParam.uiGroupID )
            if it == list.end():
                continue

            sInputParam.uiCrossVertexCntOfGroup = ((sInputParam.fMaxGroupPosX - sInputParam.fMinGroupPosX) / sInputParam.fTileSize + 1)
            sInputParam.uiVerticalVertexCntOfGroup = ((sInputParam.fMaxGroupPosZ - sInputParam.fMinGroupPosZ) / sInputParam.fTileSize + 1)

            AttachODGroupExporter( strExportPath.c_str(), m_pNaviResMng, m_pNaviDataMng, sInputParam )

    return True

def ExportODWorldProperty(self, pExportPath) -> "bool":
    # Build export path
    strExportPath = pExportPath
    AttachBackSlash( strExportPath )

    strExportPath += PE_PROPERTY_FOLDER

    # Create export path directory
    .CreateDirectory( strExportPath.c_str(), None )

    # Import world property
    pWorldOD = m_pNaviDataMng.GetLoadedWorld()

    float fMinPosX, fMinPosZ, fMaxPosX, fMaxPosZ
    pWorldOD.GetWorldMinPos( fMinPosX, fMinPosZ )
    pWorldOD.GetWorldMaxPos( fMaxPosX, fMaxPosZ )

    fFieldSize = pWorldOD.GetFieldSize()
    uiFieldCntOfWorld = ( (fMaxPosX - fMinPosX) / fFieldSize )

    while True:  # was: for(float fZ = fMinPosZ; fZ < fMaxPosZ; fZ += fFieldSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(float fX = fMinPosX; fX < fMaxPosX; fX += fFieldSize)  TODO(snake): figure out what this loop does
            uiFieldID = ( (fX - fMinPosX) / fFieldSize + (fZ - fMinPosZ) / fFieldSize * uiFieldCntOfWorld )

            pPropInfo = m_pNaviDataMng.Load_PropOutDoor( uiFieldID )

            if pPropInfo:
                if not pPropInfo.Export( strExportPath.c_str() ):
                    CNtlNaviLog.GetInstance().Log( "Exporting the property failed. [%s]", strExportPath.c_str() )

                m_pNaviDataMng.Unload_NaviInfo( (CNtlNaviInfo*&) pPropInfo )

    return True

def ExportODWorldProperty(self, pExportPath, list) -> "bool":
    # Build export path
    strExportPath = pExportPath
    AttachBackSlash( strExportPath )

    strExportPath += PE_PROPERTY_FOLDER

    # Create export path directory
    .CreateDirectory( strExportPath.c_str(), None )

    # Import world property
    pWorldOD = m_pNaviDataMng.GetLoadedWorld()

    float fMinPosX, fMinPosZ, fMaxPosX, fMaxPosZ
    pWorldOD.GetWorldMinPos( fMinPosX, fMinPosZ )
    pWorldOD.GetWorldMaxPos( fMaxPosX, fMaxPosZ )

    fFieldSize = pWorldOD.GetFieldSize()
    uiCrossFieldCntOfWorld = ( (fMaxPosX - fMinPosX) / fFieldSize )

    while True:  # was: for(float fZ = fMinPosZ; fZ < fMaxPosZ; fZ += fFieldSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(float fX = fMinPosX; fX < fMaxPosX; fX += fFieldSize)  TODO(snake): figure out what this loop does
            uiFieldID = (((fX - fMinPosX) / fFieldSize) + ((fZ - fMinPosZ) / fFieldSize) * uiCrossFieldCntOfWorld )

            # 그룹 당 Field 갯수 (행)
            uiCrossFieldCntOfGroup = pWorldOD.GetCrossFieldCntOfGroup()

            # 월드 당 그룹 갯수 (행)
            uiCrossGroupCntOfWorld = uiCrossFieldCntOfWorld / uiCrossFieldCntOfGroup

            # 그룹의 사이즈
            fCrossGroupSize = uiCrossFieldCntOfGroup * fFieldSize

            uiGroupID = (((fX - fMinPosX) / fCrossGroupSize) + ((fZ - fMinPosZ) / fCrossGroupSize) * uiCrossGroupCntOfWorld )

            it = std.find( list.begin(), list.end(), uiGroupID )
            if it == list.end():
                continue

            pPropInfo = m_pNaviDataMng.Load_PropOutDoor( uiFieldID )

            if pPropInfo:
                if not pPropInfo.Export( strExportPath.c_str() ):
                    CNtlNaviLog.GetInstance().Log( "Exporting the property failed. [%s]", strExportPath.c_str() )

                m_pNaviDataMng.Unload_NaviInfo( (CNtlNaviInfo*&) pPropInfo )

    return True

def ExportIDWorld(self, pExportPath) -> "bool":
    # Build export path
    strExportPath = pExportPath
    AttachBackSlash( strExportPath )

    strExportPath += PE_PATHENGINE_FOLDER

    # Create export path directory
    .CreateDirectory( strExportPath.c_str(), None )

    # Import world property
    pWorldID = m_pNaviDataMng.GetLoadedWorld()

    sInputParam: "CNtlNaviIDGroupExporter.sINPUT_PARAM" = None

    nAgencyCnt = pWorldID.GetAgencyCnt()
    for i in range(0, nAgencyCnt):
        sInputParam.vecdef_AgentList.push_back( pWorldID.GetAgency( i ) )

    AttachIDGroupExporter( strExportPath.c_str(), m_pNaviResMng, m_pNaviDataMng, sInputParam )

    return True

def ExportIDWorldProperty(self, pExportPath) -> "bool":
    # Build export path
    strExportPath = pExportPath
    AttachBackSlash( strExportPath )

    strExportPath += PE_PROPERTY_FOLDER

    # Create export path directory
    .CreateDirectory( strExportPath.c_str(), None )

    # Import world property
    pWorldID = m_pNaviDataMng.GetLoadedWorld()

    float fMinPosX, fMinPosZ, fMaxPosX, fMaxPosZ
    pWorldID.GetWorldMinPos( fMinPosX, fMinPosZ )
    pWorldID.GetWorldMaxPos( fMaxPosX, fMaxPosZ )

    fBlockSize = pWorldID.GetBlockSize()
    uiBlockCntOfWorld = ( (fMaxPosX - fMinPosX) / fBlockSize )

    while True:  # was: for(float fZ = fMinPosZ; fZ < fMaxPosZ; fZ += fBlockSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(float fX = fMinPosX; fX < fMaxPosX; fX += fBlockSize)  TODO(snake): figure out what this loop does
            uiBlockID = ( (fX - fMinPosX) / fBlockSize + (fZ - fMinPosZ) / fBlockSize * uiBlockCntOfWorld )

            pPropInfo = m_pNaviDataMng.Load_PropInDoor( uiBlockID )

            if pPropInfo:
                if not pPropInfo.Export( strExportPath.c_str() ):
                    CNtlNaviLog.GetInstance().Log( "Exporting the property failed. [%s]", strExportPath.c_str() )

                m_pNaviDataMng.Unload_NaviInfo( (CNtlNaviInfo*&) pPropInfo )

    return True

def AttachODGroupExporter(self, pExportPath, pNaviResMng, pNaviDataMng, sInputParam) -> None:
    pODGroupExporter = CNtlNaviODGroupExporter( pExportPath, pNaviResMng, pNaviDataMng, sInputParam )
    m_defODGroupExporterList.push_back( pODGroupExporter )

def ClearODGroupExporter(self) -> None:
    it = m_defODGroupExporterList.begin()
    while True:  # was: for(; it != m_defODGroupExporterList.end(); ++it)  TODO(snake): figure out what this loop does
        del *it
    m_defODGroupExporterList.clear()

def AttachIDGroupExporter(self, pExportPath, pNaviResMng, pNaviDataMng, sInputParam) -> None:
    pIDGroupExporter = CNtlNaviIDGroupExporter( pExportPath, pNaviResMng, pNaviDataMng, sInputParam )
    m_defIDGroupExporterList.push_back( pIDGroupExporter )

def ClearIDGroupExporter(self) -> None:
    it = m_defIDGroupExporterList.begin()
    while True:  # was: for(; it != m_defIDGroupExporterList.end(); ++it)  TODO(snake): figure out what this loop does
        del *it
    m_defIDGroupExporterList.clear()
