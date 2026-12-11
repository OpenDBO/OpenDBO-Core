# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundEventHandler.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundEventHandler.cpp` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlSoundEventHandler import *  # noqa: F403 (it is fine)

from NtlSound import *  # noqa: F403 (it is fine)
from NtlSoundEvent import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlBGMGroup import *  # noqa: F403 (it is fine)
from NtlFadeInOut import *  # noqa: F403 (it is fine)
from NtlSoundGlobal import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSoundEventHandler::Create")

    RegisterMsg(g_EventSoundReleaseSound, "g_EventSoundReleaseSoundStr", "g_EventSoundReleaseSound")
    RegisterMsg(g_EventSoundFinishFade, "g_EventSoundFinishFadeStr", "g_EventSoundFinishFade")
    RegisterMsg(g_EventSoundEventMusic, "g_EventSoundEventMusic", "g_EventSoundEventMusic")
    RegisterMsg(g_EventSoundRestTime, "g_EventSoundRestTime", "g_EventSoundRestTime")
    RegisterMsg(g_EventSoundKnockdown, "g_EventSoundKnockdown", "g_EventSoundKnockdown")
    RegisterMsg(g_EventSoundMinMaxRate, "g_EventSoundMinMaxRate", "g_EventSoundMinMaxRate")
    RegisterMsg(g_EventSoundAddListRangeBGM, "g_EventSoundAddListRangeBGM", "g_EventSoundAddRangeBGM")
    RegisterMsg(g_EventSoundDelListRangeBGM, "g_EventSoundDelListRangeBGM", "g_EventSoundDelRangeBGM")
    RegisterMsg(g_EventSoundChangeListRangeBGM, "g_EventSoundChangeListRangeBGM", "g_EventSoundChangeRangeBGM")
    RegisterMsg(g_EventSoundAddListShareBGM, "g_EventSoundAddListShareBGM", "g_EventSoundAddListShareBGM")
    RegisterMsg(g_EventSoundDeleteAllListShareBGM, "g_EventSoundDeleteAllListShareBGM", "g_EventSoundDeleteAllListShareBGM")
    RegisterMsg(g_EventSoundShareBGMPlayRate, "g_EventSoundShareBGMPlayRate", "g_EventSoundShareBGMPlayRate")
    RegisterMsg(g_EventSoundReleaseObjectGroup, "g_EventSoundReleaseObjectGroup", "g_EventSoundReleaseObjectGroup")

    LinkMsg(g_EventSoundEventMusic)
    LinkMsg(g_EventSoundKnockdown)
    LinkMsg(g_EventSoundMinMaxRate)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSoundEventHandler::Destroy")

    UnLinkMsg(g_EventSoundEventMusic)
    UnLinkMsg(g_EventSoundKnockdown)
    UnLinkMsg(g_EventSoundMinMaxRate)

    UnRegisterMsg(g_EventSoundReleaseSound)
    UnRegisterMsg(g_EventSoundFinishFade)
    UnRegisterMsg(g_EventSoundEventMusic)
    UnRegisterMsg(g_EventSoundRestTime)
    UnRegisterMsg(g_EventSoundKnockdown)
    UnRegisterMsg(g_EventSoundMinMaxRate)
    UnRegisterMsg(g_EventSoundAddListRangeBGM)
    UnRegisterMsg(g_EventSoundDelListRangeBGM)
    UnRegisterMsg(g_EventSoundChangeListRangeBGM)
    UnRegisterMsg(g_EventSoundAddListShareBGM)
    UnRegisterMsg(g_EventSoundDeleteAllListShareBGM)
    UnRegisterMsg(g_EventSoundShareBGMPlayRate)
    UnRegisterMsg(g_EventSoundReleaseObjectGroup)

    NTL_RETURNVOID()

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSoundEventHandler::HandleEvents")

    if not GetSoundManager().IsUsableSound():
        NTL_RETURNVOID()

    if pMsg.Id == g_EventSoundEventMusic:
        pEvent = SNtlEeventMusic(pMsg.pData)
        pChannelGroup = GetSoundManager().GetChannelGroup(CHANNEL_GROUP_BGM)
        pFadeInOut = GetFadeInOut()

        match pEvent.byType:
            case EVENT_MUSIC_EVENT_MUSIC_HAD_PLAY:
                pFadeInOut.StopImmediately(pChannelGroup, dFADE_STOP_FLAG_NOT_NOTIFY)
            pFadeInOut.FadeOut(pChannelGroup, 0., 3000)
            break
            case EVENT_MUSIC_ALL_EVENT_MUSIC_FINISH:
                pFadeInOut.StopImmediately(pChannelGroup, dFADE_STOP_FLAG_NOT_NOTIFY)
            pFadeInOut.FadeIn(pChannelGroup, 1., 3000)
            break
            case EVENT_MUSIC_VOLUME_DOWN_BECAUSE_MOVIE_PLAY:
                CNtlSoundGlobal.m_tMasterVolume.fWhenMoviePlayVolume = 0.
            GetSoundManager().SetMasterVolume(CNtlSoundGlobal.m_tMasterVolume.fMainVolume)
            break
            case EVENT_MUSIC_VOLUME_UP_BECAUSE_MOVIE_PLAY:
                CNtlSoundGlobal.m_tMasterVolume.fWhenMoviePlayVolume = 1.
            GetSoundManager().SetMasterVolume(CNtlSoundGlobal.m_tMasterVolume.fMainVolume)
            break
    elif pMsg.Id == g_EventSoundKnockdown:
        pEvent = SNtlEventKnockdown(pMsg.pData)

        for i in range(0, NUM_CHANNEL_GROUP):
            if pEvent.bKnockdown:
                GetSoundManager().GetChannelGroup(i).SetPitch_SlowMotionRate(0.7)
            else:
                GetSoundManager().GetChannelGroup(i).SetPitch_InitSlowMotionRate()
    elif pMsg.Id == g_EventSoundMinMaxRate:
        pEvent = SNtlEventMinMaxRate(pMsg.pData)

        CNtlSoundGlobal.m_fMinMaxRate = pEvent.fMinMaxRate

        for hHandle in CNtlSoundGlobal.m_setPlayingSoundHandle:
            pSound = GetSoundManager().GetSound(hHandle)
            if not pSound:
                continue

            pSound.SetMinMax(pSound.m_tMinMax.fMin, pSound.m_tMinMax.fMax)

    NTL_RETURNVOID()
