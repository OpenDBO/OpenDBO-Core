# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSound.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSound.cpp` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlSound import *  # noqa: F403 (it is fine)

from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)
from NtlSoundGlobal import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    # #ifndef NDEBUG  (preprocessor? i barely know her)
    dict mapDebugSoundName
    # #endif


RwFreeList* CNtlSound.m_pFreeList = None


def __init__(self, hHandle, pcFileName):
    super().__init__()  # was a C++ initializer list: m_hHandle(hHandle)
    ,m_pFMODSound(None)
,m_pFMODChannel(None)
,m_eState(SPS_NONE)
,m_bCreatedfromSoundPool(False)
,pMemoryData(None)
    # #ifndef NDEBUG
    NTL_ASSERT(mapDebugSoundName.end() == mapDebugSoundName.find(hHandle), "CNtlSound::CNtlSound, Already exist sound handle")
    mapDebugSoundName[hHandle] = pcFileName
    # #endif
    #DBO_WARNING_MESSAGE("Create Music: " << pcFileName << ", Handle: " << hHandle);
    m_strName = pcFileName


def __del__(self):
    # #ifndef NDEBUG
    mapDebugSoundName.erase(m_hHandle)
    # #endif

def new(size) -> "void* CNtlSound.operator":
    if m_pFreeList == None:
        m_pFreeList = RwFreeListCreate(len(CNtlSound), NTL_SOUND_MEMORY_POOL, 16, rwMEMHINTDUR_GLOBAL)

    return RwFreeListAlloc(m_pFreeList, rwMEMHINTDUR_GLOBAL)

def delete(pObj) -> "void CNtlSound.operator":
    RwFreeListFree(m_pFreeList, pObj)

def Shutdown(self) -> None:
    if not m_pFreeList:
        return

    # #ifndef NDEBUG
    NTL_ASSERT(mapDebugSoundName.size() == 0, "CNtlSound::Shutdown, some sound data is lefted")
    # #endif

    RwFreeListDestroy(m_pFreeList)
    m_pFreeList = None

def Release(self) -> None:
    if m_pFMODSound:
        CNtlSoundEventGenerator.SendReleaseSound(self)

        m_pFMODChannel.stop()
        m_pFMODChannel = None

        if not m_bCreatedfromSoundPool:
            m_pFMODSound.release()

        m_pFMODSound = None
    #DBO_WARNING_MESSAGE("Stop music Handle: " << m_hHandle);
    FreeMemoryData()
    CNtlSoundGlobal.m_setPlayingSoundHandle.erase(m_hHandle)

    pThis = self

    NTL_DELETE( pThis )

def FreeMemoryData(self) -> None:
    NTL_ARRAY_DELETE( pMemoryData )

def SetVolume_FadeInit(self) -> None:
    m_tVolume.fFadeVolume = Logic_GetFMODValidVolume(1.)

    if m_pFMODChannel:
        m_pFMODChannel.setVolume( Logic_CalcPlayVolume(m_tVolume) )

def SetFadeVolume(self, volume) -> None:
    m_tVolume.fFadeVolume = Logic_GetFMODValidVolume(volume)

def SetMinMax(self, fMin, fMax) -> None:
    if not m_pFMODChannel:
        return

    # If the maximum distance value in FMOD is less than or equal to the minimum distance, no attenuation occurs.
    # So the sound keeps coming out of range.
    if fMin + MIN_DISTANCE_BETWEEN_MINMAX > fMax:
        Logic_NtlSoundLog("CNtlSound::SetMinMax, The min distance is longer far than max distacne", m_strName.c_str())
        fMax = fMin + MIN_DISTANCE_BETWEEN_MINMAX

    m_tMinMax.fMin = fMin
    m_tMinMax.fMax = fMax

    m_pFMODChannel.set3DMinMaxDistance(m_tMinMax.fMin * CNtlSoundGlobal.m_fMinMaxRate, m_tMinMax.fMax * CNtlSoundGlobal.m_fMinMaxRate)
