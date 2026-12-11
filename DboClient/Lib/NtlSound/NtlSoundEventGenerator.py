# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundEventGenerator.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundEventGenerator.cpp` (207 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

from NtlEventQueue import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)
from NtlSoundEvent import *  # noqa: F403 (it is fine)
from NtlSound import *  # noqa: F403 (it is fine)
from NtlFadeInOut import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)

def SendReleaseSound(self, pSound) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundReleaseSound
    msg.pData = void( pSound )
    _SendMsg( msg )

def SendFinishFade(self, fadeInOut) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundFinishFade
    msg.pData = void( fadeInOut )
    _SendMsg( msg )


def SendDSPEvent(self, byType) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    data: "SNtlEventDSP" = None
    data.byType = byType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundDSP
    msg.pData = void( data )
    _SendMsg( msg )

def SendEventMusic(self, byType) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    data: "SNtlEeventMusic" = None
    data.byType = byType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundEventMusic
    msg.pData = void( data )
    _SendMsg( msg )

def SendMusicRestItem(self, byChannelGroup, fRestTime, byBGMType=BGM_TYPE_LOCAL_THEME */) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    data: "SNtlEventMusicRestTime" = None
    data.byChannelGroup = byChannelGroup
    data.fRestTime = fRestTime
    data.byBGMType = byBGMType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundRestTime
    msg.pData = void( data )
    _SendMsg( msg )

def SendKnockdown(self, bKnockdown) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    data: "SNtlEventKnockdown" = None
    data.bKnockdown = bKnockdown

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundKnockdown
    msg.pData = void( data )
    _SendMsg( msg )

def SendMinMaxRate(self, fMinMaxRate) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    data: "SNtlEventMinMaxRate" = None
    data.fMinMaxRate = fMinMaxRate

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundMinMaxRate
    msg.pData = void( data )
    _SendMsg( msg )

def SendRangeBGM_AddList(self, phResultHandle, pcFileName, fRadius, pPosition) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    data: "SNtlEventAddListRangeBGM" = None
    data.phResultHandle = phResultHandle
    data.pcFileName = pcFileName
    data.fRadius = fRadius
    data.pPosition = pPosition

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundAddListRangeBGM
    msg.pData = void( data )
    _SendMsg( msg )

def SendRangeBGM_DelList(self, hSound) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    data: "SNtlEventDelListRangeBGM" = None
    data.hSound = hSound

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundDelListRangeBGM
    msg.pData = void( hSound )
    _SendMsg( msg )

def SendRangeBGM_ChangeParam(self, hSound, pcFileName, fRadius, pPosition) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    data: "SNtlEventRangeBGMChangeParam" = None
    data.hSound = hSound
    data.pcFileName = pcFileName
    data.fRadius = fRadius
    data.pPosition = pPosition

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundChangeListRangeBGM
    msg.pData = void( data )
    _SendMsg( msg )

def SendShareBGM_AddList(self, pcFileName) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    if not pcFileName:
        return

    data: "SNtlEventAddListShareBGM" = None
    data.pcFileName = pcFileName

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundAddListShareBGM
    msg.pData = void( data )
    _SendMsg( msg )

def SendShareBGM_DeleteAllList(self) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundDeleteAllListShareBGM
    msg.pData = None
    _SendMsg( msg )

def SendShareBGM_PlayRate(self, fRate) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    data: "SNtlEventShareBGMPlayRate" = None
    data.fPlayRate = fRate

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundShareBGMPlayRate
    msg.pData = void( data )
    _SendMsg( msg )

def SendReleaseObjectGroup(self) -> None:
    if GetSoundManager().IsUsableSound() == False:
        return

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSoundReleaseObjectGroup
    msg.pData = None
    _SendMsg( msg )
