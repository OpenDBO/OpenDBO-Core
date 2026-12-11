# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlObjectGroup.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlObjectGroup.cpp` (285 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlObjectGroup import *  # noqa: F403 (it is fine)

from NtlSound import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlSoundGlobal import *  # noqa: F403 (it is fine)
from NtlSoundEvent import *  # noqa: F403 (it is fine)
from NtlFadeInOut import *  # noqa: F403 (it is fine)

def __init__(self, eGroup):
    super().__init__()  # was a C++ initializer list: CNtlChannelGroup(eGroup)
    m_mapReleasedSound.clear()
    m_mapSleepingSound.clear()

    LinkMsg(g_EventSoundReleaseObjectGroup)

def __del__(self):
    Destory()

def Destory(self) -> None:
    NTL_FUNCTION( "CNtlChannelGroup::Destory" )

    for it in range(m_mapReleasedSound.begin(), m_mapReleasedSound.end()):
        pSound = (*it).second
        pSound.Release()
    m_mapReleasedSound.clear()


    for it in range(m_mapSleepingSound.begin(), m_mapSleepingSound.end()):
        pSound = (*it).second
        pSound.Release()
    m_mapSleepingSound.clear()


    CNtlChannelGroup.Destory()

    UnLinkMsg(g_EventSoundReleaseObjectGroup)

    NTL_RETURNVOID()

def Stop(self, hHandle) -> "bool":
    DelReleasedSound(hHandle)
    DelSleepingSound(hHandle)

    return CNtlChannelGroup.Stop(hHandle)

def GetSound(self, hHandle) -> "CNtlSound":
    pSound = None

    for it in range(m_mapReleasedSound.begin(), m_mapReleasedSound.end()):
        pSound = (*it).second

        if hHandle == pSound.m_hHandle:
            return pSound

    for it in range(m_mapSleepingSound.begin(), m_mapSleepingSound.end()):
        pSound = (*it).second

        if hHandle == pSound.m_hHandle:
            return pSound

    pSound = CNtlChannelGroup.GetSound(hHandle)

    return pSound

def ReleaseLowRankChannel(self) -> "bool":
    it = m_mapGroup.begin()
    pSound = it.second

    if pSound.m_pFMODSound:
        GetFadeInOut().StopImmediately(pSound.m_pFMODChannel, dFADE_STOP_FLAG_NOT_NOTIFY)

        # 강제종료되는 Sound의 정보저장
        StoreReleasedSound(pSound)

        pSound.m_pFMODChannel.stop()
        pSound.m_pFMODChannel = None

        pSound.m_pFMODSound.release()
        pSound.m_pFMODSound = None

        m_mapGroup.erase(it)

        return True

    return False

def IsExistSound(self, hHandle) -> "bool":
    if CNtlChannelGroup.IsExistSound(hHandle):
        return True

    it = m_mapReleasedSound.find(hHandle)
    if it != m_mapReleasedSound.end():
        return True

    it = m_mapSleepingSound.find(hHandle)
    if it != m_mapSleepingSound.end():
        return True

    return False
def PostUpdate(self, fXPos, fYPos, fZPos) -> None:
    float fLength, fMinDistance, fMaxDistance
    vPos: "FMOD_VECTOR" = None


    # 일정 반경안의 플레이 되지 않은 오브젝트 뮤직 플레이
    it = m_mapSleepingSound.begin()
    while it != m_mapSleepingSound.end():
        pSound = it.second

        fLength = sqrt( (pSound.m_fXPos - fXPos)*(pSound.m_fXPos - fXPos) + (pSound.m_fYPos - fYPos)*(pSound.m_fYPos - fYPos) + (pSound.m_fZPos - fZPos)*(pSound.m_fZPos - fZPos) )

        if fLength <= pSound.m_fMaxDistance:
            iResult = GetSoundManager().ReplayEnvironmentSound(pSound)

            if iResult == SOUNDRESULT_OK:
                it = m_mapSleepingSound.erase(it)
                continue

        it += 1

    # 일정 반경 밖으로 벗어난 오브젝트 뮤직 찾기
    mapDelSound: "SOUND_MAP" = None
    for it in range(m_mapGroup.begin(), m_mapGroup.end()):
        pSound = it.second

        pSound.m_pFMODChannel.get3DAttributes(vPos, None)
        pSound.m_pFMODChannel.get3DMinMaxDistance(fMinDistance, fMaxDistance)

        vPos.x = dCONVERT_COORDINATE_X(vPos.x)

        fLength = sqrt( (vPos.x - fXPos)*(vPos.x - fXPos) + (vPos.y - fYPos)*(vPos.y - fYPos) + (vPos.z - fZPos)*(vPos.z - fZPos) )
        if fMaxDistance < fLength:
            mapDelSound[it.first] = it.second

    it_del = mapDelSound.begin()
    while True:  # was: for(; it_del != mapDelSound.end() ; ++it_del)  TODO(snake): figure out what this loop does
        pSound = it_del.second

        GetFadeInOut().StopImmediately(pSound.m_pFMODChannel, dFADE_STOP_FLAG_NOT_NOTIFY)

        pSound.m_pFMODChannel.stop()
        pSound.m_pFMODChannel = None

        pSound.m_pFMODSound.release()
        pSound.m_pFMODSound = None

        m_mapGroup.erase(pSound.m_hHandle)

        StoreSleepingSound(pSound)

def StoreReleasedSound(self, pSound) -> None:
    pSound.m_eState = SPS_SLEEP
    m_mapReleasedSound[pSound.m_hHandle] = pSound

def StoreSleepingSound(self, pSound) -> None:
    pSound.m_eState = SPS_SLEEP
    m_mapSleepingSound[pSound.m_hHandle] = pSound

def DelSleepingSound(self, hHandle) -> None:
    it = m_mapSleepingSound.find(hHandle)
    if it != m_mapSleepingSound.end():
        pSound = it.second
        pSound.Release()

        m_mapSleepingSound.erase(it)

def DelReleasedSound(self, hHandle) -> None:
    # 만약 soundHandle이 강제종료되어 다시 플레이되길 기다리는 오브젝트 뮤직이라면 삭제한다.
    it = m_mapReleasedSound.find(hHandle)
    if it != m_mapReleasedSound.end():
        pSound = it.second
        pSound.Release()

        m_mapReleasedSound.erase(it)

def GetReleasedSoundbyPriority(self) -> "CNtlSound":
    it = m_mapReleasedSound.begin()

    if it != m_mapReleasedSound.end():
        pSound = it.second
        return pSound

    return None

def SuccessRelay(self) -> None:
    it = m_mapReleasedSound.begin()

    if it != m_mapReleasedSound.end():
        m_mapReleasedSound.erase(it)

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CNtlBGMGroup::HandleEvents")

    if msg.Id == g_EventSoundReleaseObjectGroup:
        for it in range(m_mapReleasedSound.begin(), m_mapReleasedSound.end()):
            pSound = (*it).second
            pSound.Release()
        m_mapReleasedSound.clear()


        for it in range(m_mapSleepingSound.begin(), m_mapSleepingSound.end()):
            pSound = (*it).second
            pSound.Release()
        m_mapSleepingSound.clear()


        it = m_mapGroup.begin()
        while True:  # was: for(; it != m_mapGroup.end() ; ++it)  TODO(snake): figure out what this loop does
            pSound = it.second
            pSound.Release()
        m_mapGroup.clear()

    NTL_RETURNVOID()
