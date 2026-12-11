# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlRangeBGM.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlRangeBGM.cpp` (234 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlRangeBGM import *  # noqa: F403 (it is fine)

# core
from NtlMath import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)
from NtlSoundLogic import *  # noqa: F403 (it is fine)
from NtlBGMGroup import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

dRANGE_BGM_UPDATE_TIME = (2.)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_hPlayingSound(INVALID_SOUND_HANDLE)
    ,m_fUpdateSkipTime(0.)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlRangeBGM::Create")

    NTL_RETURN(True)

def Destory(self) -> "VOID":
    NTL_FUNCTION("CNtlRangeBGM::Destroy")

    m_hPlayingSound = INVALID_SOUND_HANDLE

    it_Range = m_mapRangeBGM.begin()
    while True:  # was: for(; it_Range != m_mapRangeBGM.end() ; ++it_Range)  TODO(snake): figure out what this loop does
        pRANGE_BGM = it_Range.second
        NTL_DELETE(pRANGE_BGM)
    m_mapRangeBGM.clear()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    m_fUpdateSkipTime -= fElapsed
    if 0. < m_fUpdateSkipTime:
        return

    m_fUpdateSkipTime = dRANGE_BGM_UPDATE_TIME


    Update_PlayingRangeBGM(fElapsed)
    Update_PlayableRangeBGM(fElapsed)

def Update_PlayingRangeBGM(self, fElapsed) -> "VOID":
    if INVALID_SOUND_HANDLE == m_hPlayingSound:
        return

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return


    v3AvatarPosition = pAvatar.GetPosition()
    it_Range = m_mapRangeBGM.begin()

    while True:  # was: for(; it_Range != m_mapRangeBGM.end() ; ++it_Range)  TODO(snake): figure out what this loop does
        pRANGE_BGM = it_Range.second

        if pRANGE_BGM.hHandle == m_hPlayingSound:
            if pRANGE_BGM.fRadius <= CNtlMath.GetLength(v3AvatarPosition, pRANGE_BGM.v3Position):
                m_hPlayingSound = INVALID_SOUND_HANDLE
                pRANGE_BGM.hHandle = INVALID_SOUND_HANDLE
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_RAGNE_STOP)

            break

def Update_PlayableRangeBGM(self, fElapsed) -> "VOID":
    if INVALID_SOUND_HANDLE != m_hPlayingSound:
        return

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    v3AvatarPosition = pAvatar.GetPosition()
    it_Range = m_mapRangeBGM.begin()


    while True:  # was: for(; it_Range != m_mapRangeBGM.end() ; ++it_Range)  TODO(snake): figure out what this loop does
        pRANGE_BGM = it_Range.second

        if pRANGE_BGM.fRadius > CNtlMath.GetLength(v3AvatarPosition, pRANGE_BGM.v3Position):
            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
            tSoundParam.pcFileName = pRANGE_BGM.strFileName.c_str()
            tSoundParam.eBGM_Type = BGM_TYPE_RANGE
            GetSoundManager().Play(tSoundParam)

            if INVALID_SOUND_HANDLE != tSoundParam.hHandle:
                m_hPlayingSound = tSoundParam.hHandle
                pRANGE_BGM.hHandle = tSoundParam.hHandle
                break

def RangeBGM_Register(self, key, pcFileName, fRadius, pPosition) -> "VOID":
    pRANGE_BGM = GetRangeBGM(key)
    if pRANGE_BGM:
        DBO_FAIL("Already exist same key : " << key)
        return

    pRANGE_BGM = NTL_NEW sRANGE_BGM

    pRANGE_BGM.hHandle = INVALID_SOUND_HANDLE
    pRANGE_BGM.strFileName = pcFileName
    pRANGE_BGM.fRadius = fRadius
    pRANGE_BGM.v3Position = *pPosition

    m_mapRangeBGM[key] = pRANGE_BGM

def RangeBGM_Unregister(self, key) -> "VOID":
    pRANGE_BGM = GetRangeBGM(key)
    if not pRANGE_BGM:
        return

    if INVALID_SOUND_HANDLE != m_hPlayingSound and pRANGE_BGM.hHandle == m_hPlayingSound:
        m_hPlayingSound = INVALID_SOUND_HANDLE
        CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_RAGNE_STOP)

    NTL_DELETE(pRANGE_BGM)
    m_mapRangeBGM.erase(key)

def Released_RangeSound(self) -> "VOID":
    if INVALID_SOUND_HANDLE == m_hPlayingSound:
        return


    it_Range = m_mapRangeBGM.begin()

    while True:  # was: for(; it_Range != m_mapRangeBGM.end() ; ++it_Range)  TODO(snake): figure out what this loop does
        pRANGE_BGM = it_Range.second

        if pRANGE_BGM.hHandle == m_hPlayingSound:
            pRANGE_BGM.hHandle = INVALID_SOUND_HANDLE
            break

    m_hPlayingSound = INVALID_SOUND_HANDLE

def GetRangeBGM(self, key) -> "CNtlRangeBGM.sRANGE_BGM":
    it_Range = m_mapRangeBGM.find(key)
    if it_Range == m_mapRangeBGM.end():
        return None

    return it_Range.second

def HandleEvents(self, pMsg) -> "VOID":
    NTL_FUNCTION("CNtlRangeBGM::HandleEvents")

    if pMsg.Id == g_EventSoundAddListRangeBGM:
        pEvent = SNtlEventAddListRangeBGM( pMsg.pData )
        key = Logic_GetNewSoundHandle()

        *pEvent.phResultHandle = key

        RangeBGM_Register(key, pEvent.pcFileName, pEvent.fRadius, pEvent.pPosition)
    elif pMsg.Id == g_EventSoundDelListRangeBGM:
        pEvent = SNtlEventDelListRangeBGM( pMsg.pData )
        key = pEvent.hSound

        RangeBGM_Unregister(key)
    elif pMsg.Id == g_EventSoundEventMusic:
        pEvent = SNtlEeventMusic( pMsg.pData )

        if EVENT_MUSIC_REMOVE_RAGNE_BGM == pEvent.byType:
            Released_RangeSound()

    NTL_RETURNVOID()
