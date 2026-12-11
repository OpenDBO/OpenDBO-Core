# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/fmod/fmod_cpp_wrapper.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/fmod/fmod_cpp_wrapper.cpp` (275 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# fmod_cpp_wrapper.cpp
#
# Thin forwarding implementations for FMOD C++ class methods that were
# previously linked from the static fmod_vc.lib. Each method simply
# calls the corresponding C API function from fmod.dll.
#
# This file is needed because fmod.hpp declares these methods as
# non-inline (implementations lived in the static lib), but we now
# link dynamically against the DLL which only exports the C API.

from fmod import *  # noqa: F403 (it is fine)

from FMOD import *

# ==================== System ====================

def init(self, maxchannels, flags, extradriverdata) -> "FMOD_RESULT":
    return FMOD_System_Init(self, maxchannels, flags, extradriverdata)

def close(self) -> "FMOD_RESULT":
    return FMOD_System_Close(self)

def update(self) -> "FMOD_RESULT":
    return FMOD_System_Update(self)

def release(self) -> "FMOD_RESULT":
    return FMOD_System_Release(self)

def getVersion(self, version) -> "FMOD_RESULT":
    return FMOD_System_GetVersion(self, version)

def getChannelsPlaying(self, channels, realchannels) -> "FMOD_RESULT":
    return FMOD_System_GetChannelsPlaying(self, channels, realchannels)

def getMasterChannelGroup(self, channelgroup) -> "FMOD_RESULT":
    return FMOD_System_GetMasterChannelGroup(self, channelgroup)

def getSoftwareFormat(self, samplerate, speakermode, numrawchannels) -> "FMOD_RESULT":
    return FMOD_System_GetSoftwareFormat(self, samplerate, speakermode, numrawchannels)

def get3DListenerAttributes(self, listener, pos, vel, forward, up) -> "FMOD_RESULT":
    return FMOD_System_Get3DListenerAttributes(self, listener, pos, vel, forward, up)

def set3DListenerAttributes(self, listener, pos, vel, forward, up) -> "FMOD_RESULT":
    return FMOD_System_Set3DListenerAttributes(self, listener, pos, vel, forward, up)

def set3DSettings(self, dopplerscale, distancefactor, rolloffscale) -> "FMOD_RESULT":
    return FMOD_System_Set3DSettings(self, dopplerscale, distancefactor, rolloffscale)

def setStreamBufferSize(self, filebuffersize, filebuffersizetype) -> "FMOD_RESULT":
    return FMOD_System_SetStreamBufferSize(self, filebuffersize, filebuffersizetype)

def createSound(self, name_or_data, mode, exinfo, sound) -> "FMOD_RESULT":
    return FMOD_System_CreateSound(self, name_or_data, mode, exinfo, sound)

def createStream(self, name_or_data, mode, exinfo, sound) -> "FMOD_RESULT":
    return FMOD_System_CreateStream(self, name_or_data, mode, exinfo, sound)

def createDSPByType(self, type, dsp) -> "FMOD_RESULT":
    return FMOD_System_CreateDSPByType(self, type, dsp)

def createChannelGroup(self, name, channelgroup) -> "FMOD_RESULT":
    return FMOD_System_CreateChannelGroup(self, name, channelgroup)

def playSound(self, sound, channelgroup, paused, channel) -> "FMOD_RESULT":
    return FMOD_System_PlaySound(self, sound, channelgroup, paused, channel)

# ==================== Sound ====================

def getMode(self, mode) -> "FMOD_RESULT":
    return FMOD_Sound_GetMode(self, mode)

def setMode(self, mode) -> "FMOD_RESULT":
    return FMOD_Sound_SetMode(self, mode)

def release(self) -> "FMOD_RESULT":
    return FMOD_Sound_Release(self)

# ==================== Channel ====================

def getPosition(self, position, postype) -> "FMOD_RESULT":
    return FMOD_Channel_GetPosition(self, position, postype)

