# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldSLManger.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldSLManger.cpp` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from ntlworldslmanger import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)


g_NtlWorldSLMangager: "CNtlWorldSLManger" = None


def __init__(self):
    NtlWorldSL: "sNTL_WORLD_SL" = None
    NtlWorldSL.m_Softness = 10.0
    NtlWorldSL.m_Brightness[0] = 0.1
    NtlWorldSL.m_Brightness[1] = 1.0
    NtlWorldSL.m_Dir = 3
    NtlWorldSL._Clr.alpha = 1.0
    NtlWorldSL._Clr.red = 0.0
    NtlWorldSL._Clr.green = 0.0
    NtlWorldSL._Clr.blue = 0.0
    SetAttr(NtlWorldSL)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetHeightValueFromFile(self, PosX, PosZ, pFile) -> "float":
    Value = [None] * 3  # was RwUInt8[3]
    NPosX = RwInt32(PosX)
    NPosZ = RwInt32(PosZ)
    XBasedOn0 = NPosX + dGET_WORLD_PARAM().WorldSizeHalf
    ZBasedOn0 = NPosZ + dGET_WORLD_PARAM().WorldSizeHalf
    WidthNum = dGET_WORLD_PARAM().WorldHeightfieldNum - XBasedOn0 / dGET_WORLD_PARAM().WorldSectorTileSize
    DepthNum = dGET_WORLD_PARAM().WorldHeightfieldNum - ZBasedOn0 / dGET_WORLD_PARAM().WorldSectorTileSize
    fseek(pFile, (len(RwUInt8) * 3) * (WidthNum + DepthNum * (dGET_WORLD_PARAM().WorldHeightfieldNum + 1)), SEEK_SET)
    fread(Value, len(RwUInt8), 3, pFile)

    return (Value[0] + Value[1] + Value[2]) / 3.0 - 128.0

def SetAttr(self, NtlWorldSL) -> None:
    m_Attr = NtlWorldSL

def SetVert(self, FResult, pVertPaintMap, pVertShadowMap, PosX, PosZ, pFile) -> "bool":
    if not pFile:
        return False

    if (PosX < dGET_WORLD_PARAM().WorldValueMin and PosX > dGET_WORLD_PARAM().WorldValueMax) or (PosZ < dGET_WORLD_PARAM().WorldValueMin and PosZ > dGET_WORLD_PARAM().WorldValueMax):
        return False

    float LightPos0, LightPos1, Result
    TileSize = dGET_WORLD_PARAM().WorldSectorTileSize

    #
    # 3---2---1
    # |       |
    # 4  cur  0
    # |       |
    # 5---6---7
    #

    if m_Attr.m_Dir == 0:
        LightPos0 = GetHeightValueFromFile(PosX - TileSize, PosZ, pFile)
    elif m_Attr.m_Dir == 1:
        LightPos0 = GetHeightValueFromFile(PosX - TileSize, PosZ + TileSize, pFile)
    elif m_Attr.m_Dir == 2:
        LightPos0 = GetHeightValueFromFile(PosX, PosZ + TileSize, pFile)
    elif m_Attr.m_Dir == 3:
        LightPos0 = GetHeightValueFromFile(PosX + TileSize, PosZ + TileSize, pFile)
    elif m_Attr.m_Dir == 4:
        LightPos0 = GetHeightValueFromFile(PosX + TileSize, PosZ, pFile)
    elif m_Attr.m_Dir == 5:
        LightPos0 = GetHeightValueFromFile(PosX + TileSize, PosZ - TileSize, pFile)
    elif m_Attr.m_Dir == 6:
        LightPos0 = GetHeightValueFromFile(PosX, PosZ - TileSize, pFile)
    elif m_Attr.m_Dir == 7:
        LightPos0 = GetHeightValueFromFile(PosX - TileSize, PosZ - TileSize, pFile)

    LightPos1 = GetHeightValueFromFile(PosX, PosZ, pFile)
    Result = (1.0 - (LightPos0 - LightPos1) / m_Attr.m_Softness)
    CLAMP(Result, m_Attr.m_Brightness[0], m_Attr.m_Brightness[1])

    ClrCurR = ((*pVertPaintMap & 0x00ff0000) >> 16)
    ClrCurG = ((*pVertPaintMap & 0x0000ff00) >> 8)
    ClrCurB = ((*pVertPaintMap & 0x000000ff) >> 0)
    ClrCurTmp = [None] * 3  # was RwUInt8[3]

    SlopeLitClr = Result * 255.0

    ClrCurTmp[0] = (((SlopeLitClr / 255.0) * (ClrCurR / 255.0)) * 255.0)
    ClrCurTmp[1] = (((SlopeLitClr / 255.0) * (ClrCurG / 255.0)) * 255.0)
    ClrCurTmp[2] = (((SlopeLitClr / 255.0) * (ClrCurB / 255.0)) * 255.0)

    #
    # // vertex shadow
    # RwUInt8 ClrCurVSR, ClrCurVSG, ClrCurVSB;
    # if((*pVertShadowMap & 0xff000000) >> 24 == 0x000000ff)
    # {
    # ClrCurVSR = (RwUInt8)((*pVertShadowMap & 0x00ff0000) >> 16);
    # ClrCurVSG = (RwUInt8)((*pVertShadowMap & 0x0000ff00) >> 8);
    # ClrCurVSB = (RwUInt8)((*pVertShadowMap & 0x000000ff) >> 0);
    # ClrCurTmp[0] = (RwUInt8)((((RwReal)ClrCurTmp[0] / 255.0f) * ((RwReal)ClrCurVSR / 255.0f)) * 255.0f);
    # ClrCurTmp[1] = (RwUInt8)((((RwReal)ClrCurTmp[1] / 255.0f) * ((RwReal)ClrCurVSG / 255.0f)) * 255.0f);
    # ClrCurTmp[2] = (RwUInt8)((((RwReal)ClrCurTmp[2] / 255.0f) * ((RwReal)ClrCurVSB / 255.0f)) * 255.0f);
    #
    # }

    FResult.red = (CLAMP(ClrCurTmp[0], 0, 255))
    FResult.green = (CLAMP(ClrCurTmp[1], 0, 255))
    FResult.blue = (CLAMP(ClrCurTmp[2], 0, 255))
    FResult.alpha = 255

    return True
