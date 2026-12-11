# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundDSP.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundDSP.cpp` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlSoundDSP import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from NtlSoundGlobal import *  # noqa: F403 (it is fine)

def __del__(self):
    NTL_ASSERT(m_mapDSP.size() == 0, "CNtlSoundDSP::~CNtlSoundDSP, There is used dsp")

def Destroy(self) -> "VOID":
    it = m_mapDSP.begin()
    while True:  # was: for(; it != m_mapDSP.end() ; ++it)  TODO(snake): figure out what this loop does
        pDSP = it.second
        pDSP.release()
    m_mapDSP.clear()

def CreateDSP(self, eType) -> "FMOD.DSP":
    it = m_mapDSP.find(eType)
    if it != m_mapDSP.end():
        NTL_ASSERT(False, "CNtlSoundDSP::SetDSP, Already exist dps type : " << eType)
        return None

    pDSP = None

    result = CNtlSoundGlobal.m_pFMODSystem.createDSPByType(eType, pDSP)
    if result == FMOD_OK:
        SetDetailParameta(eType, pDSP)
        m_mapDSP[eType] = pDSP
    else:
        Logic_NtlSoundLog("CNtlSoundDSP::CreateDSP, fail to create dsp", result)

    return pDSP

def ReleaseDSP(self, eType) -> "VOID":
    it = m_mapDSP.find(eType)
    if it == m_mapDSP.end():
        NTL_ASSERT(False, "CNtlSoundDSP::ReleaseDSP, Not exist dps type : " << eType)
        return

    pDSP = it.second
    pDSP.release()
    m_mapDSP.erase(it)

def SetParameta(self, eType, byParametaType, fValue) -> "VOID":
    it = m_mapDSP.find(eType)
    if it == m_mapDSP.end():
        NTL_ASSERT(False, "CNtlSoundDSP::SetParameta, Not exist dps type : " << eType)
        return

    pDSP = it.second
    pDSP.setParameterFloat(byParametaType, fValue)
    #pDSP->setParameter(byParametaType, fValue);

def GetParameta(self, eType, byParametaType) -> "RwReal":
    it = m_mapDSP.find(eType)
    if it == m_mapDSP.end():
        NTL_ASSERT(False, "CNtlSoundDSP::GetParameta, Not exist dps type : " << eType)
        return 0.

    # FMOD 문서 참고 : getParameter의 3번째 인자 즉 버퍼로 들어오는 문자는 16자를 넘지 않는다
    fValue: "RwReal" = None
    acBuffer = ""
    pDSP = it.second
    pDSP.getParameterFloat(byParametaType, fValue, acBuffer, 17)

    return fValue

def IsExistDSP(self, eType) -> "RwBool":
    if m_mapDSP.find(eType) == m_mapDSP.end():
        return False

    return True
def SetDetailParameta(self, eType, pDSP) -> "VOID":
    pass  # TODO(snake): port the rest of this
    # if( eType == FMOD_DSP_TYPE_REVERB )
    # {
    # pDSP->setParameter(FMOD_DSP_REVERB_ROOMSIZE,	0.01f);
    # pDSP->setParameter(FMOD_DSP_REVERB_DAMP,		0.f);
    # pDSP->setParameter(FMOD_DSP_REVERB_WETMIX,		0.23f);
    # pDSP->setParameter(FMOD_DSP_REVERB_DRYMIX,		0.55f);
    # pDSP->setParameter(FMOD_DSP_REVERB_WIDTH,		0.f);
    # pDSP->setParameter(FMOD_DSP_REVERB_MODE,		0.f);
    # }