def setChannelGroup(self, channelgroup) -> "FMOD_RESULT":
    return FMOD_Channel_SetChannelGroup(self, channelgroup)

# ==================== ChannelControl ====================
# All ChannelControl C++ methods forward to FMOD_Channel_* C API.

def stop(self) -> "FMOD_RESULT":
    return FMOD_Channel_Stop(self)

def setVolume(self, volume) -> "FMOD_RESULT":
    return FMOD_Channel_SetVolume(self, volume)

def setVolumeRamp(self, ramp) -> "FMOD_RESULT":
    return FMOD_Channel_SetVolumeRamp(self, ramp ? 1 : 0)

def setPitch(self, pitch) -> "FMOD_RESULT":
    return FMOD_Channel_SetPitch(self, pitch)

def setMute(self, mute) -> "FMOD_RESULT":
    return FMOD_Channel_SetMute(self, mute ? 1 : 0)

def setPaused(self, paused) -> "FMOD_RESULT":
    return FMOD_Channel_SetPaused(self, paused ? 1 : 0)

def getMute(self, mute) -> "FMOD_RESULT":
    m = 0
    r = FMOD_Channel_GetMute(self, m)
    *mute = m != 0
    return r

def isPlaying(self, isplaying) -> "FMOD_RESULT":
    p = 0
    r = FMOD_Channel_IsPlaying(self, p)
    *isplaying = p != 0
    return r

def getMode(self, mode) -> "FMOD_RESULT":
    return FMOD_Channel_GetMode(self, mode)

def getDSPClock(self, dspclock, parentclock) -> "FMOD_RESULT":
    return FMOD_Channel_GetDSPClock(self, dspclock, parentclock)

def addFadePoint(self, dspclock, volume) -> "FMOD_RESULT":
    return FMOD_Channel_AddFadePoint(self, dspclock, volume)

def get3DAttributes(self, pos, vel) -> "FMOD_RESULT":
    return FMOD_Channel_Get3DAttributes(self, pos, vel)

def set3DAttributes(self, pos, vel) -> "FMOD_RESULT":
    return FMOD_Channel_Set3DAttributes(self, pos, vel)

def get3DMinMaxDistance(self, min, max) -> "FMOD_RESULT":
    return FMOD_Channel_Get3DMinMaxDistance(self, min, max)

def set3DMinMaxDistance(self, min, max) -> "FMOD_RESULT":
    return FMOD_Channel_Set3DMinMaxDistance(self, min, max)

def getNumDSPs(self, numdsps) -> "FMOD_RESULT":
    return FMOD_Channel_GetNumDSPs(self, numdsps)

def addDSP(self, index, dsp) -> "FMOD_RESULT":
    return FMOD_Channel_AddDSP(self, index, dsp)

def getDSP(self, index, dsp) -> "FMOD_RESULT":
    return FMOD_Channel_GetDSP(self, index, dsp)

def removeDSP(self, dsp) -> "FMOD_RESULT":
    return FMOD_Channel_RemoveDSP(self, dsp)

# ==================== ChannelGroup ====================

def getNumChannels(self, numchannels) -> "FMOD_RESULT":
    return FMOD_ChannelGroup_GetNumChannels(self, numchannels)

def getName(self, name, namelen) -> "FMOD_RESULT":
    return FMOD_ChannelGroup_GetName(self, name, namelen)

def release(self) -> "FMOD_RESULT":
    return FMOD_ChannelGroup_Release(self)

def addGroup(self, group, propagatedspclock, connection) -> "FMOD_RESULT":
    return FMOD_ChannelGroup_AddGroup(self, group, propagatedspclock ? 1 : 0, connection)

# ==================== DSP ====================

def getType(self, type) -> "FMOD_RESULT":
    return FMOD_DSP_GetType(self, type)

def release(self) -> "FMOD_RESULT":
    return FMOD_DSP_Release(self)

def setActive(self, active) -> "FMOD_RESULT":
    return FMOD_DSP_SetActive(self, active ? 1 : 0)
