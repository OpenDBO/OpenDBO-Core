# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlWeatherGroup.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlWeatherGroup.cpp` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlWeatherGroup import *  # noqa: F403 (it is fine)

from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)
from NtlSoundGlobal import *  # noqa: F403 (it is fine)
from NtlFadeInOut import *  # noqa: F403 (it is fine)
from NtlSound import *  # noqa: F403 (it is fine)

def __init__(self, eGroup):
    super().__init__()  # was a C++ initializer list: CNtlChannelGroup(eGroup)
    ,m_hRecoverySoundHandle(INVALID_SOUND_HANDLE)
    LinkMsg(g_EventSoundFinishFade)

def __del__(self):
    UnLinkMsg(g_EventSoundFinishFade)
    Destory()

def StoreSound(self, pSound, pParameta) -> "eStoreResult":
    GetFadeInOut().FadeIn(pSound, 1.0, dBGM_FADE_OUT_TIME)
    return CNtlChannelGroup.StoreSound(pSound, pParameta)

def Stop(self, hHandle) -> "bool":
    it = m_mapGroup.find(hHandle)
    if it != m_mapGroup.end():
        pSound = it.second
        GetFadeInOut().FadeOut(pSound, 0.0, dBGM_FADE_OUT_TIME)
        return True

    return False

def StopGroup(self) -> None:
    it = m_mapGroup.begin()
    while True:  # was: for(; it != m_mapGroup.end() ; ++it)  TODO(snake): figure out what this loop does
        pSound = it.second
        GetFadeInOut().FadeOut(pSound, 0.0, dBGM_FADE_OUT_TIME)

def CanPlay(self, pcName) -> "int":
    if not pcName:
        return SOUNDRESULT_EMPTY_FILENAME

    it = m_mapGroup.begin()
    while True:  # was: for(; it != m_mapGroup.end() ; ++it)  TODO(snake): figure out what this loop does
        pSound = it.second
        if pSound and pSound.m_strName.c_str():
            if strcmp(pSound.m_strName.c_str(), pcName) == 0:
                # Fade out되어 사라지는 중이면 다시 Fade in 시킨다
                if pSound.m_eState == SPS_PLAY_FADE_OUT:
                    GetFadeInOut().StopImmediately(pSound.m_pFMODChannel, dFADE_STOP_FLAG_NOT_NOTIFY)
                    GetFadeInOut().FadeIn(pSound, 1.0, dBGM_FADE_OUT_TIME)

                    m_hRecoverySoundHandle = pSound.m_hHandle

                    return SOUNDRESULT_RECOVERY_FROM_FADE_OUT
                else:
                    return SOUNDRESULT_ALREADY_PLAY_SAME_SOUND

    return SOUNDRESULT_OK

def GetRecoverySoundHandle(self) -> "SOUND_HANDLE":
    return m_hRecoverySoundHandle

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CNtlWeatherGroup::HandleEvents")

    if msg.Id == g_EventSoundFinishFade:
        # Handle the event based on the new logic
        # Since sFadeInOut is no longer used, we need to adapt the logic accordingly
        # Assuming we have a way to identify the sound/channel that finished fading

        # Example logic (you may need to adapt this based on your actual requirements):
        pSound = CNtlSound(msg.pData)

        if pSound:
            it = m_mapGroup.begin()
            while True:  # was: for(; it != m_mapGroup.end(); ++it)  TODO(snake): figure out what this loop does
                if pSound.m_hHandle == (*it.second).m_hHandle:
                    if pSound.m_hHandle == m_hRecoverySoundHandle:
                        m_hRecoverySoundHandle = INVALID_SOUND_HANDLE
                        break
                    else:
                        if pSound.m_eState == SPS_PLAY_FADE_OUT:
                            CNtlChannelGroup.Stop(it.first)

                        break
