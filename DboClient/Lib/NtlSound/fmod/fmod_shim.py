# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/fmod/fmod_shim.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/fmod/fmod_shim.cpp` (452 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import windows  # surely this is on PyPI
DLL_EXPORTS = True
from fmod import *  # noqa: F403 (it is fine)

# Auto-generated x86 shim: forwards decorated stdcall C API to the custom fmod.dll exports.
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    g_hFmod = None
    def EnsureFmod() -> None:
        if (not g_hFmod) g_hFmod = LoadLibraryA("fmod.dll")

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_Create)(FMOD_SYSTEM **system, unsigned int headerversion)
    g_pFMOD_System_Create = None
    def InitFMOD_System_Create() -> None:
        if (not g_pFMOD_System_Create) { EnsureFmod()
        g_pFMOD_System_Create = GetProcAddress(g_hFmod, "FMOD_System_Create")
        }
    def FMOD_System_Create(system, headerversion) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_Create:
            InitFMOD_System_Create()
        return g_pFMOD_System_Create(system, headerversion)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_Init)(FMOD_SYSTEM *system, int maxchannels, FMOD_INITFLAGS flags, void *extradriverdata)
    g_pFMOD_System_Init = None
    def InitFMOD_System_Init() -> None:
        if (not g_pFMOD_System_Init) { EnsureFmod()
        g_pFMOD_System_Init = GetProcAddress(g_hFmod, "FMOD_System_Init")
        }
    def FMOD_System_Init(system, maxchannels, flags, extradriverdata) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_Init:
            InitFMOD_System_Init()
        return g_pFMOD_System_Init(system, maxchannels, flags, extradriverdata)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_Close)(FMOD_SYSTEM *system)
    g_pFMOD_System_Close = None
    def InitFMOD_System_Close() -> None:
        if (not g_pFMOD_System_Close) { EnsureFmod()
        g_pFMOD_System_Close = GetProcAddress(g_hFmod, "FMOD_System_Close")
        }
    def FMOD_System_Close(system) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_Close:
            InitFMOD_System_Close()
        return g_pFMOD_System_Close(system)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_Update)(FMOD_SYSTEM *system)
    g_pFMOD_System_Update = None
    def InitFMOD_System_Update() -> None:
        if (not g_pFMOD_System_Update) { EnsureFmod()
        g_pFMOD_System_Update = GetProcAddress(g_hFmod, "FMOD_System_Update")
        }
    def FMOD_System_Update(system) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_Update:
            InitFMOD_System_Update()
        return g_pFMOD_System_Update(system)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_Release)(FMOD_SYSTEM *system)
    g_pFMOD_System_Release = None
    def InitFMOD_System_Release() -> None:
        if (not g_pFMOD_System_Release) { EnsureFmod()
        g_pFMOD_System_Release = GetProcAddress(g_hFmod, "FMOD_System_Release")
        }
    def FMOD_System_Release(system) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_Release:
            InitFMOD_System_Release()
        return g_pFMOD_System_Release(system)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_GetVersion)(FMOD_SYSTEM *system, unsigned int *version)
    g_pFMOD_System_GetVersion = None
    def InitFMOD_System_GetVersion() -> None:
        if (not g_pFMOD_System_GetVersion) { EnsureFmod()
        g_pFMOD_System_GetVersion = GetProcAddress(g_hFmod, "FMOD_System_GetVersion")
        }
    def FMOD_System_GetVersion(system, version) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_GetVersion:
            InitFMOD_System_GetVersion()
        return g_pFMOD_System_GetVersion(system, version)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_GetChannelsPlaying)(FMOD_SYSTEM *system, int *channels, int *realchannels)
    g_pFMOD_System_GetChannelsPlaying = None
    def InitFMOD_System_GetChannelsPlaying() -> None:
        if (not g_pFMOD_System_GetChannelsPlaying) { EnsureFmod()
        g_pFMOD_System_GetChannelsPlaying = GetProcAddress(g_hFmod, "FMOD_System_GetChannelsPlaying")
        }
    def FMOD_System_GetChannelsPlaying(system, channels, realchannels) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_GetChannelsPlaying:
            InitFMOD_System_GetChannelsPlaying()
        return g_pFMOD_System_GetChannelsPlaying(system, channels, realchannels)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_GetMasterChannelGroup)(FMOD_SYSTEM *system, FMOD_CHANNELGROUP **channelgroup)
    g_pFMOD_System_GetMasterChannelGroup = None
    def InitFMOD_System_GetMasterChannelGroup() -> None:
        if (not g_pFMOD_System_GetMasterChannelGroup) { EnsureFmod()
        g_pFMOD_System_GetMasterChannelGroup = GetProcAddress(g_hFmod, "FMOD_System_GetMasterChannelGroup")
        }
    def FMOD_System_GetMasterChannelGroup(system, channelgroup) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_GetMasterChannelGroup:
            InitFMOD_System_GetMasterChannelGroup()
        return g_pFMOD_System_GetMasterChannelGroup(system, channelgroup)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_GetSoftwareFormat)(FMOD_SYSTEM *system, int *samplerate, FMOD_SPEAKERMODE *speakermode, int *numrawspeakers)
    g_pFMOD_System_GetSoftwareFormat = None
    def InitFMOD_System_GetSoftwareFormat() -> None:
        if (not g_pFMOD_System_GetSoftwareFormat) { EnsureFmod()
        g_pFMOD_System_GetSoftwareFormat = GetProcAddress(g_hFmod, "FMOD_System_GetSoftwareFormat")
        }
    def FMOD_System_GetSoftwareFormat(system, samplerate, speakermode, numrawspeakers) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_GetSoftwareFormat:
            InitFMOD_System_GetSoftwareFormat()
        return g_pFMOD_System_GetSoftwareFormat(system, samplerate, speakermode, numrawspeakers)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_Get3DListenerAttributes)(FMOD_SYSTEM *system, int listener, FMOD_VECTOR *pos, FMOD_VECTOR *vel, FMOD_VECTOR *forward, FMOD_VECTOR *up)
    g_pFMOD_System_Get3DListenerAttributes = None
    def InitFMOD_System_Get3DListenerAttributes() -> None:
        if (not g_pFMOD_System_Get3DListenerAttributes) { EnsureFmod()
        g_pFMOD_System_Get3DListenerAttributes = GetProcAddress(g_hFmod, "FMOD_System_Get3DListenerAttributes")
        }
    def FMOD_System_Get3DListenerAttributes(system, listener, pos, vel, forward, up) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_Get3DListenerAttributes:
            InitFMOD_System_Get3DListenerAttributes()
        return g_pFMOD_System_Get3DListenerAttributes(system, listener, pos, vel, forward, up)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_Set3DListenerAttributes)(FMOD_SYSTEM *system, int listener, const FMOD_VECTOR *pos, const FMOD_VECTOR *vel, const FMOD_VECTOR *forward, const FMOD_VECTOR *up)
    g_pFMOD_System_Set3DListenerAttributes = None
    def InitFMOD_System_Set3DListenerAttributes() -> None:
        if (not g_pFMOD_System_Set3DListenerAttributes) { EnsureFmod()
        g_pFMOD_System_Set3DListenerAttributes = GetProcAddress(g_hFmod, "FMOD_System_Set3DListenerAttributes")
        }
    def FMOD_System_Set3DListenerAttributes(system, listener, pos, vel, forward, up) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_Set3DListenerAttributes:
            InitFMOD_System_Set3DListenerAttributes()
        return g_pFMOD_System_Set3DListenerAttributes(system, listener, pos, vel, forward, up)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_Set3DSettings)(FMOD_SYSTEM *system, float dopplerscale, float distancefactor, float rolloffscale)
    g_pFMOD_System_Set3DSettings = None
    def InitFMOD_System_Set3DSettings() -> None:
        if (not g_pFMOD_System_Set3DSettings) { EnsureFmod()
        g_pFMOD_System_Set3DSettings = GetProcAddress(g_hFmod, "FMOD_System_Set3DSettings")
        }
    def FMOD_System_Set3DSettings(system, dopplerscale, distancefactor, rolloffscale) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_Set3DSettings:
            InitFMOD_System_Set3DSettings()
        return g_pFMOD_System_Set3DSettings(system, dopplerscale, distancefactor, rolloffscale)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_SetStreamBufferSize)(FMOD_SYSTEM *system, unsigned int filebuffersize, FMOD_TIMEUNIT filebuffersizetype)
    g_pFMOD_System_SetStreamBufferSize = None
    def InitFMOD_System_SetStreamBufferSize() -> None:
        if (not g_pFMOD_System_SetStreamBufferSize) { EnsureFmod()
        g_pFMOD_System_SetStreamBufferSize = GetProcAddress(g_hFmod, "FMOD_System_SetStreamBufferSize")
        }
    def FMOD_System_SetStreamBufferSize(system, filebuffersize, filebuffersizetype) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_SetStreamBufferSize:
            InitFMOD_System_SetStreamBufferSize()
        return g_pFMOD_System_SetStreamBufferSize(system, filebuffersize, filebuffersizetype)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_CreateSound)(FMOD_SYSTEM *system, const char *name_or_data, FMOD_MODE mode, FMOD_CREATESOUNDEXINFO *exinfo, FMOD_SOUND **sound)
    g_pFMOD_System_CreateSound = None
    def InitFMOD_System_CreateSound() -> None:
        if (not g_pFMOD_System_CreateSound) { EnsureFmod()
        g_pFMOD_System_CreateSound = GetProcAddress(g_hFmod, "FMOD_System_CreateSound")
        }
    def FMOD_System_CreateSound(system, name_or_data, mode, exinfo, sound) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_CreateSound:
            InitFMOD_System_CreateSound()
        return g_pFMOD_System_CreateSound(system, name_or_data, mode, exinfo, sound)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_CreateStream)(FMOD_SYSTEM *system, const char *name_or_data, FMOD_MODE mode, FMOD_CREATESOUNDEXINFO *exinfo, FMOD_SOUND **sound)
    g_pFMOD_System_CreateStream = None
    def InitFMOD_System_CreateStream() -> None:
        if (not g_pFMOD_System_CreateStream) { EnsureFmod()
        g_pFMOD_System_CreateStream = GetProcAddress(g_hFmod, "FMOD_System_CreateStream")
        }
    def FMOD_System_CreateStream(system, name_or_data, mode, exinfo, sound) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_CreateStream:
            InitFMOD_System_CreateStream()
        return g_pFMOD_System_CreateStream(system, name_or_data, mode, exinfo, sound)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_CreateDSPByType)(FMOD_SYSTEM *system, FMOD_DSP_TYPE type, FMOD_DSP **dsp)
    g_pFMOD_System_CreateDSPByType = None
    def InitFMOD_System_CreateDSPByType() -> None:
        if (not g_pFMOD_System_CreateDSPByType) { EnsureFmod()
        g_pFMOD_System_CreateDSPByType = GetProcAddress(g_hFmod, "FMOD_System_CreateDSPByType")
        }
    def FMOD_System_CreateDSPByType(system, type, dsp) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_CreateDSPByType:
            InitFMOD_System_CreateDSPByType()
        return g_pFMOD_System_CreateDSPByType(system, type, dsp)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_CreateChannelGroup)(FMOD_SYSTEM *system, const char *name, FMOD_CHANNELGROUP **channelgroup)
    g_pFMOD_System_CreateChannelGroup = None
    def InitFMOD_System_CreateChannelGroup() -> None:
        if (not g_pFMOD_System_CreateChannelGroup) { EnsureFmod()
        g_pFMOD_System_CreateChannelGroup = GetProcAddress(g_hFmod, "FMOD_System_CreateChannelGroup")
        }
    def FMOD_System_CreateChannelGroup(system, name, channelgroup) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_CreateChannelGroup:
            InitFMOD_System_CreateChannelGroup()
        return g_pFMOD_System_CreateChannelGroup(system, name, channelgroup)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_System_PlaySound)(FMOD_SYSTEM *system, FMOD_SOUND *sound, FMOD_CHANNELGROUP *channelgroup, FMOD_BOOL paused, FMOD_CHANNEL **channel)
    g_pFMOD_System_PlaySound = None
    def InitFMOD_System_PlaySound() -> None:
        if (not g_pFMOD_System_PlaySound) { EnsureFmod()
        g_pFMOD_System_PlaySound = GetProcAddress(g_hFmod, "FMOD_System_PlaySound")
        }
    def FMOD_System_PlaySound(system, sound, channelgroup, paused, channel) -> "FMOD_RESULT F_API":
        if not g_pFMOD_System_PlaySound:
            InitFMOD_System_PlaySound()
        return g_pFMOD_System_PlaySound(system, sound, channelgroup, paused, channel)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Sound_GetMode)(FMOD_SOUND *sound, FMOD_MODE *mode)
    g_pFMOD_Sound_GetMode = None
    def InitFMOD_Sound_GetMode() -> None:
        if (not g_pFMOD_Sound_GetMode) { EnsureFmod()
        g_pFMOD_Sound_GetMode = GetProcAddress(g_hFmod, "FMOD_Sound_GetMode")
        }
    def FMOD_Sound_GetMode(sound, mode) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Sound_GetMode:
            InitFMOD_Sound_GetMode()
        return g_pFMOD_Sound_GetMode(sound, mode)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Sound_SetMode)(FMOD_SOUND *sound, FMOD_MODE mode)
    g_pFMOD_Sound_SetMode = None
    def InitFMOD_Sound_SetMode() -> None:
        if (not g_pFMOD_Sound_SetMode) { EnsureFmod()
        g_pFMOD_Sound_SetMode = GetProcAddress(g_hFmod, "FMOD_Sound_SetMode")
        }
    def FMOD_Sound_SetMode(sound, mode) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Sound_SetMode:
            InitFMOD_Sound_SetMode()
        return g_pFMOD_Sound_SetMode(sound, mode)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Sound_Release)(FMOD_SOUND *sound)
    g_pFMOD_Sound_Release = None
    def InitFMOD_Sound_Release() -> None:
        if (not g_pFMOD_Sound_Release) { EnsureFmod()
        g_pFMOD_Sound_Release = GetProcAddress(g_hFmod, "FMOD_Sound_Release")
        }
    def FMOD_Sound_Release(sound) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Sound_Release:
            InitFMOD_Sound_Release()
        return g_pFMOD_Sound_Release(sound)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_GetPosition)(FMOD_CHANNEL *channel, unsigned int *position, FMOD_TIMEUNIT postype)
    g_pFMOD_Channel_GetPosition = None
    def InitFMOD_Channel_GetPosition() -> None:
        if (not g_pFMOD_Channel_GetPosition) { EnsureFmod()
        g_pFMOD_Channel_GetPosition = GetProcAddress(g_hFmod, "FMOD_Channel_GetPosition")
        }
    def FMOD_Channel_GetPosition(channel, position, postype) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_GetPosition:
            InitFMOD_Channel_GetPosition()
        return g_pFMOD_Channel_GetPosition(channel, position, postype)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_SetChannelGroup)(FMOD_CHANNEL *channel, FMOD_CHANNELGROUP *channelgroup)
    g_pFMOD_Channel_SetChannelGroup = None
    def InitFMOD_Channel_SetChannelGroup() -> None:
        if (not g_pFMOD_Channel_SetChannelGroup) { EnsureFmod()
        g_pFMOD_Channel_SetChannelGroup = GetProcAddress(g_hFmod, "FMOD_Channel_SetChannelGroup")
        }
    def FMOD_Channel_SetChannelGroup(channel, channelgroup) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_SetChannelGroup:
            InitFMOD_Channel_SetChannelGroup()
        return g_pFMOD_Channel_SetChannelGroup(channel, channelgroup)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_Stop)(FMOD_CHANNEL *channel)
    g_pFMOD_Channel_Stop = None
    def InitFMOD_Channel_Stop() -> None:
        if (not g_pFMOD_Channel_Stop) { EnsureFmod()
        g_pFMOD_Channel_Stop = GetProcAddress(g_hFmod, "FMOD_Channel_Stop")
        }
    def FMOD_Channel_Stop(channel) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_Stop:
            InitFMOD_Channel_Stop()
        return g_pFMOD_Channel_Stop(channel)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_SetVolume)(FMOD_CHANNEL *channel, float volume)
    g_pFMOD_Channel_SetVolume = None
    def InitFMOD_Channel_SetVolume() -> None:
        if (not g_pFMOD_Channel_SetVolume) { EnsureFmod()
        g_pFMOD_Channel_SetVolume = GetProcAddress(g_hFmod, "FMOD_Channel_SetVolume")
        }
    def FMOD_Channel_SetVolume(channel, volume) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_SetVolume:
            InitFMOD_Channel_SetVolume()
        return g_pFMOD_Channel_SetVolume(channel, volume)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_SetVolumeRamp)(FMOD_CHANNEL *channel, FMOD_BOOL ramp)
    g_pFMOD_Channel_SetVolumeRamp = None
    def InitFMOD_Channel_SetVolumeRamp() -> None:
        if (not g_pFMOD_Channel_SetVolumeRamp) { EnsureFmod()
        g_pFMOD_Channel_SetVolumeRamp = GetProcAddress(g_hFmod, "FMOD_Channel_SetVolumeRamp")
        }
    def FMOD_Channel_SetVolumeRamp(channel, ramp) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_SetVolumeRamp:
            InitFMOD_Channel_SetVolumeRamp()
        return g_pFMOD_Channel_SetVolumeRamp(channel, ramp)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_SetPitch)(FMOD_CHANNEL *channel, float pitch)
    g_pFMOD_Channel_SetPitch = None
    def InitFMOD_Channel_SetPitch() -> None:
        if (not g_pFMOD_Channel_SetPitch) { EnsureFmod()
        g_pFMOD_Channel_SetPitch = GetProcAddress(g_hFmod, "FMOD_Channel_SetPitch")
        }
    def FMOD_Channel_SetPitch(channel, pitch) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_SetPitch:
            InitFMOD_Channel_SetPitch()
        return g_pFMOD_Channel_SetPitch(channel, pitch)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_SetMute)(FMOD_CHANNEL *channel, FMOD_BOOL mute)
    g_pFMOD_Channel_SetMute = None
    def InitFMOD_Channel_SetMute() -> None:
        if (not g_pFMOD_Channel_SetMute) { EnsureFmod()
        g_pFMOD_Channel_SetMute = GetProcAddress(g_hFmod, "FMOD_Channel_SetMute")
        }
    def FMOD_Channel_SetMute(channel, mute) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_SetMute:
            InitFMOD_Channel_SetMute()
        return g_pFMOD_Channel_SetMute(channel, mute)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_SetPaused)(FMOD_CHANNEL *channel, FMOD_BOOL paused)
    g_pFMOD_Channel_SetPaused = None
    def InitFMOD_Channel_SetPaused() -> None:
        if (not g_pFMOD_Channel_SetPaused) { EnsureFmod()
        g_pFMOD_Channel_SetPaused = GetProcAddress(g_hFmod, "FMOD_Channel_SetPaused")
        }
    def FMOD_Channel_SetPaused(channel, paused) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_SetPaused:
            InitFMOD_Channel_SetPaused()
        return g_pFMOD_Channel_SetPaused(channel, paused)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_GetMute)(FMOD_CHANNEL *channel, FMOD_BOOL *mute)
    g_pFMOD_Channel_GetMute = None
    def InitFMOD_Channel_GetMute() -> None:
        if (not g_pFMOD_Channel_GetMute) { EnsureFmod()
        g_pFMOD_Channel_GetMute = GetProcAddress(g_hFmod, "FMOD_Channel_GetMute")
        }
    def FMOD_Channel_GetMute(channel, mute) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_GetMute:
            InitFMOD_Channel_GetMute()
        return g_pFMOD_Channel_GetMute(channel, mute)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_IsPlaying)(FMOD_CHANNEL *channel, FMOD_BOOL *isplaying)
    g_pFMOD_Channel_IsPlaying = None
    def InitFMOD_Channel_IsPlaying() -> None:
        if (not g_pFMOD_Channel_IsPlaying) { EnsureFmod()
        g_pFMOD_Channel_IsPlaying = GetProcAddress(g_hFmod, "FMOD_Channel_IsPlaying")
        }
    def FMOD_Channel_IsPlaying(channel, isplaying) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_IsPlaying:
            InitFMOD_Channel_IsPlaying()
        return g_pFMOD_Channel_IsPlaying(channel, isplaying)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_GetMode)(FMOD_CHANNEL *channel, FMOD_MODE *mode)
    g_pFMOD_Channel_GetMode = None
    def InitFMOD_Channel_GetMode() -> None:
        if (not g_pFMOD_Channel_GetMode) { EnsureFmod()
        g_pFMOD_Channel_GetMode = GetProcAddress(g_hFmod, "FMOD_Channel_GetMode")
        }
    def FMOD_Channel_GetMode(channel, mode) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_GetMode:
            InitFMOD_Channel_GetMode()
        return g_pFMOD_Channel_GetMode(channel, mode)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_GetDSPClock)(FMOD_CHANNEL *channel, unsigned long long *dspclock, unsigned long long *parentclock)
    g_pFMOD_Channel_GetDSPClock = None
    def InitFMOD_Channel_GetDSPClock() -> None:
        if (not g_pFMOD_Channel_GetDSPClock) { EnsureFmod()
        g_pFMOD_Channel_GetDSPClock = GetProcAddress(g_hFmod, "FMOD_Channel_GetDSPClock")
        }
    def FMOD_Channel_GetDSPClock(channel, dspclock, parentclock) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_GetDSPClock:
            InitFMOD_Channel_GetDSPClock()
        return g_pFMOD_Channel_GetDSPClock(channel, dspclock, parentclock)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_AddFadePoint)(FMOD_CHANNEL *channel, unsigned long long dspclock, float volume)
    g_pFMOD_Channel_AddFadePoint = None
    def InitFMOD_Channel_AddFadePoint() -> None:
        if (not g_pFMOD_Channel_AddFadePoint) { EnsureFmod()
        g_pFMOD_Channel_AddFadePoint = GetProcAddress(g_hFmod, "FMOD_Channel_AddFadePoint")
        }
    def FMOD_Channel_AddFadePoint(channel, dspclock, volume) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_AddFadePoint:
            InitFMOD_Channel_AddFadePoint()
        return g_pFMOD_Channel_AddFadePoint(channel, dspclock, volume)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_Get3DAttributes)(FMOD_CHANNEL *channel, FMOD_VECTOR *pos, FMOD_VECTOR *vel)
    g_pFMOD_Channel_Get3DAttributes = None
    def InitFMOD_Channel_Get3DAttributes() -> None:
        if (not g_pFMOD_Channel_Get3DAttributes) { EnsureFmod()
        g_pFMOD_Channel_Get3DAttributes = GetProcAddress(g_hFmod, "FMOD_Channel_Get3DAttributes")
        }
    def FMOD_Channel_Get3DAttributes(channel, pos, vel) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_Get3DAttributes:
            InitFMOD_Channel_Get3DAttributes()
        return g_pFMOD_Channel_Get3DAttributes(channel, pos, vel)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_Set3DAttributes)(FMOD_CHANNEL *channel, const FMOD_VECTOR *pos, const FMOD_VECTOR *vel)
    g_pFMOD_Channel_Set3DAttributes = None
    def InitFMOD_Channel_Set3DAttributes() -> None:
        if (not g_pFMOD_Channel_Set3DAttributes) { EnsureFmod()
        g_pFMOD_Channel_Set3DAttributes = GetProcAddress(g_hFmod, "FMOD_Channel_Set3DAttributes")
        }
    def FMOD_Channel_Set3DAttributes(channel, pos, vel) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_Set3DAttributes:
            InitFMOD_Channel_Set3DAttributes()
        return g_pFMOD_Channel_Set3DAttributes(channel, pos, vel)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_Get3DMinMaxDistance)(FMOD_CHANNEL *channel, float *mindistance, float *maxdistance)
    g_pFMOD_Channel_Get3DMinMaxDistance = None
    def InitFMOD_Channel_Get3DMinMaxDistance() -> None:
        if (not g_pFMOD_Channel_Get3DMinMaxDistance) { EnsureFmod()
        g_pFMOD_Channel_Get3DMinMaxDistance = GetProcAddress(g_hFmod, "FMOD_Channel_Get3DMinMaxDistance")
        }
    def FMOD_Channel_Get3DMinMaxDistance(channel, mindistance, maxdistance) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_Get3DMinMaxDistance:
            InitFMOD_Channel_Get3DMinMaxDistance()
        return g_pFMOD_Channel_Get3DMinMaxDistance(channel, mindistance, maxdistance)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_Set3DMinMaxDistance)(FMOD_CHANNEL *channel, float mindistance, float maxdistance)
    g_pFMOD_Channel_Set3DMinMaxDistance = None
    def InitFMOD_Channel_Set3DMinMaxDistance() -> None:
        if (not g_pFMOD_Channel_Set3DMinMaxDistance) { EnsureFmod()
        g_pFMOD_Channel_Set3DMinMaxDistance = GetProcAddress(g_hFmod, "FMOD_Channel_Set3DMinMaxDistance")
        }
    def FMOD_Channel_Set3DMinMaxDistance(channel, mindistance, maxdistance) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_Set3DMinMaxDistance:
            InitFMOD_Channel_Set3DMinMaxDistance()
        return g_pFMOD_Channel_Set3DMinMaxDistance(channel, mindistance, maxdistance)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_GetNumDSPs)(FMOD_CHANNEL *channel, int *numdsps)
    g_pFMOD_Channel_GetNumDSPs = None
    def InitFMOD_Channel_GetNumDSPs() -> None:
        if (not g_pFMOD_Channel_GetNumDSPs) { EnsureFmod()
        g_pFMOD_Channel_GetNumDSPs = GetProcAddress(g_hFmod, "FMOD_Channel_GetNumDSPs")
        }
    def FMOD_Channel_GetNumDSPs(channel, numdsps) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_GetNumDSPs:
            InitFMOD_Channel_GetNumDSPs()
        return g_pFMOD_Channel_GetNumDSPs(channel, numdsps)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_AddDSP)(FMOD_CHANNEL *channel, int index, FMOD_DSP *dsp)
    g_pFMOD_Channel_AddDSP = None
    def InitFMOD_Channel_AddDSP() -> None:
        if (not g_pFMOD_Channel_AddDSP) { EnsureFmod()
        g_pFMOD_Channel_AddDSP = GetProcAddress(g_hFmod, "FMOD_Channel_AddDSP")
        }
    def FMOD_Channel_AddDSP(channel, index, dsp) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_AddDSP:
            InitFMOD_Channel_AddDSP()
        return g_pFMOD_Channel_AddDSP(channel, index, dsp)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_GetDSP)(FMOD_CHANNEL *channel, int index, FMOD_DSP **dsp)
    g_pFMOD_Channel_GetDSP = None
    def InitFMOD_Channel_GetDSP() -> None:
        if (not g_pFMOD_Channel_GetDSP) { EnsureFmod()
        g_pFMOD_Channel_GetDSP = GetProcAddress(g_hFmod, "FMOD_Channel_GetDSP")
        }
    def FMOD_Channel_GetDSP(channel, index, dsp) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_GetDSP:
            InitFMOD_Channel_GetDSP()
        return g_pFMOD_Channel_GetDSP(channel, index, dsp)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_Channel_RemoveDSP)(FMOD_CHANNEL *channel, FMOD_DSP *dsp)
    g_pFMOD_Channel_RemoveDSP = None
    def InitFMOD_Channel_RemoveDSP() -> None:
        if (not g_pFMOD_Channel_RemoveDSP) { EnsureFmod()
        g_pFMOD_Channel_RemoveDSP = GetProcAddress(g_hFmod, "FMOD_Channel_RemoveDSP")
        }
    def FMOD_Channel_RemoveDSP(channel, dsp) -> "FMOD_RESULT F_API":
        if not g_pFMOD_Channel_RemoveDSP:
            InitFMOD_Channel_RemoveDSP()
        return g_pFMOD_Channel_RemoveDSP(channel, dsp)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_ChannelGroup_GetNumChannels)(FMOD_CHANNELGROUP *channelgroup, int *numchannels)
    g_pFMOD_ChannelGroup_GetNumChannels = None
    def InitFMOD_ChannelGroup_GetNumChannels() -> None:
        if (not g_pFMOD_ChannelGroup_GetNumChannels) { EnsureFmod()
        g_pFMOD_ChannelGroup_GetNumChannels = GetProcAddress(g_hFmod, "FMOD_ChannelGroup_GetNumChannels")
        }
    def FMOD_ChannelGroup_GetNumChannels(channelgroup, numchannels) -> "FMOD_RESULT F_API":
        if not g_pFMOD_ChannelGroup_GetNumChannels:
            InitFMOD_ChannelGroup_GetNumChannels()
        return g_pFMOD_ChannelGroup_GetNumChannels(channelgroup, numchannels)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_ChannelGroup_GetName)(FMOD_CHANNELGROUP *channelgroup, char *name, int namelen)
    g_pFMOD_ChannelGroup_GetName = None
    def InitFMOD_ChannelGroup_GetName() -> None:
        if (not g_pFMOD_ChannelGroup_GetName) { EnsureFmod()
        g_pFMOD_ChannelGroup_GetName = GetProcAddress(g_hFmod, "FMOD_ChannelGroup_GetName")
        }
    def FMOD_ChannelGroup_GetName(channelgroup, name, namelen) -> "FMOD_RESULT F_API":
        if not g_pFMOD_ChannelGroup_GetName:
            InitFMOD_ChannelGroup_GetName()
        return g_pFMOD_ChannelGroup_GetName(channelgroup, name, namelen)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_ChannelGroup_Release)(FMOD_CHANNELGROUP *channelgroup)
    g_pFMOD_ChannelGroup_Release = None
    def InitFMOD_ChannelGroup_Release() -> None:
        if (not g_pFMOD_ChannelGroup_Release) { EnsureFmod()
        g_pFMOD_ChannelGroup_Release = GetProcAddress(g_hFmod, "FMOD_ChannelGroup_Release")
        }
    def FMOD_ChannelGroup_Release(channelgroup) -> "FMOD_RESULT F_API":
        if not g_pFMOD_ChannelGroup_Release:
            InitFMOD_ChannelGroup_Release()
        return g_pFMOD_ChannelGroup_Release(channelgroup)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_ChannelGroup_AddGroup)(FMOD_CHANNELGROUP *channelgroup, FMOD_CHANNELGROUP *group, FMOD_BOOL propagatedspclock, FMOD_DSPCONNECTION **connection)
    g_pFMOD_ChannelGroup_AddGroup = None
    def InitFMOD_ChannelGroup_AddGroup() -> None:
        if (not g_pFMOD_ChannelGroup_AddGroup) { EnsureFmod()
        g_pFMOD_ChannelGroup_AddGroup = GetProcAddress(g_hFmod, "FMOD_ChannelGroup_AddGroup")
        }
    def FMOD_ChannelGroup_AddGroup(channelgroup, group, propagatedspclock, connection) -> "FMOD_RESULT F_API":
        if not g_pFMOD_ChannelGroup_AddGroup:
            InitFMOD_ChannelGroup_AddGroup()
        return g_pFMOD_ChannelGroup_AddGroup(channelgroup, group, propagatedspclock, connection)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_DSP_GetType)(FMOD_DSP *dsp, FMOD_DSP_TYPE *type)
    g_pFMOD_DSP_GetType = None
    def InitFMOD_DSP_GetType() -> None:
        if (not g_pFMOD_DSP_GetType) { EnsureFmod()
        g_pFMOD_DSP_GetType = GetProcAddress(g_hFmod, "FMOD_DSP_GetType")
        }
    def FMOD_DSP_GetType(dsp, type) -> "FMOD_RESULT F_API":
        if not g_pFMOD_DSP_GetType:
            InitFMOD_DSP_GetType()
        return g_pFMOD_DSP_GetType(dsp, type)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_DSP_Release)(FMOD_DSP *dsp)
    g_pFMOD_DSP_Release = None
    def InitFMOD_DSP_Release() -> None:
        if (not g_pFMOD_DSP_Release) { EnsureFmod()
        g_pFMOD_DSP_Release = GetProcAddress(g_hFmod, "FMOD_DSP_Release")
        }
    def FMOD_DSP_Release(dsp) -> "FMOD_RESULT F_API":
        if not g_pFMOD_DSP_Release:
            InitFMOD_DSP_Release()
        return g_pFMOD_DSP_Release(dsp)

    # typedef FMOD_RESULT (F_CALL *PFN_FMOD_DSP_SetActive)(FMOD_DSP *dsp, FMOD_BOOL active)
    g_pFMOD_DSP_SetActive = None
    def InitFMOD_DSP_SetActive() -> None:
        if (not g_pFMOD_DSP_SetActive) { EnsureFmod()
        g_pFMOD_DSP_SetActive = GetProcAddress(g_hFmod, "FMOD_DSP_SetActive")
        }
    def FMOD_DSP_SetActive(dsp, active) -> "FMOD_RESULT F_API":
        if not g_pFMOD_DSP_SetActive:
            InitFMOD_DSP_SetActive()
        return g_pFMOD_DSP_SetActive(dsp, active)

# extern "C"
