# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPalette.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPalette.cpp` (186 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLPalette import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# util
from NtlXMLDoc import *  # noqa: F403 (it is fine)


CNtlPLPalette* CNtlPLPalette.m_pInstance = None

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self) -> "VOID":
    NTL_FUNCTION("CNtlPLPalette::CreateInstance")
    NTL_ASSERT(m_pInstance == None, "CNtlPLPalette::CreateInstance, Already created instance")

    m_pInstance = NTL_NEW CNtlPLPalette

    m_pInstance.InitEmblemPalette()

    NTL_RETURNVOID()

def DestoryInstance(self) -> "VOID":
    NTL_FUNCTION("CNtlPLPalette::~DestoryInstance")

    NTL_DELETE(m_pInstance)

    NTL_RETURNVOID()

def GetColor(self, eType, uiColorIndex) -> "COLORREF":
    match eType:
        case PALETTETYPE_EMBLEM:
            if dINVALID_EMBLEM_PALETTE_INDEX == uiColorIndex:
                return RGB(255, 255, 255)

            if uiColorIndex >= dEMBLEM_PALETTE_COUNT:
                DBO_FAIL("CNtlPLPalette::GetColor, PALETTETYPE_EMBLEM, too big color index : " << uiColorIndex)
                return RGB(255, 255, 255)
            return m_aEmblemColorPalette[uiColorIndex]
        case PALETTETYPE_DOGI:
            if dINVALID_DOGI_PALETTE_INDEX == uiColorIndex:
                return RGB(255, 255, 255)

            if uiColorIndex >= dEMBLEM_PALETTE_COUNT:
                DBO_FAIL("CNtlPLPalette::GetColor, PALETTETYPE_EMBLEM, too big color index : " << uiColorIndex)
                return RGB(255, 255, 255)
            return m_aEmblemColorPalette[uiColorIndex]

    NTL_ASSERT(False, "CNtlPLPalette::GetColor, Invalid palette type : " << eType)
    return RGB(255, 255, 255)

def GetIndex(self, eType, pColor) -> "RwUInt8":
    match eType:
        case PALETTETYPE_EMBLEM:
            case PALETTETYPE_DOGI:
                for i in range(0, dEMBLEM_PALETTE_COUNT):
                    if *pColor == m_aEmblemColorPalette[i]:
                        return i

                return 0xff

    NTL_ASSERT(False, "CNtlPLPalette::GetColor, Invalid palette type : " << eType)
    return 0xff

def InitEmblemPalette(self) -> "VOID":
    m_aEmblemColorPalette[0] = RGB(158, 11, 15)
    m_aEmblemColorPalette[1] = RGB(238, 28, 36)
    m_aEmblemColorPalette[2] = RGB(255, 70, 70)
    m_aEmblemColorPalette[3] = RGB(255, 102, 0)
    m_aEmblemColorPalette[4] = RGB(255, 186, 0)
    m_aEmblemColorPalette[5] = RGB(255, 245, 118)
    m_aEmblemColorPalette[6] = RGB(159, 220, 71)
    m_aEmblemColorPalette[7] = RGB(88, 255, 152)

    m_aEmblemColorPalette[8] = RGB(75, 134, 9)
    m_aEmblemColorPalette[9] = RGB(0, 108, 33)
    m_aEmblemColorPalette[10] = RGB(60, 186, 146)
    m_aEmblemColorPalette[11] = RGB(0, 115, 106)
    m_aEmblemColorPalette[12] = RGB(1, 255, 255)
    m_aEmblemColorPalette[13] = RGB(0, 174, 239)
    m_aEmblemColorPalette[14] = RGB(0, 84, 165)
    m_aEmblemColorPalette[15] = RGB(0, 0, 190)

    m_aEmblemColorPalette[16] = RGB(133, 95, 168)
    m_aEmblemColorPalette[17] = RGB(145, 39, 143)
    m_aEmblemColorPalette[18] = RGB(143, 35, 244)
    m_aEmblemColorPalette[19] = RGB(237, 0, 140)
    m_aEmblemColorPalette[20] = RGB(158, 0, 92)
    m_aEmblemColorPalette[21] = RGB(48, 0, 74)
    m_aEmblemColorPalette[22] = RGB(149, 149, 149)
    m_aEmblemColorPalette[23] = RGB(85, 85, 85)

    m_aEmblemColorPalette[24] = RGB(140, 98, 58)
    m_aEmblemColorPalette[25] = RGB(96, 56, 17)
    m_aEmblemColorPalette[26] = RGB(172, 66, 0)
    m_aEmblemColorPalette[27] = RGB(255, 146, 187)
    m_aEmblemColorPalette[28] = RGB(128, 89, 113)
    m_aEmblemColorPalette[29] = RGB(58, 66, 52)
    m_aEmblemColorPalette[30] = RGB(255, 255, 255)
    m_aEmblemColorPalette[31] = RGB(0, 0, 0)

def LoadPalette_forDeveloper(self) -> "eLOAD_RESULT":
    XMLDoc: "CNtlXMLDoc" = None

    XMLDoc.Create()

    # NtlPresentation 레이어에 Palette.xml 을 추가해 두었다
    if not XMLDoc.Load("Palette.xml"):
        return LOAD_RESULT_FAIL_LOAD_FILE

    pElementNodeList = XMLDoc.SelectNodeList(dPALETTE_EMBLEM_ELEMENT_NAME)
    if not pElementNodeList:
        return LOAD_RESULT_NOT_EXIST_PALETTE


    RwUInt8 byRValue, byGValue, byBValue
    char acBuffer_R[32], acBuffer_G[32], acBuffer_B[32]

    listLen = 0
    pElementNodeList.get_length(listLen)

    if dEMBLEM_PALETTE_COUNT > listLen:
        return LOAD_RESULT_LESS_ELEMENT_COUNT

    if dEMBLEM_PALETTE_COUNT < listLen:
        return LOAD_RESULT_MORE_ELEMENT_COUNT


    for i in range(0, listLen):
        pNode = None
        pElementNodeList.get_item(i, pNode)
        if not pNode:
            continue

        XMLDoc.GetTextWithAttributeName(pNode, "R", acBuffer_R, len(acBuffer_R))
        XMLDoc.GetTextWithAttributeName(pNode, "G", acBuffer_G, len(acBuffer_G))
        XMLDoc.GetTextWithAttributeName(pNode, "B", acBuffer_B, len(acBuffer_B))

        byRValue = atoi(acBuffer_R)
        byGValue = atoi(acBuffer_G)
        byBValue = atoi(acBuffer_B)

        m_aEmblemColorPalette[i] = RGB(byRValue, byGValue, byBValue)

    return LOAD_RESULT_OK
