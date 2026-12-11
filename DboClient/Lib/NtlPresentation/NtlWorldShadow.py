# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldShadow.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldShadow.cpp` (180 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlWorldShadow import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_pTexShadow = None
    m_rgbaShadow.alpha = 255
    m_rgbaShadow.red = 128
    m_rgbaShadow.green = 128
    m_rgbaShadow.blue = 128

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)

    m_pNtlWorldShadowParam4Doodads = None

    # #endif

def __del__(self):
    if m_pTexShadow:
        RwTextureDestroy(m_pTexShadow)
        m_pTexShadow = None

    # #ifdef dNTL_WORLD_TOOL_MODE

    NTL_DELETE(m_pNtlWorldShadowParam4Doodads)

    # #endif

def Create(self, _NtlWorldDir) -> "RwBool":
    RwMatrixRotate(m_matLight, XAxis, 50.0, rwCOMBINEREPLACE)
    RwMatrixRotate(m_matLight, YAxis, -45.0 * _NtlWorldDir, rwCOMBINEPOSTCONCAT)
    RwMatrixUpdate(m_matLight)

    return True

def Delete(self) -> "RwBool":
    if m_pTexShadow:
        RwTextureDestroy(m_pTexShadow)
        m_pTexShadow = None

    return True

def Update(self) -> None:
    if not m_pTexShadow:
        return

    MatFixedCam: "RwMatrix" = None
    MatInvLight: "RwMatrix" = None
    Scaling: "RwV3d" = None
    Translation: "RwV3d" = None

    RwMatrixCopy(MatFixedCam, RwFrameGetLTM(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
    MatFixedCam.right.x = -MatFixedCam.right.x
    MatFixedCam.right.y = -MatFixedCam.right.y
    MatFixedCam.right.z = -MatFixedCam.right.z

    RwMatrixInvert(MatInvLight, m_matLight)

    Scaling.x = Scaling.y = -0.5 / m_CamViewWindowX
    Scaling.z = 1.0 / (m_CamViewWindowX + m_CamViewWindowX)
    RwMatrixScale(MatInvLight, Scaling, rwCOMBINEPOSTCONCAT)

    Translation.x = Translation.y = 0.5
    Translation.z = 0.0
    RwMatrixTranslate(MatInvLight, Translation, rwCOMBINEPOSTCONCAT)

    RwMatrixMultiply(m_matTex, MatFixedCam, MatInvLight)

    ((D3DMATRIX*)&m_matTex)._14 = 0.0
    ((D3DMATRIX*)&m_matTex)._24 = 0.0
    ((D3DMATRIX*)&m_matTex)._34 = 0.0
    ((D3DMATRIX*)&m_matTex)._44 = 1.0

# #ifdef dNTL_WORLD_TOOL_MODE

def SaveSwapFile(self, _SectorIdx) -> None:
    ._chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    ._chdir("swap")
    .sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.sdw", _SectorIdx)

    pFile: "FILE" = None
    if .fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return

    .fwrite(m_NtlWorldShadowParam, len(sNTL_WORLD_SHADOW_PARAM), 1, pFile)

    # doodad shadow
    DoodadPSMapExist = False
    if m_pNtlWorldShadowParam4Doodads:
        DoodadPSMapExist = True
        .fwrite(DoodadPSMapExist, len(RwBool), 1, pFile)
        .fwrite(m_pNtlWorldShadowParam4Doodads, len(sNTL_WORLD_SHADOW_PARAM), 1, pFile)
    else:
        DoodadPSMapExist = False
        .fwrite(DoodadPSMapExist, len(RwBool), 1, pFile)

    .fclose(pFile)
    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def LoadSwapFile(self, _SectorIdx) -> None:
    ._chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    ._chdir("swap")
    .sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.sdw", _SectorIdx)

    pFile: "FILE" = None
    if .fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return

    .fread(m_NtlWorldShadowParam, len(sNTL_WORLD_SHADOW_PARAM), 1, pFile)

    # doodad shadow
    DoodadPSMapExist = False
    .fread(DoodadPSMapExist, len(RwBool), 1, pFile)

    if DoodadPSMapExist:
        m_pNtlWorldShadowParam4Doodads = NTL_NEW sNTL_WORLD_SHADOW_PARAM
        .fread(m_pNtlWorldShadowParam4Doodads, len(sNTL_WORLD_SHADOW_PARAM), 1, pFile)

    .fclose(pFile)
    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def UpdateSParam(self, _NtlWorldShadowParam) -> None:
    m_rgbaShadow = m_NtlWorldShadowParam._RGBA
    .CopyMemory(m_NtlWorldShadowParam, _NtlWorldShadowParam, len(sNTL_WORLD_SHADOW_PARAM))

def UpdateSParam4Doodads(self, _NtlWorldShadowParam) -> None:
    if not m_pNtlWorldShadowParam4Doodads:
        m_pNtlWorldShadowParam4Doodads = NTL_NEW sNTL_WORLD_SHADOW_PARAM

    .CopyMemory(m_pNtlWorldShadowParam4Doodads, _NtlWorldShadowParam, len(sNTL_WORLD_SHADOW_PARAM))

# #endif

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
