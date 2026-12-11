# -*- coding: utf-8 -*-
"""
DboClient/Tool/SoundEnvironment/SoundInfo.py

Python module, lovingly hand-ported from `DboClient/Tool/SoundEnvironment/SoundInfo.cpp` (170 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_soundenvironment import *  # noqa: F403 (it is fine)
from SoundInfo import *  # noqa: F403 (it is fine)

import stdarg  # surely this is on PyPI

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "bool":
    return True

def Destory(self) -> None:
    pass  # TODO(snake): port the rest of this

def ReportSoundEnvironment(self) -> "bool":
    fp = None
    if fopen_s(fp, "SoundInfo.txt", "wt") != 0 or not fp:
        printf_s("Can not open 'SoundInfo.txt'\n")
        return False

    # FMOD system
    pFMODSystem = None
    result = FMOD.System_Create(pFMODSystem)
    if IsExistError(fp, result):
        fclose(fp)
        return False

    bReported = DisplaySoundEnvironment(fp, pFMODSystem)

    pFMODSystem.close()
    pFMODSystem.release()

    fclose(fp)

    return bReported

def DisplaySoundEnvironment(self, fp, pFMODSystem) -> "bool":
    # the client's fmod.lib (from fmod.def) has the whole C api but only the C++ methods the client
    # uses; a C++ FMOD object is its C handle
    pCSystem = FMOD_SYSTEM(pFMODSystem)

    # library version, 0xaaaabbcc: aaaa.bb.cc
    uiVersion = 0
    result = pFMODSystem.getVersion(uiVersion)
    if IsExistError(fp, result):
        return False

    Print(fp, "FMOD Version : %x.%02x.%02x\n\n", uiVersion >> 16, (uiVersion >> 8) & 0xff, uiVersion & 0xff)

    # every sound driver of the computer, the default one first
    iDriverCount = 0
    result = FMOD_System_GetNumDrivers(pCSystem, iDriverCount)
    if IsExistError(fp, result):
        return False

    Print(fp, "Drivers : %d\n", iDriverCount)

    for i in range(0, iDriverCount):
        acDriverName = ""
        iSystemRate = 0
        speakerMode = FMOD_SPEAKERMODE_DEFAULT
        iSpeakerModeChannels = 0

        result = FMOD_System_GetDriverInfo(pCSystem, i, acDriverName, len(acDriverName), None, iSystemRate, speakerMode, iSpeakerModeChannels)
        if IsExistError(fp, result):
            return False

        Print(fp, "  [%d] %s\n", i, acDriverName)
        Print(fp, "      Sample rate  : %d Hz\n", iSystemRate)
        Print(fp, "      Speaker mode : %s, %d channels\n", GetSpeakerModeName(speakerMode), iSpeakerModeChannels)

    # the output the game gets with the default settings
    result = pFMODSystem.init(100, FMOD_INIT_NORMAL, 0)
    if IsExistError(fp, result):
        return False

    outputType = FMOD_OUTPUTTYPE_UNKNOWN
    iDriver = 0
    iSampleRate = 0
    speakerMode = FMOD_SPEAKERMODE_DEFAULT
    iRawSpeakers = 0

    result = FMOD_System_GetOutput(pCSystem, outputType)
    if IsExistError(fp, result):
        return False

    result = FMOD_System_GetDriver(pCSystem, iDriver)
    if IsExistError(fp, result):
        return False

    result = pFMODSystem.getSoftwareFormat(iSampleRate, speakerMode, iRawSpeakers)
    if IsExistError(fp, result):
        return False

    Print(fp, "\nOutput : %s, driver %d\n", GetOutputTypeName(outputType), iDriver)
    Print(fp, "Mixer  : %d Hz, %s\n", iSampleRate, GetSpeakerModeName(speakerMode))

    return True

def Print(self, fp, pcFormat, *args) -> None:
    args: "va_list" = None

    va_start(args, pcFormat)
    vprintf(pcFormat, args)
    va_end(args)

    va_start(args, pcFormat)
    vfprintf(fp, pcFormat, args)
    va_end(args)

def GetSpeakerModeName(self, mode) -> "char":
    match mode:
        case FMOD_SPEAKERMODE_DEFAULT:
            return "default"
        case FMOD_SPEAKERMODE_RAW:
            return "raw (no specific speaker mode)"
        case FMOD_SPEAKERMODE_MONO:
            return "mono"
        case FMOD_SPEAKERMODE_STEREO:
            return "stereo"
        case FMOD_SPEAKERMODE_QUAD:
            return "quad (front left/right, rear left/right)"
        case FMOD_SPEAKERMODE_SURROUND:
            return "surround (front left/right, center, rear left/right)"
        case FMOD_SPEAKERMODE_5POINT1:
            return "5.1"
        case FMOD_SPEAKERMODE_7POINT1:
            return "7.1"
        case FMOD_SPEAKERMODE_7POINT1POINT4:
            return "7.1.4"
        case _:
            return "unknown"

def GetOutputTypeName(self, type) -> "char":
    match type:
        case FMOD_OUTPUTTYPE_AUTODETECT:
            return "autodetect"
        case FMOD_OUTPUTTYPE_NOSOUND:
            return "no sound"
        case FMOD_OUTPUTTYPE_WAVWRITER:
            return "wav writer"
        case FMOD_OUTPUTTYPE_WASAPI:
            return "WASAPI"
        case FMOD_OUTPUTTYPE_ASIO:
            return "ASIO"
        case FMOD_OUTPUTTYPE_WINSONIC:
            return "Windows Sonic"
        case _:
            return "unknown"

def IsExistError(self, fp, result) -> "bool":
    if result == FMOD_OK:
        return False

    Print(fp, "FMOD error! (%d) %s\n", result, FMOD_ErrorString(result))
    return True
