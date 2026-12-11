# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldPropNMapController.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldPropNMapController.cpp` (190 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWorldPropNMapController import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from ProgressWnd import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def AppendPropDat(self, PosTile, _PropDat) -> "VOID":
    pFMgr = dGETMGR()
    pFields = CNtlWorldField(pFMgr.GetFields())
    IdxField: "RwInt32" = None

    IdxField = pFMgr.GetFieldIdx(PosTile)
    if IdxField == -1:
        DBO_TRACE(False, "CNtlWorldPropNMapController::AppendPropDat, invalid field index.")
        return

    SPos = pFields[IdxField].GetSPos()
    XMoveCnt = RwInt32(abs(PosTile.x - SPos.x)) / dGET_WORLD_PARAM().WorldSectorTileSize
    ZMoveCnt = RwInt32(abs(PosTile.z - SPos.z)) / dGET_WORLD_PARAM().WorldSectorTileSize
    PosBitFlag = XMoveCnt + (ZMoveCnt * (dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldFieldSectorNum))

    pFields[IdxField].GetProp()._pBitProp[PosBitFlag] |= _PropDat

def DeletePropDat(self, PosTile, _PropDat) -> "VOID":
    pFMgr = dGETMGR()
    pFields = CNtlWorldField(pFMgr.GetFields())
    IdxField: "RwInt32" = None

    IdxField = pFMgr.GetFieldIdx(PosTile)
    if IdxField == -1:
        DBO_TRACE(False, "CNtlWorldPropNMapController::DeletePropDat, invalid field index.")
        return

    SPos = pFields[IdxField].GetSPos()
    XMoveCnt = RwInt32(abs(PosTile.x - SPos.x)) / dGET_WORLD_PARAM().WorldSectorTileSize
    ZMoveCnt = RwInt32(abs(PosTile.z - SPos.z)) / dGET_WORLD_PARAM().WorldSectorTileSize
    PosBitFlag = XMoveCnt + (ZMoveCnt * (dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldFieldSectorNum))

    pFields[IdxField].GetProp()._pBitProp[PosBitFlag] &= ~_PropDat

def SavePropImage(self, Width, Height, Depth, IdxProp, pIdxName) -> "VOID":
    NTL_FUNCTION("CNtlWorldPropNMapController::SavePropImage")

    # create images
    pImage = RwImageCreate(Width, Height, Depth)
    if not pImage:
        DBO_TRACE(False, "CNtlWorldPropNMapController::SavePropImage, image create failed.")
        NTL_RETURNVOID()

    #RwImageSetStride(pImage, 4);
    RwImageAllocatePixels(pImage)

    # update images
    PosCur: "RwV3d" = None
    LenHalfTile = dGET_WORLD_PARAM().WorldSectorTileSize / 2
    LenWorld = dGET_WORLD_PARAM().WorldSize
    NumWorldTile = dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldSectorTileNum
    NumWorldField = dGET_WORLD_PARAM().WorldFieldNum
    NumTile4Field = dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldSectorTileNum
    RGBA: "RwRGBA" = None
    Text = [None] * 40  # was RwChar[40]
    IdxXTexel: "RwInt32" = None
    IdxZTexel: "RwInt32" = None
    NumTotTileNumPerField = NumTile4Field * NumTile4Field
    PosFieldStart: "RwV3d" = None
    IdxField: "RwInt32" = None

    # init progress
    pFMgr = dGETMGR()
    pFields = CNtlWorldField(pFMgr.GetFields())

    CProgressWnd WndProgress(AfxGetMainWnd(), "Export normal map tile property.")
    WndProgress.GoModal()
    WndProgress.SetRange(0, NumWorldField * NumWorldField)

    for i in range(0, NumWorldField):
        for j in range(0, NumWorldField):
            IdxField = j + i * NumWorldField
            PosFieldStart = pFields[IdxField].GetSPos()

            # report current status
            .sprintf_s(Text, 40, "%d / %d fields is now saving.", IdxField, NumWorldField * NumWorldField)
            WndProgress.SetText(Text)

            # find world field property file
            _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
            _chdir("fields")

            sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", IdxField)
            _chdir(dGET_WORLD_PARAM().WorldChar64Buf)

            pFile = None
            sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfpf%d", IdxField)
            if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb+") != 0:
                DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
                _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
                return
            else:
                for ii in range(0, NumTile4Field):
                    for jj in range(0, NumTile4Field):
                        PosCur.x = PosFieldStart.x + jj * dGET_WORLD_PARAM().WorldSectorTileSize
                        PosCur.z = PosFieldStart.z + ii * dGET_WORLD_PARAM().WorldSectorTileSize
                        IdxXTexel = (PosCur.x + dGET_WORLD_PARAM().WorldSizeHalf) / dGET_WORLD_PARAM().WorldSectorTileSize
                        IdxZTexel = (PosCur.z + dGET_WORLD_PARAM().WorldSizeHalf) / dGET_WORLD_PARAM().WorldSectorTileSize
                        IdxXTexel = (NumWorldTile - 1) - IdxXTexel
                        IdxZTexel = (NumWorldTile - 1) - IdxZTexel

                        GetPropImageDat(PosCur, RGBA, eIT_NMAP_PROP, IdxProp, pFile)

                        SetARGB(pImage, IdxXTexel, IdxZTexel, RGBA)

                fclose(pFile)
                _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

            WndProgress.StepIt()
            WndProgress.PeekAndPump()

    Dir = [ 0, ]
    Path = [ 0, ]
    GetCurrentDirectory(NTL_MAX_DIR_PATH, Dir)

    # save images
    strcpy_s(Path, "tool\\Saber\\Texture\\NP texture\\")
    strcat_s(Path, pIdxName)

    WndProgress.SetText("finalizing images.")
    RwImageWrite(pImage, Path)

    WndProgress.SetText("Done.")
    RwImageDestroy(pImage)

    SetCurrentDirectory(Dir)

    NTL_RETURNVOID()

def LoadPropImage(self, pFileName, IdxProp) -> "VOID":
    NTL_FUNCTION("CNtlWorldPropNMapController::LoadPropImage")

    RwImageSetPath("tool/SABER/Texture/NP texture/")

    pImg = RwImageRead(pFileName)
    if not pImg:
        DBO_TRACE(False, "CNtlWorldPropNMapController::LoadPropImage, image read faield.")
        NTL_RETURNVOID()

    SetPropImage(pImg, IdxProp, eIT_NMAP_PROP)

    RwImageDestroy(pImg)

    NTL_RETURNVOID()
