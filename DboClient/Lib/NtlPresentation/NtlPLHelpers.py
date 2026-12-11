# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLHelpers.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLHelpers.cpp` (393 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

def Helper_PLEntityTypeToName(pName) -> "ENtlPLEntityType":
    strName = pName

    if strName == NTL_PLEN_SKY:
        return PLENTITY_SKY
    elif strName == NTL_PLEN_WORLD:
        return PLENTITY_WORLD
    elif strName == NTL_PLEN_DUMMY_WORLD:
        return PLENTITY_DUMMY_WORLD
    elif strName == NTL_PLEN_WATER:
        return PLENTITY_WATER
    elif strName == NTL_PLEN_OBJECT:
        return PLENTITY_OBJECT
    elif strName == NTL_PLEN_CHARACTER:
        return PLENTITY_CHARACTER
    elif strName == NTL_PLEN_ITEM:
        return PLENTITY_ITEM
    elif strName == NTL_PLEN_EFFECT:
        return PLENTITY_EFFECT
    elif strName == NTL_PLEN_SPLINE:
        return PLENTITY_SPLINE
    elif strName == NTL_PLEN_DECAL:
        return PLENTITY_DECAL
    elif strName == NTL_PLEN_PLAYER_NAME:
        return PLENTITY_PLAYER_NAME
    elif strName == NTL_PLEN_DAMAGE_BOX:
        return PLENTITY_DAMAGE_BOX
    elif strName == NTL_PLEN_LIGHT:
        return PLENTITY_LIGHT
    elif strName == NTL_PLEN_FOG:
        return PLENTITY_FOG
    elif strName == NTL_PLEN_GUI:
        return PLENTITY_GUI
    elif strName == NTL_PLEN_SOUND:
        return PLENTITY_SOUND
    elif strName == NTL_PLEN_SOUND_BGM:
        return PLENTITY_SOUND_BGM
    elif strName == NTL_PLEN_PLANT:
        return PLENTITY_PLANT
    elif strName == NTL_PLEN_WEATHER:
        return PLENTITY_WEATHER
    elif strName == NTL_PLEN_HEATHAZE:
        return PLENTITY_HEATHAZE
    elif strName == NTL_PLEN_LIGHT_OBJECT:
        return PLENTITY_LIGHT_OBJECT
    elif strName == NTL_PLEN_GAME_PROPERTY:
        return PLENTITY_GAME_PROPERTY
    elif strName == NTL_PLEN_DECAL_VOLUME:
        return PLENTITY_DECAL_VOLUME
    elif strName == NTL_PLEN_DOJO:
        return PLENTITY_DOJO
    else:
        return PLENTITY_INVALID_TYPE

def Helper_PLEntityNameToType(eType) -> "RwChar":
    match eType:
        case PLENTITY_SKY:
            return NTL_PLEN_SKY
        case PLENTITY_WORLD:
            return NTL_PLEN_WORLD
        case PLENTITY_DUMMY_WORLD:
            return NTL_PLEN_DUMMY_WORLD
        case PLENTITY_WATER:
            return NTL_PLEN_WATER
        case PLENTITY_OBJECT:
            return NTL_PLEN_OBJECT
        case PLENTITY_CHARACTER:
            return NTL_PLEN_CHARACTER
        case PLENTITY_ITEM:
            return NTL_PLEN_ITEM
        case PLENTITY_EFFECT:
            return NTL_PLEN_EFFECT
        case PLENTITY_SPLINE:
            return NTL_PLEN_SPLINE
        case PLENTITY_DECAL:
            return NTL_PLEN_DECAL
        case PLENTITY_PLAYER_NAME:
            return NTL_PLEN_PLAYER_NAME
        case PLENTITY_DAMAGE_BOX:
            return NTL_PLEN_DAMAGE_BOX
        case PLENTITY_LIGHT:
            return NTL_PLEN_LIGHT
        case PLENTITY_FOG:
            return NTL_PLEN_FOG
        case PLENTITY_GUI:
            return NTL_PLEN_GUI
        case PLENTITY_SOUND:
            return NTL_PLEN_SOUND
        case PLENTITY_SOUND_BGM:
            return NTL_PLEN_SOUND_BGM
        case PLENTITY_PLANT:
            return NTL_PLEN_PLANT
        case PLENTITY_WORLD_LIGHT:
            return NTL_PLEN_WORLD_LIGHT
        case PLENTITY_WEATHER:
            return NTL_PLEN_WEATHER
        case PLENTITY_HEATHAZE:
            return NTL_PLEN_HEATHAZE
        case PLENTITY_LIGHT_OBJECT:
            return NTL_PLEN_LIGHT_OBJECT
        case PLENTITY_GAME_PROPERTY:
            return NTL_PLEN_GAME_PROPERTY
        case PLENTITY_DECAL_VOLUME:
            return NTL_PLEN_DECAL_VOLUME
        case PLENTITY_DOJO:
            return NTL_PLEN_DOJO

    return 0

