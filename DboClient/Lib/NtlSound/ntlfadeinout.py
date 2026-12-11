# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/ntlfadeinout.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/ntlfadeinout.cpp` (216 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlFadeInOut import *  # noqa: F403 (it is fine)

from NtlSoundEvent import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)
from NtlSound import *  # noqa: F403 (it is fine)
from NtlChannelGroup import *  # noqa: F403 (it is fine)

from NtlSoundGlobal import *  # noqa: F403 (it is fine)

CNtlFadeInOut* CNtlFadeInOut.m_pInstance = None

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self) -> "bool":
    NTL_FUNCTION("CNtlFadeInOut::CreateInstance")

    if m_pInstance:
        NTL_ASSERT(m_pInstance, "CNtlFadeInOut::CreateInstance, instance already exist")
        NTL_RETURN(False)

    m_pInstance = NTL_NEW CNtlFadeInOut

    m_pInstance.LinkMsg(g_EventSoundReleaseSound)

    NTL_RETURN(True)

def DestroyInstance(self) -> None:
    NTL_FUNCTION("CNtlFadeInOut::DestroyInstance")

    if not m_pInstance:
        NTL_RETURNVOID()

    m_pInstance.UnLinkMsg(g_EventSoundReleaseSound)

    NTL_DELETE(m_pInstance)

    NTL_RETURNVOID()

def FadeIn(self, pSound, fDestVolume, ulTime) -> None:
    if not pSound:
        return

    if ulTime < 0:
        return

    if fDestVolume <= pSound.m_tVolume.fFadeVolume:
        return

    if pSound.m_pFMODChannel:
        pSound.m_pFMODChannel.setVolumeRamp(True)

        unsigned long long parentclock
        pSound.m_pFMODChannel.getDSPClock(None, parentclock)


        sampleRate: "int" = None
        CNtlSoundGlobal.m_pFMODSystem.getSoftwareFormat(sampleRate, 0, 0)
        unsigned long long fadeDuration = (ulTime * sampleRate) / 1000

        # Schedule the volume ramp
        pSound.m_pFMODChannel.addFadePoint(parentclock, pSound.m_tVolume.fFadeVolume)
        pSound.m_pFMODChannel.addFadePoint(parentclock + fadeDuration, fDestVolume)

        pSound.m_eState = SPS_PLAY_FADE_IN
        pSound.SetFadeVolume(fDestVolume)
        pSound.SetVolume_FadeInit()

def FadeIn(self, pChannelGroup, fDestVolume, ulTime) -> None:
    if not pChannelGroup:
        return

    if ulTime < 0:
        return

    pNtlVolume = pChannelGroup.GetNtlVolume()
    if fDestVolume <= pNtlVolume.fFadeVolume:
        return

    pFMODChannelGroup = pChannelGroup.GetFMODChannelGroup()
    if pFMODChannelGroup:
        pFMODChannelGroup.setVolumeRamp(True)

        unsigned long long parentclock
        pFMODChannelGroup.getDSPClock(None, parentclock)

        sampleRate: "int" = None
        CNtlSoundGlobal.m_pFMODSystem.getSoftwareFormat(sampleRate, 0, 0)
        unsigned long long fadeDuration = (ulTime * sampleRate * 4) / 1000

        # Schedule the volume ramp
        pFMODChannelGroup.addFadePoint(parentclock, pNtlVolume.fFadeVolume)
        pFMODChannelGroup.addFadePoint(parentclock + fadeDuration, fDestVolume)

        pChannelGroup.SetFadeVolume(fDestVolume)
        pChannelGroup.SetVolume_FadeInit()


def FadeOut(self, pSound, fDestVolume, ulTime) -> None:
    if not pSound:
        return

    if ulTime < 0:
        return

    if fDestVolume >= pSound.m_tVolume.fFadeVolume:
        return

    if pSound.m_pFMODChannel:
        # Enable volume ramping
        pSound.m_pFMODChannel.setVolumeRamp(True)

        unsigned long long parentclock
        result = pSound.m_pFMODChannel.getDSPClock(None, parentclock)

        sampleRate: "int" = None
        CNtlSoundGlobal.m_pFMODSystem.getSoftwareFormat(sampleRate, 0, 0)
        unsigned long long fadeDuration = (ulTime * sampleRate) / 1000

        # Schedule the volume ramp
        pSound.m_pFMODChannel.addFadePoint(parentclock, pSound.m_tVolume.fFadeVolume)
        pSound.m_pFMODChannel.addFadePoint(parentclock + fadeDuration, fDestVolume)

        pSound.m_eState = SPS_PLAY_FADE_OUT
        pSound.SetFadeVolume(fDestVolume)

def FadeOut(self, pChannelGroup, fDestVolume, ulTime) -> None:
    if not pChannelGroup:
        return

    if ulTime < 0:
        return

    pNtlVolume = pChannelGroup.GetNtlVolume()
    if fDestVolume >= pNtlVolume.fFadeVolume:
        return

    pFMODChannelGroup = pChannelGroup.GetFMODChannelGroup()
    if pFMODChannelGroup:
        pFMODChannelGroup.setVolumeRamp(True)

        unsigned long long parentclock
        result = pFMODChannelGroup.getDSPClock(None, parentclock)

        sampleRate: "int" = None
        CNtlSoundGlobal.m_pFMODSystem.getSoftwareFormat(sampleRate, 0, 0)
        unsigned long long fadeDuration = (ulTime * sampleRate) / 1000

        # Schedule the volume ramp
        pFMODChannelGroup.addFadePoint(parentclock, pNtlVolume.fFadeVolume)
        pFMODChannelGroup.addFadePoint(parentclock + fadeDuration, fDestVolume)
        pChannelGroup.SetFadeVolume(fDestVolume)

def StopImmediately(self, m_pFMODChannel, byFlag=0 */) -> None:
    if m_pFMODChannel:
        m_pFMODChannel.setVolume(0.0)
        m_pFMODChannel.stop()

def StopImmediately(self, pChannelGroup, byFlag=0 */) -> None:
    pFMODChannelGroup = pChannelGroup.GetFMODChannelGroup()
    if pFMODChannelGroup:
        pFMODChannelGroup.setVolume(0.0)
        pFMODChannelGroup.stop()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CNtlFadeInOut::HandleEvents")

    if msg.Id == g_EventSoundReleaseSound:
        pReleasingSound = CNtlSound(msg.pData)
        if pReleasingSound and pReleasingSound.m_pFMODChannel:
            pReleasingSound.m_pFMODChannel.setVolume(0.0)
            pReleasingSound.m_pFMODChannel.stop()

    NTL_RETURNVOID()
