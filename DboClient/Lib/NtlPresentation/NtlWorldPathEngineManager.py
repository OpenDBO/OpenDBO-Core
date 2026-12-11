# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldPathEngineManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldPathEngineManager.cpp` (380 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlWorldPathEngineManager import *  # noqa: F403 (it is fine)

CNtlWorldPathEngineManager* CNtlWorldPathEngineManager.g_pNtlWorldPathEngineManager = None

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_iChunkSize(dGET_WORLD_PARAM()->WorldSectorTileSize)
    ,m_iChunkNum(dGET_WORLD_PARAM().WorldSectorTileNum)
,m_bPathEngineMode(False)
,m_bNeedUpdate(False)
,m_pIm3dVertices(None)
,m_iSLmtX(0)
,m_iELmtX(0)
,m_iSLmtZ(0)
,m_iELmtZ(0)
,m_RenderVerticesNum(0)

def __del__(self):
    if m_pIm3dVertices:
        NTL_ARRAY_DELETE(m_pIm3dVertices)

def CreateInstance(self) -> None:
    if not g_pNtlWorldPathEngineManager:
        g_pNtlWorldPathEngineManager = NTL_NEW CNtlWorldPathEngineManager

def DestroyInstance(self) -> None:
    NTL_DELETE(g_pNtlWorldPathEngineManager)

def LoadSwapFile(self, iSectorIdx, pPEData) -> "RwBool":
    if not m_bPathEngineMode:
        return False

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    if _chdir("swap") == -1:
        # create folders
        _mkdir("swap")
        _chdir("swap")

    if _chdir("pe") == -1:
        # create folders
        _mkdir("pe")
        _chdir("pe")

    pFile: "FILE" = None

    if .fopen_s(pFile, "header.pe", "rb"):
        DBO_TRACE(False, "file open failed. (" << "header.pe" << ")")
        ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return False

    iCunkSize: "RwInt32" = None
    fread(iCunkSize, len(RwInt32), 1, pFile)
    fclose(pFile)

    if iCunkSize != CNtlWorldPathEngineManager.GetInstance().GetChunkSize():
        DBO_TRACE(False, "CNtlWorldPathEngineManager::LoadSwapFile, chunk size error.")
        ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return False

    .sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.pe", iSectorIdx)

    if .fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return False

    iDataSize = (dGET_WORLD_PARAM().WorldSectorSize / CNtlWorldPathEngineManager.GetInstance().GetChunkSize())
    * (dGET_WORLD_PARAM().WorldSectorSize / CNtlWorldPathEngineManager.GetInstance().GetChunkSize())

    .fread(pPEData, len(RwReal) * iDataSize, 1, pFile)

    .fclose(pFile)
    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def SaveSwapFile(self, iSectorIdx, pPEData) -> "RwBool":
    if not m_bPathEngineMode:
        return False

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    if _chdir("swap") == -1:
        # create folders
        _mkdir("swap")
        _chdir("swap")

    if _chdir("pe") == -1:
        # create folders
        _mkdir("pe")
        _chdir("pe")

    pFile: "FILE" = None

    iCunkSize: "RwInt32" = None
    if .fopen_s(pFile, "header.pe", "rb"):
        if .fopen_s(pFile, "header.pe", "wb"):
            DBO_TRACE(False, "file open failed. (" << "header.pe" << ")")
            ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return False

        iCunkSize = CNtlWorldPathEngineManager.GetInstance().GetChunkSize()
        fwrite(iCunkSize, len(RwInt32), 1, pFile)
        fclose(pFile)
    else:
        fread(iCunkSize, len(RwInt32), 1, pFile)
        fclose(pFile)

        if iCunkSize != CNtlWorldPathEngineManager.GetInstance().GetChunkSize():
            DBO_TRACE(False, "CNtlWorldPathEngineManager::SaveSwapFile, chunk size error.")
            ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return False

    .sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.pe", iSectorIdx)

    if .fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return False

    iDataSize = (dGET_WORLD_PARAM().WorldSectorSize / CNtlWorldPathEngineManager.GetInstance().GetChunkSize())
    * (dGET_WORLD_PARAM().WorldSectorSize / CNtlWorldPathEngineManager.GetInstance().GetChunkSize())

    .fwrite(pPEData, len(RwReal) * iDataSize, 1, pFile)

    .fclose(pFile)
    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def GetHeight(self, vPos) -> "RwReal":
    fHeight: "RwReal" = None
    pFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()

    fHeight = GetPathEngineData(vPos)

    if fHeight == RwRealMAXVAL:
        fHeight = pFMgr.GetWorldSectorHeight(vPos)
    if fHeight == -999.0:
        return RwRealMAXVAL
    return fHeight