def Helper_AbstractFileName(pPathName) -> "RwChar":
    nLen = strlen(pPathName)
    nLen -= 1

    while nLen >= 0:
        if pPathName[nLen] == '\\' or pPathName[nLen] == '/':
            return (pPathName+nLen+1)
        nLen -= 1

    return pPathName

def Helper_CreatePlayerName(pPos, Color, pName, ColorGuild, pGuildName, pEmblemFactor, ColorTitle, pTitleName) -> "CNtlPLPlayerName":
    struct SPLPlayerNameCreateParam sParam
    sParam.pPos = pPos
    sParam.pName = pName
    sParam.Color = Color
    sParam.fCullDist = 100.0  # changed from 40 to 100 by daneos. To make names visible
    sParam.pGuildName = pGuildName
    sParam.ColorGuild = ColorGuild
    sParam.pTitleName = pTitleName
    sParam.ColorTitle = ColorTitle
    sParam.pEmblemFactor= pEmblemFactor

    return CNtlPLPlayerName(GetSceneManager().CreateEntity(PLENTITY_PLAYER_NAME, None, sParam))

def Helper_AttachWorldPos(pSource, pTarget, vOffset, bApplyRotate) -> None:
    NTL_PRE(pSource)
    NTL_PRE(pTarget)

    if not (pSource.GetFlags() & NTL_PLEFLAG_ATTACH):
        DBO_TRACE(pSource.GetName(), "not attach presentation object")
        DBO_TRACE(not pSource.GetName(), pSource.GetName() << " - not attach presentation object")
        return

    if not (pTarget.GetFlags() & NTL_PLEFLAG_ATTACH):
        DBO_TRACE(pTarget.GetName(), "not attach presentation object")
        DBO_TRACE(not pTarget.GetName(), pTarget.GetName() << " - not attach presentation object")
        return

    pSourceAttach = CNtlPLAttach(pSource)
    pTargetAttach = CNtlPLAttach(pTarget)

    if bApplyRotate:
        pSourceAttach.AttachWorldPosAndRotate(pTargetAttach, vOffset)

    else:
        pSourceAttach.AttachWorldPos(pTargetAttach, vOffset)

def Helper_AttachWorldPosHeight(pSource, pTarget) -> None:
    NTL_PRE(pSource)
    NTL_PRE(pTarget)

    if not (pSource.GetFlags() & NTL_PLEFLAG_ATTACH):
        DBO_TRACE(pSource.GetName(), "not attach presentation object")
        DBO_TRACE(not pSource.GetName(), pSource.GetName() << " - not attach presentation object")
        return

    if not (pTarget.GetFlags() & NTL_PLEFLAG_ATTACH):
        DBO_TRACE(pTarget.GetName(), "not attach presentation object")
        DBO_TRACE(not pTarget.GetName(), pTarget.GetName() << " - not attach presentation object")
        return

    pSourceAttach = CNtlPLAttach(pSource)
    pTargetAttach = CNtlPLAttach(pTarget)

    pSourceAttach.AttachWorldPosHeight(pTargetAttach)

def Helper_AttachBone(pSource, pTarget, pBoneName, vOffset, vScale) -> None:
    NTL_PRE(pSource)
    NTL_PRE(pTarget)
    NTL_PRE(pBoneName)

    if not (pSource.GetFlags() & NTL_PLEFLAG_ATTACH):
        DBO_TRACE(pSource.GetName(), "not attach presentation object")
        DBO_TRACE(not pSource.GetName(), pSource.GetName() << " - not attach presentation object")
        return

    if not (pTarget.GetFlags() & NTL_PLEFLAG_ATTACH):
        DBO_TRACE(pTarget.GetName(), "not attach presentation object")
        DBO_TRACE(not pTarget.GetName(), pTarget.GetName() << " - not attach presentation object")
        return

    pSourceAttach = CNtlPLAttach(pSource)
    pTargetAttach = CNtlPLAttach(pTarget)

    sAttachAttr: "SPLAttachAttr" = None
    sAttachAttr.vOffsetPos = vOffset
    sAttachAttr.vScale = vScale
    pSourceAttach.AttachBone(pTargetAttach, pBoneName, sAttachAttr)

