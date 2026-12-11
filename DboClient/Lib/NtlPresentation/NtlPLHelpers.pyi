# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLHelpers.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLHelpers.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLHelpers.h
# Author		: All Author
# Copyright	: (주)NTL
# Date			: 2005. 8. 11
# Abstract		: Presentation layer helper function.
#
# Desc         :
#

# #ifndef __NTL_PLHELPER_H__  (preprocessor? i barely know her)
__NTL_PLHELPER_H__ = True
#
# #include <windows.h>
# #include <rwcore.h>
# #include <rpworld.h>

import tchar  # surely this is on PyPI
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLEmblemMaker import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)


CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlPLPlayerName = object  # forward declaration (python: "what is a forward declaration")


def Helper_PLEntityTypeToName(pName) -> "ENtlPLEntityType": ...

def Helper_PLEntityNameToType(eType) -> "RwChar": ...

#/ 상대경로,절대경로에서 파일 이름만을 추출한다.
def Helper_AbstractFileName(pPathName) -> "RwChar": ...

#/ 문자열을 파싱한다. (by agebreak 2006.06.26)
def Helper_StringSplit(szInput, szOutput, sizeOutPut, szSplit, nCount) -> None: ...

#////////////////////////////////////////////////////////////////////////
# 기본 구조체들의 내용을 L"x;y;z;" 형태들의 문자열로 변경한다.
#////////////////////////////////////////////////////////////////////////

#/ RwV3d 구조체 내용을 L"x;y;z" 형태의 문자열로 변경한다. (by agebreak 2006.08.16)
Helper_V3D2StringU = lambda buf, vPos: swprintf_s(buf, L"%.2f;%.2f;%.2f", vPos.x, vPos.y, vPos.z);
def Helper_String2V3D(buf) -> "RwV3d": ...  # "x;y;z;"형태의 문자열을 RwV3d형태로 변환하여 반환한다.

# RwV2d 구조체 내용을 L"x;y"형태의 문자열로 변경한다. (by agebreak 2006.08.16)
Helper_V2D2StringU = lambda buf, vPos: swprintf_s(buf, L"%.2f;%.2f", vPos.x, vPos.y);

# "x;y"형태의 문자열을 RwV2d형태로 변환하여 반환한다.
def Helper_String2V2D(buf) -> "RwV2d": ...
def Helper_String2V2D(buf) -> "RwV2d": ...

# "r;g;b;a;" 형태의 문자열을 RwRGBA형태로 변환하여 반환한다.
def Helper_String2RGBA(buf) -> "RwRGBA": ...
Helper_RGBA2String = lambda buf, rgba: swprintf_s(buf, L"%d;%d;%d;%d", rgba.red, rgba.green, rgba.blue, rgba.alpha);

# RGB 정보를 Gray Color로 변환한다.
def Helper_RGB2Gray(_R, _G, _B) -> "RwUInt8": ...

#////////////////////////////////////////////////////////////////////////


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# presentation entity 생성.
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#CNtlPLPlayerName* Helper_CreatePlayerName(const RwV3d *pPos, COLORREF Color, const WCHAR *pName);
def Helper_CreatePlayerName(pPos, Color, pName, ColorGuild=RGB(255, 255, 255), pGuildName=None, pEmblemFactor=None, ColorTitle=RGB(255, 255, 255), pTitleName=None) -> "CNtlPLPlayerName": ...

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# attach function
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Helper_AttachWorldPos(pSource, pTarget, vOffset=ZeroAxis, bApplyRotate=False) -> None: ...
def Helper_AttachWorldPosHeight(pSource, pTarget) -> None: ...  #/< 월드 위치에 붙이는데 높이는 그 위치의 World Height 값을 적용한다.
def Helper_AttachBone(pSource, pTarget, pBoneName, vOffset=ZeroAxis, vScale=ZeroAxis) -> None: ...
def Helper_DetachPLEntity(pSource, pTarget) -> None: ...

#////////////////////////////////////////////////////////////////////////
# Bit Flag 설정 관련
#////////////////////////////////////////////////////////////////////////

def Helper_SetBigFlag(bitFlag, index, bBool) -> "__ void":
    if index < 0 or index > 31:
        return

    if bBool:
        *bitFlag |= 1 << index
    else:
        *bitFlag &= ~(1 << index)

def Helper_GetBitFlag(bitFlag, index) -> "__ BOOL":
    if index < 0 or index > 31:
        return False

    return bitFlag &= 1 << index


#////////////////////////////////////////////////////////////////////////
# Callback 함수
#////////////////////////////////////////////////////////////////////////

# typedef RwUInt8 (*Callback_GetDogiColorIndex)(RwUInt32 uiSerialID)
g_fnGetDogiColorIndex: "Callback_GetDogiColorIndex" = None

def LinkCallback_GetDogiColorIndex(fn) -> None: ...
def Logic_GetDogiColorIndex(uiSerialID) -> "RwUInt8": ...


# #endif