def GetPathEngineData(self, vPos) -> "RwReal":
    pFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    iSectorIdx = pFMgr.GetSectorIdx(vPos)

    if iSectorIdx == -1:
        NTL_RETURN(-999.0)

    vPosS: "RwV3d" = None
    vPosS.x = pFMgr.m_pSectors[iSectorIdx].DatumPoint.x - (dGET_WORLD_PARAM().WorldSectorSize / 2)
    vPosS.y = pFMgr.m_pSectors[iSectorIdx].DatumPoint.y
    vPosS.z = pFMgr.m_pSectors[iSectorIdx].DatumPoint.z - (dGET_WORLD_PARAM().WorldSectorSize / 2)

    iMoveCntX = RwInt32(abs(vPos.x - vPosS.x)) / m_iChunkSize
    iMoveCntZ = RwInt32(abs(vPos.z - vPosS.z)) / m_iChunkSize
    iDataPos = iMoveCntX + (iMoveCntZ * m_iChunkNum)

    if not pFMgr.m_pSectors[iSectorIdx].m_pNtlWorldPathEngineData:
        return RwRealMAXVAL
    return pFMgr.m_pSectors[iSectorIdx].m_pNtlWorldPathEngineData[iDataPos]

def SetPathEngineData(self, vPos, fHeight) -> None:
    pFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    iSectorIdx = pFMgr.GetSectorIdx(vPos)

    if iSectorIdx == -1:
        return

    vPosS: "RwV3d" = None
    vPosS.x = pFMgr.m_pSectors[iSectorIdx].DatumPoint.x - (dGET_WORLD_PARAM().WorldSectorSize / 2)
    vPosS.y = pFMgr.m_pSectors[iSectorIdx].DatumPoint.y
    vPosS.z = pFMgr.m_pSectors[iSectorIdx].DatumPoint.z - (dGET_WORLD_PARAM().WorldSectorSize / 2)

    iMoveCntX = RwInt32(abs(vPos.x - vPosS.x)) / m_iChunkSize
    iMoveCntZ = RwInt32(abs(vPos.z - vPosS.z)) / m_iChunkSize
    iDataPos = iMoveCntX + (iMoveCntZ * m_iChunkNum)

    pFMgr.m_pSectors[iSectorIdx].m_pNtlWorldPathEngineData[iDataPos] = fHeight

    m_bNeedUpdate = True

def SetChunkSize(self, iChunkSize) -> None:
    m_iChunkSize = iChunkSize
    m_iChunkNum = dGET_WORLD_PARAM().WorldSectorSize / m_iChunkSize

    NumFieldTile = dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldSectorSize / m_iChunkSize
    NumRenderField = 9

    m_pIm3dVertices = NTL_NEW RwIm3DVertex [NumFieldTile * NumFieldTile * NumRenderField * 6]

def RenderLmt(self, iSLmtX, iELmtX, iSLmtZ, iELmtZ) -> None:
    if iSLmtX < iELmtX:
        m_iSLmtX = iSLmtX
        m_iELmtX = iELmtX
    else:
        m_iSLmtX = iELmtX
        m_iELmtX = iSLmtX

    if iSLmtZ < iELmtZ:
        m_iSLmtZ = iSLmtZ
        m_iELmtZ = iELmtZ
    else:
        m_iSLmtZ = iELmtZ
        m_iELmtZ = iSLmtZ

    m_bNeedUpdate = True