def Helper_DetachPLEntity(pSource, pTarget) -> None:
    NTL_PRE(pSource)
    NTL_PRE(pTarget)

    if not (pSource.GetFlags() & NTL_PLEFLAG_ATTACH):
        return

    if not (pTarget.GetFlags() & NTL_PLEFLAG_ATTACH):
        return

    pSourceAttach = CNtlPLAttach(pSource)
    pTargetAttach = CNtlPLAttach(pTarget)

    pSourceAttach.Detach(pTargetAttach)

#
# 문자열을 파싱하여 반환한다.
# \param szInput 입력 문자열
# \param szOutput 출력 문자열
# \param szSplit 파싱할 문자열
# \param nCount 파싱후, 가져오고 싶은 문자열의 Index, 0부터 시작한다. (Ex. "r;g;b"에서 g를 가져오고싶다면 1)
def Helper_StringSplit(szInput, szOutput, sizeOutput, szSplit, nCount) -> None:
    if not szInput or not szSplit or not szOutput:
        return

    nMaxBuffer = 64

    nCnt = 0
    tempIndex = szInput

    pIndex = strstr(tempIndex, szSplit)
    while pIndex:
        if nCnt == nCount:
            strncpy_s(szOutput, sizeOutput, tempIndex, pIndex - tempIndex)
            return

        tempIndex = pIndex + 1
        pIndex = strstr(pIndex + 1, szSplit)
        nCnt += 1

    # 마지막 문자열을 찾을때 필요
    sprintf_s(szOutput, sizeOutput, "%s", tempIndex)

#
# "x;y;z"형태의 문자열을 RwV3d로 변환하여 반환한다.
# \param buf 입력될 문자열
# return 반환된 RwV3d값
def Helper_String2V3D(buf) -> "RwV3d":
    vReturn = [0.0, 0.0, 0.0]
    RwChar szOutput[3][64] = [0,]

    # NOTE: 속도를 위해서 For문을 사용하지 않는다.
    Helper_StringSplit(buf, szOutput[0], 64, ";", 0)
    Helper_StringSplit(buf, szOutput[1], 64, ";", 1)
    Helper_StringSplit(buf, szOutput[2], 64, ";", 2)

    vReturn.x = atof(szOutput[0])
    vReturn.y = atof(szOutput[1])
    vReturn.z = atof(szOutput[2])

    return vReturn

def Helper_String2V2D(buf) -> "RwV2d":
    vReturn = [0.0,]
    RwChar szOutput[2][8] = [0,]

    Helper_StringSplit(buf, szOutput[0], 8, ";", 0)
    Helper_StringSplit(buf, szOutput[1], 8, ";", 1)

    vReturn.x = atof(szOutput[0])
    vReturn.y = atof(szOutput[1])

    return vReturn

def Helper_String2V2D(buf) -> "RwV2d":
    chBuffer = [0,]
    .WideCharToMultiByte(GetACP(), 0, buf, -1, chBuffer, 256, None, None)
    return Helper_String2V2D(chBuffer)

def Helper_String2RGBA(buf) -> "RwRGBA":
    colReturn: "RwRGBA" = None
    RwChar szOutput[4][8] = [0,]
    ZeroMemory(colReturn, len(RwRGBA))

    Helper_StringSplit(buf, szOutput[0], 8, ";", 0)
    Helper_StringSplit(buf, szOutput[1], 8, ";", 1)
    Helper_StringSplit(buf, szOutput[2], 8, ";", 2)
    Helper_StringSplit(buf, szOutput[3], 8, ";", 3)

    colReturn.red = atoi(szOutput[0])
    colReturn.green = atoi(szOutput[1])
    colReturn.blue = atoi(szOutput[2])
    colReturn.alpha = atoi(szOutput[3])

    return colReturn

def Helper_RGB2Gray(_R, _G, _B) -> "RwUInt8":
    return RwUInt8( RwReal(_R) * 0.299 + RwReal(_G) * 0.587 + RwReal(_B) * 0.114 )



#////////////////////////////////////////////////////////////////////////
# Callback 함수
#////////////////////////////////////////////////////////////////////////


g_fnGetDogiColorIndex = None

def LinkCallback_GetDogiColorIndex(fn) -> None:
    g_fnGetDogiColorIndex = fn

def Logic_GetDogiColorIndex(uiSerialID) -> "RwUInt8":
    if not g_fnGetDogiColorIndex:
        return INVALID_BYTE

    return g_fnGetDogiColorIndex(uiSerialID)
