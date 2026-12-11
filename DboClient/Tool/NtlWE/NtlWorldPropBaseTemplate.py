# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldPropBaseTemplate.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldPropBaseTemplate.cpp` (299 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlWorldPropBaseTemplate import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from ProgressWnd import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetHexCode(self, _Idx) -> "DWORD":
    match _Idx:
        case 0:
            return 0x00000001
        case 1:
            return 0x00000002
        case 2:
            return 0x00000004
        case 3:
            return 0x00000008
        case 4:
            return 0x00000010
        case 5:
            return 0x00000020
        case 6:
            return 0x00000040
        case 7:
            return 0x00000080
        case 8:
            return 0x00000100
        case 9:
            return 0x00000200
        case 10:
            return 0x00000400
        case 11:
            return 0x00000800
        case 12:
            return 0x00001000
        case 13:
            return 0x00002000
        case 14:
            return 0x00004000
        case 15:
            return 0x00008000

    return 0x00000000

def GetPropImageDat(self, _PosCur, _RGBA, _eIT, _Idx, pFile) -> "VOID":
    pFMgr = dGETMGR()
    pFields = CNtlWorldField(pFMgr.GetFields())
    IdxField: "RwInt32" = None

    IdxField = pFMgr.GetFieldIdx(_PosCur)

    if IdxField == -1:
        return

    SPos = pFields[IdxField].GetSPos()

    DWord: "DWORD" = None
    XMoveCnt = RwInt32(abs(_PosCur.x - SPos.x)) / dGET_WORLD_PARAM().WorldSectorTileSize
    ZMoveCnt = RwInt32(abs(_PosCur.z - SPos.z)) / dGET_WORLD_PARAM().WorldSectorTileSize
    PosFileSize = (XMoveCnt * len(DWORD)) + (ZMoveCnt * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * len(DWORD))

    match _eIT:
        case eIT_NMAP_PROP:
            fseek(pFile, 0, SEEK_SET)
            fseek(pFile, 64 + PosFileSize, SEEK_CUR)
            fread(DWord, len(DWORD), 1, pFile)

            if DWord & GetHexCode(_Idx):
                _RGBA.alpha = 255
                _RGBA.red = 255
                _RGBA.green = 255
                _RGBA.blue = 255
            else:
                _RGBA.alpha = 255
                _RGBA.red = 0
                _RGBA.green = 0
                _RGBA.blue = 0
        break

        case eIT_SMAP_PROP:
            pass  # TODO(snake): port the rest of this
        break

        case eIT_BGM_PROP:
            pass  # TODO(snake): port the rest of this
        break

def SetPropImageDat(self, _PosCur, _RGBA, _eIT, _Idx, pFile) -> "VOID":
    pFMgr = dGETMGR()
    pFields = CNtlWorldField(pFMgr.GetFields())
    IdxField: "RwInt32" = None

    IdxField = pFMgr.GetFieldIdx(_PosCur)

    if IdxField == -1:
        return

    SPos = pFields[IdxField].GetSPos()

    DWord: "DWORD" = None
    XMoveCnt = RwInt32(abs(_PosCur.x - SPos.x)) / dGET_WORLD_PARAM().WorldSectorTileSize
    ZMoveCnt = RwInt32(abs(_PosCur.z - SPos.z)) / dGET_WORLD_PARAM().WorldSectorTileSize
    PosFileSize = (XMoveCnt * len(DWORD)) + (ZMoveCnt * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * len(DWORD))

    match _eIT:
        case eIT_NMAP_PROP:
            fseek(pFile, 0, SEEK_SET)
            fseek(pFile, 64 + PosFileSize, SEEK_CUR)
            fread(DWord, len(DWORD), 1, pFile)

            if not _RGBA.red and not _RGBA.green and not _RGBA.blue:
                DWord &= ~GetHexCode(_Idx)
            else:
                DWord |= GetHexCode(_Idx)

            fseek(pFile, 0, SEEK_SET)
            fseek(pFile, 64 + PosFileSize, SEEK_CUR)
            fwrite(DWord, len(DWORD), 1, pFile)
        break

        case eIT_SMAP_PROP:
            pass  # TODO(snake): port the rest of this
        break

        case eIT_BGM_PROP:
            pass  # TODO(snake): port the rest of this
        break

def SetARGB(self, _pImg, x, y, RGBA) -> "VOID":
    RwImgW = RwImageGetWidth(_pImg)
    RwImgH = RwImageGetHeight(_pImg)

    NTL_ASSERTE((x < RwImgW) and (x >= 0))
    NTL_ASSERTE((y < RwImgH) and (y >= 0))

    pDest: "DWORD" = None
    pBits = RwImageGetPixels(_pImg)

    pDest = pBits + (RwImgW * y) + x
    (*pDest) = (RGBA.alpha << 24) | (RGBA.blue << 16) | (RGBA.green << 8) | (RGBA.red << 0)

def GetARGB(self, _pImg, x, y, RGBA) -> "VOID":
    RwImgW = RwImageGetWidth(_pImg)
    RwImgH = RwImageGetHeight(_pImg)

    NTL_ASSERTE((x < RwImgW) and (x >= 0))
    NTL_ASSERTE((y < RwImgH) and (y >= 0))

    # Pixel format for RwImage:
    # Red		: bits 00 - 07
    # Green	: bits 08 - 15
    # Blue		: bits 16 - 23
    # Alpha	: bits 24 - 31

    pDest: "DWORD" = None
    Texel: "DWORD" = None
    pBits = RwImageGetPixels(_pImg)

    pDest = pBits + (RwImgW * y) + x
    Texel = (*pDest)
    RGBA.alpha = ((Texel & 0xff000000) >> 24)
    RGBA.blue = ((Texel & 0x00ff0000) >> 16)
    RGBA.green = ((Texel & 0x0000ff00) >> 8)
    RGBA.red = ((Texel & 0x000000ff) >> 0)

def SetPropImage(self, _pImg, _IdxData, _eIT) -> "VOID":
    NTL_FUNCTION("CNtlWorldPropBaseTemplate::SetPropImage")


    pFMgr = dGETMGR()
    pFields = CNtlWorldField(pFMgr.GetFields())

    match _eIT:
        case eIT_NMAP_PROP:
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
            CProgressWnd WndProgress(AfxGetMainWnd(), "Save normal map tile property.")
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
                                GetARGB(_pImg, IdxXTexel, IdxZTexel, RGBA)

                                SetPropImageDat(PosCur, RGBA, eIT_NMAP_PROP, _IdxData, pFile)

                        fclose(pFile)
                        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

                    WndProgress.StepIt()
                    WndProgress.PeekAndPump()

            WndProgress.SetText("Done.")
        break

        case eIT_SMAP_PROP:
            pass  # TODO(snake): port the rest of this

        break

        case eIT_BGM_PROP:
            pass  # TODO(snake): port the rest of this

        break


    NTL_RETURNVOID()