def Render(self) -> None:
    if m_pIm3dVertices == None:
        return

    if m_bNeedUpdate:
        i = 0
        RwV3d PosRB, PosLT, PosLB, PosRT
        for z in range(m_iSLmtZ, m_iELmtZ):
            for x in range(m_iSLmtX, m_iELmtX):
                PosRB.x = RwReal(x * m_iChunkSize - dGET_WORLD_PARAM().WorldSizeHalf)
                PosRB.z = RwReal(z * m_iChunkSize - dGET_WORLD_PARAM().WorldSizeHalf)
                PosRB.y = CNtlWorldPathEngineManager.GetInstance().GetPathEngineData(PosRB)

                if PosRB.y == RwRealMAXVAL:
                    continue
                PosLT.x = PosRB.x + m_iChunkSize
                PosLT.z = PosRB.z + m_iChunkSize
                PosLT.y = PosRB.y
                PosLB.x = PosRB.x + m_iChunkSize
                PosLB.z = PosRB.z
                PosLB.y = PosRB.y
                PosRT.x = PosRB.x
                PosRT.z = PosRB.z + m_iChunkSize
                PosRT.y = PosRB.y

                # 0  2
                # 1  3
                RwIm3DVertexSetU(m_pIm3dVertices[i * 6 + 0], 0.0)
                RwIm3DVertexSetV(m_pIm3dVertices[i * 6 + 0], 0.0)
                RwIm3DVertexSetU(m_pIm3dVertices[i * 6 + 1], 0.0)
                RwIm3DVertexSetV(m_pIm3dVertices[i * 6 + 1], 1.0)
                RwIm3DVertexSetU(m_pIm3dVertices[i * 6 + 2], 1.0)
                RwIm3DVertexSetV(m_pIm3dVertices[i * 6 + 2], 0.0)
                RwIm3DVertexSetRGBA(m_pIm3dVertices[i * 6 + 0], 255, 255, 255, 128)
                RwIm3DVertexSetRGBA(m_pIm3dVertices[i * 6 + 1], 255, 255, 255, 128)
                RwIm3DVertexSetRGBA(m_pIm3dVertices[i * 6 + 2], 255, 255, 255, 128)
                RwIm3DVertexSetPos(m_pIm3dVertices[i * 6 + 0], PosLT.x, PosLT.y, PosLT.z)
                RwIm3DVertexSetPos(m_pIm3dVertices[i * 6 + 1], PosLB.x, PosLB.y, PosLB.z)
                RwIm3DVertexSetPos(m_pIm3dVertices[i * 6 + 2], PosRT.x, PosRT.y, PosRT.z)

                RwIm3DVertexSetU(m_pIm3dVertices[i * 6 + 3], 1.0)
                RwIm3DVertexSetV(m_pIm3dVertices[i * 6 + 3], 1.0)
                RwIm3DVertexSetU(m_pIm3dVertices[i * 6 + 4], 1.0)
                RwIm3DVertexSetV(m_pIm3dVertices[i * 6 + 4], 0.0)
                RwIm3DVertexSetU(m_pIm3dVertices[i * 6 + 5], 0.0)
                RwIm3DVertexSetV(m_pIm3dVertices[i * 6 + 5], 1.0)

                RwIm3DVertexSetRGBA(m_pIm3dVertices[i * 6 + 3], 255, 255, 255, 255)
                RwIm3DVertexSetRGBA(m_pIm3dVertices[i * 6 + 4], 255, 255, 255, 255)
                RwIm3DVertexSetRGBA(m_pIm3dVertices[i * 6 + 5], 255, 255, 255, 255)
                RwIm3DVertexSetPos(m_pIm3dVertices[i * 6 + 3], PosRB.x, PosRB.y, PosRB.z)
                RwIm3DVertexSetPos(m_pIm3dVertices[i * 6 + 4], PosRT.x, PosRT.y, PosRT.z)
                RwIm3DVertexSetPos(m_pIm3dVertices[i * 6 + 5], PosLB.x, PosLB.y, PosLB.z)

                i += 1
        m_RenderVerticesNum = i * 6
        m_bNeedUpdate = False

    iNum = m_RenderVerticesNum
    pIm3dVertices = m_pIm3dVertices

    BeginFogState(False)

    while iNum > 0:
        if iNum > 65535:
            if RwIm3DTransform(pIm3dVertices, 65535, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
                RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                RwIm3DEnd()
            pIm3dVertices += 65535
            iNum -= 65535
        else:
            if RwIm3DTransform(pIm3dVertices, iNum, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
                RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                RwIm3DEnd()
            pIm3dVertices += iNum
            iNum -= iNum

    EndFogState()
