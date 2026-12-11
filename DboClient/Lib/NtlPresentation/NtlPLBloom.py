# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLBloom.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLBloom.cpp` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLBloom import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlWorldInterface import *  # noqa: F403 (it is fine)
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)


def __init__(self):
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_NOT_VISIBLE)
    SetLayer(PLENTITY_LAYER_NONE)
    SetClassType(PLENTITY_BLOOM)

    m_fTotalMonoPower = dMONO_POWER_DEFAULT
    m_MonoPower[0] = dMONO_POWER_DEFAULT
    m_MonoPower[1] = dMONO_POWER_DEFAULT
    m_MonoPower[2] = dMONO_POWER_DEFAULT
    m_RestTime4Change = -999.0

    m_fTimeFadeIn = 0.0
    m_fTimeFadeOut = 0.0
    m_fTimeLightning = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLBloom::Create")

    LinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED, 0)

    NTL_RETURN(True)


def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLBloom::Destroy")

    UnLinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED)

    NTL_RETURNVOID()


def SetProperty(self, pData) -> "RwBool":
    return True

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == NPEI_IS_ANOTHER_FIELD_CHANGED or pMsg.Id == NPEI_IS_ANOTHER_BLOCK_CHANGED:
        pNtlFieldProp = sNTL_FIELD_PROP(pMsg.pData)

        SrcCmp = RwInt32(m_MonoPower[0] * 10.0)
        DstCmp = RwInt32(pNtlFieldProp._MonoPower * 10.0)

        if SrcCmp == DstCmp:
            # Same fog properties, just ignore messages
            return
        else:
            m_RestTime4Change = dBLOOM_SWITCHING_TIME
            m_MonoPower[1] = m_MonoPower[0]
            m_MonoPower[2] = pNtlFieldProp._MonoPower

def Update(self, fElapsed) -> "RwBool":
    if m_RestTime4Change >= 0.0:
        m_RestTime4Change -= g_GetElapsedTime()
        if m_RestTime4Change < 0:
            m_RestTime4Change = -999.0
            m_fTotalMonoPower = m_MonoPower[0] = m_MonoPower[2]
        else:
            m_fTotalMonoPower = m_MonoPower[0] = RpNtlWorldRealPropLerp(m_MonoPower[1], m_MonoPower[2], m_RestTime4Change, dBLOOM_SWITCHING_TIME)

    if m_fTimeLightning > m_fTimeFadeOut:
        m_fTimeLightning -= g_GetElapsedTime()
        if m_fTimeLightning >= 0.0:
            m_fTotalMonoPower = (m_fTimeLightning / m_fTimeFadeIn) * m_MonoPower[0]
        elif m_fTimeLightning <= m_fTimeFadeOut:
            m_fTotalMonoPower = m_MonoPower[0]
        else:
            m_fTotalMonoPower = (m_fTimeLightning / m_fTimeFadeOut) * m_MonoPower[0]

    return True

def Render(self) -> "RwBool":
    return True

def RunableLightning(self, fTimeFadeIn, fTimeFadeOut) -> None:
    m_fTimeFadeIn = fTimeFadeIn
    m_fTimeFadeOut = -fTimeFadeOut

    m_fTimeLightning = m_fTimeFadeIn * (1.0 - (RwReal(m_fTotalMonoPower) / m_MonoPower[0]))
