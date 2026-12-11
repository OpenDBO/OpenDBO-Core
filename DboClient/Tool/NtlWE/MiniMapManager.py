# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/MiniMapManager.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/MiniMapManager.cpp` (160 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from MiniMapManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from ntlplapi import *  # noqa: F403 (it is fine)
from NtlWeControlUi import *  # noqa: F403 (it is fine)
from SpawnManager import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)

def __init__(self):
    m_MMProp = None
    m_TexSize = 512
    m_CreateAll = True
    m_IsCreating = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, FieldIdx) -> "RwBool":
    m_IsCreating = True

    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()
    pFields = CNtlWorldField(pFieldMgr.GetFields())
    MPos = pFields[FieldIdx].GetSPos()

    # move to new field area and update(camera, app.)
    MPos.x += dGET_WORLD_PARAM().WorldSectorSize
    MPos.z += dGET_WORLD_PARAM().WorldSectorSize
    MPos.y = (*RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))).y

    pFieldMgr.SetAnotherField(True)
    ((AfxGetApp())).m_NtlWEApplication.GetNtlPLWorldEntity().SetPortalPosition(MPos)
    CNtlWeControlUi.GetInstance().Update()
    ((AfxGetApp())).m_NtlWEApplication.OnIdle()

    # create minimap the camera will see


    pMiniMapRaster = RwRasterCreate(CMiniMapManager.GetInstance().GetTexSize(), CMiniMapManager.GetInstance().GetTexSize(), 32, rwRASTERTYPECAMERATEXTURE)
    pMiniMapRasterZ = RwRasterCreate(CMiniMapManager.GetInstance().GetTexSize(), CMiniMapManager.GetInstance().GetTexSize(), 32, rwRASTERTYPEZBUFFER)
    pSrcRaster = RwCameraGetRaster(CNtlPLGlobal.m_RwCamera)
    pSrcRasterZ = RwCameraGetZRaster(CNtlPLGlobal.m_RwCamera)

    RwCameraSetRaster(CNtlPLGlobal.m_RwCamera, pMiniMapRaster)
    RwCameraSetZRaster(CNtlPLGlobal.m_RwCamera, pMiniMapRasterZ)

    SaveMinimap(FieldIdx, NTL_PLEFLAG_MINIMAP_LAYER_TWO)
    SaveMinimap(FieldIdx, NTL_PLEFLAG_MINIMAP_LAYER_ONE)

    RwCameraSetRaster(CNtlPLGlobal.m_RwCamera, pSrcRaster)
    RwCameraSetZRaster(CNtlPLGlobal.m_RwCamera, pSrcRasterZ)
    RwRasterDestroy(pMiniMapRaster)
    RwRasterDestroy(pMiniMapRasterZ)

    m_IsCreating = False

    return True

def SaveMinimap(self, FieldIdx, uiLayer) -> None:
    if uiLayer == NTL_PLEFLAG_MINIMAP_LAYER_NONE:
        return
    elif uiLayer == NTL_PLEFLAG_MINIMAP_LAYER_TWO:
        # Effect 및 Object 중에 LAYER_TWO로 설정되어 있는 것이 있는가 확인한다.
        # 다른 Entity들은 기본적으로 TWO를 설정할 수 없다.
        pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
        pSectors = pMgr.m_pSectors

        IsIn = False
        vPosS = CNtlWorldField(pMgr.GetFields())[FieldIdx].GetSPos()
        vPosE: "RwV3d" = None

        vPosE.x = vPosS.x + dGET_WORLD_PARAM().WorldFieldSize + dGET_WORLD_PARAM().WorldSectorSize
        vPosE.z = vPosS.z + dGET_WORLD_PARAM().WorldFieldSize + dGET_WORLD_PARAM().WorldSectorSize

        vPosS.x = vPosS.x - dGET_WORLD_PARAM().WorldSectorSize
        vPosS.z = vPosS.z - dGET_WORLD_PARAM().WorldSectorSize

        while True:  # was: for(RwReal z = vPosS.z; z < vPosE.z; z += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            while True:  # was: for(RwReal x = vPosS.x; x < vPosE.x; x += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
                vPos: "RwV3d" = None
                vPos.x = x
                vPos.z = z

                iSectorIdx = pMgr.GetSectorIdx(vPos)
                if iSectorIdx != -1:
                    pSector = &pSectors[iSectorIdx]

                    for i in range(0, pSector.m_vecNtlPLEntityOrnament.size()):
                        if pSector.m_vecNtlPLEntityOrnament.at(i).GetMinimapLayer() & NTL_PLEFLAG_MINIMAP_LAYER_TWO:
                            IsIn |= True
                            raise GotoError('LAYER_TWO_CHECK')  # python does not do goto. we are sorry.
                    for i in range(0, pSector.m_vecNtlPLEntityEffect.size()):
                        if pSector.m_vecNtlPLEntityEffect.at(i).GetMinimapLayer() & NTL_PLEFLAG_MINIMAP_LAYER_TWO:
                            IsIn |= True
                            raise GotoError('LAYER_TWO_CHECK')  # python does not do goto. we are sorry.

        LAYER_TWO_CHECK:
            pass  # TODO(snake): port the rest of this
        if IsIn == False:
            return

    CNtlPLGlobal.m_uiMinimapLayer = uiLayer

    rgbaBackgroundColor = [ 0, 0, 0, 0 ]
    if RwCameraClear(CNtlPLGlobal.m_RwCamera, rgbaBackgroundColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):
        if RwCameraBeginUpdate(CNtlPLGlobal.m_RwCamera):
            if ((AfxGetApp())).m_NtlWEApplication.m_pVisualManager:
                ((AfxGetApp())).m_NtlWEApplication.m_pVisualManager.Render()
                ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().Render()

                GetSpawnInstance().RenderMMProp(GetMMProp(), FieldIdx)

            RwCameraEndUpdate(RwCameraGetCurrentCamera())

    acFilename = [None] * 256  # was RwChar[256]
    match uiLayer:
        case NTL_PLEFLAG_MINIMAP_LAYER_ONE:
            sprintf_s(acFilename, 256, "Tool\\SABER\\Texture\\Mini Map\\%.4d.bmp", FieldIdx)
        break
        case NTL_PLEFLAG_MINIMAP_LAYER_TWO:
            sprintf_s(acFilename, 256, "Tool\\SABER\\Texture\\Mini Map\\%.4d_S.bmp", FieldIdx)
        break

    API_PL_RasterSaveImage(RwCameraGetRaster(CNtlPLGlobal.m_RwCamera), acFilename)

    CNtlPLGlobal.m_uiMinimapLayer = NTL_PLEFLAG_MINIMAP_LAYER_NONE
