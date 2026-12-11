# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundLogic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundLogic.cpp` (301 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlSoundLogic import *  # noqa: F403 (it is fine)

from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlSoundGlobal import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)
from NtlSound import *  # noqa: F403 (it is fine)
from NtlFMODSoundPool import *  # noqa: F403 (it is fine)
from NtlChannelGroup import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    acBuffer = ""

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Load from memory
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

g_fnCallback_LoadSound_from_Memory = None

def LinkLoadSound_from_Memory(fn) -> None:
    g_fnCallback_LoadSound_from_Memory = fn

def UnLinkLoadSound_from_Memory() -> None:
    g_fnCallback_LoadSound_from_Memory = None

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# IsExistSoundFile
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

g_fnCallback_IsExistSoundFile = None

def Link_IsExistSoundFile(fn) -> None:
    g_fnCallback_IsExistSoundFile = fn

def UnLink_IsExistSoundFile() -> None:
    g_fnCallback_IsExistSoundFile = None

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# log
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_NtlSoundLog(pcContition, pcSoundFileName=None */) -> "VOID":
    if pcSoundFileName:
        sprintf_s(acBuffer, 1024, "[Sound] Condition : %s, SoundFile : %s\n", pcContition, pcSoundFileName)
    else:
        sprintf_s(acBuffer, 1024, "[Sound] Condition : %s\n", pcContition)


    # 애플리케이션 실행중 이전에 발생했던 에러 메세지는 리턴
    if Logic_IsExistLog(acBuffer):
        return

    CNtlSoundGlobal.m_setMsgError.insert(acBuffer)
    NtlLogFilePrint(acBuffer)

def Logic_NtlSoundLog(pcContition, iChannelGroup, pcSoundFileName=None */) -> "VOID":
    acChannelGroupName = ""
    sprintf_s(acChannelGroupName, 128, "%s", GetSoundManager().GetGroupName(iChannelGroup) )

    if pcSoundFileName:
        sprintf_s(acBuffer, 1024, "[Sound] Condition : %s, Channel group : %s, SoundFile : %s\n", pcContition, acChannelGroupName, pcSoundFileName)
    else:
        sprintf_s(acBuffer, 1024, "[Sound] Condition : %s, Channel group : %s\n", pcContition, acChannelGroupName)


    # 애플리케이션 실행중 이전에 발생했던 에러 메세지는 리턴
    if Logic_IsExistLog(acBuffer):
        return

    CNtlSoundGlobal.m_setMsgError.insert(acBuffer)
    NtlLogFilePrint(acBuffer)

def Logic_NtlSoundLog(pcContition, result, pcSoundFileName=None */) -> "VOID":
    if result == FMOD_OK:
        return

    pcResult = FMOD_ErrorString(result)

    if pcSoundFileName:
        sprintf_s(acBuffer, 1024, "[Sound] Condition : %s, FMOD log : %s, SoundFile : %s\n", pcContition, pcResult, pcSoundFileName)
    else:
        sprintf_s(acBuffer, 1024, "[Sound] Condition : %s, FMOD log : %s\n", pcContition, pcResult)


    # 애플리케이션 실행중 이전에 발생했던 에러 메세지는 리턴
    if Logic_IsExistLog(acBuffer):
        return

    CNtlSoundGlobal.m_setMsgError.insert(acBuffer)
    NtlLogFilePrint(acBuffer)

def Logic_IsExistLog(pcText) -> "RwBool":
    it = CNtlSoundGlobal.m_setMsgError.find(pcText)
    if it != CNtlSoundGlobal.m_setMsgError.end():
        return True

    return False

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Sound operation
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_GetFMODValidVolume(fVolume) -> "RwReal":
    if fVolume > 1.:
        fVolume = 1.
    elif fVolume < 0.:
        fVolume = 0.

    return fVolume

def Logic_CalcPlayVolume(pNtlVolume) -> "RwReal":
    # 모든 볼륨 인자는 Logic_GetFMODValidVolume() 함수를 거친 후여야 한다
    if not pNtlVolume:
        return 1.

    return pNtlVolume.fMainVolume * pNtlVolume.fFadeVolume * pNtlVolume.fWhenMoviePlayVolume

def Logic_GetFMODValidPitch(fPitch) -> "RwReal":
    if fPitch > 10.:
        fPitch = 10.
    elif fPitch < 0.:
        fPitch = 0.

    return fPitch

def Logic_CalcPlayPitch(pNtlPitch) -> "RwReal":
    if not pNtlPitch:
        return 1.

    return pNtlPitch.fMainPitch * pNtlPitch.fPitchRate * pNtlPitch.fSlowMotionPitchRate

def Logic_IsExistFile(pcFileName) -> "RwBool":
    if not pcFileName:
        return False

    if g_fnCallback_IsExistSoundFile:
        return (*g_fnCallback_IsExistSoundFile)(pcFileName)
    else:
        struct _finddata_t c_file
        hFile: "intptr_t" = None

        if (hFile = _findfirst(pcFileName, c_file )) == -1:
            return False

        _findclose( hFile )
        return True

def Logic_GetNewSoundHandle() -> "SOUND_HANDLE":
    bUseMaxHandle = False
    hSound = INVALID_SOUND_HANDLE

    if not CNtlSoundGlobal.m_pFMODSystem:
        return INVALID_SOUND_HANDLE

    hSound += 1

    if bUseMaxHandle:
        bExist = False

        while True:
            if INVALID_SOUND_HANDLE == hSound:
                hSound = Logic_GetNewSoundHandle()
                return hSound

            for i in range(0, NUM_CHANNEL_GROUP):
                bExist = GetSoundManager().GetChannelGroup(i).IsExistSound(hSound)

                # 현재 쓰고 있지 않은 핸들을 찾았다
                if not bExist:
                    return hSound

            hSound += 1
    else:
        if INVALID_SOUND_HANDLE == hSound:
            bUseMaxHandle = True
            hSound = Logic_GetNewSoundHandle()

    return hSound

def API_Create_Stream(pSound, pParameta, mode, strFullName) -> "FMOD_RESULT":
    # Sound 반복 연주
    if pParameta.bLoop:
        mode |= FMOD_LOOP_NORMAL


    # File에 직접 접근
    if not g_fnCallback_LoadSound_from_Memory:
        return CNtlSoundGlobal.m_pFMODSystem.createStream(strFullName.c_str(), mode, 0, &(pSound.m_pFMODSound) )


    # Pack 모드
    exinfo: "FMOD_CREATESOUNDEXINFO" = None
    memset(exinfo, 0, len(FMOD_CREATESOUNDEXINFO))
    exinfo.cbsize = len(FMOD_CREATESOUNDEXINFO)

    (*g_fnCallback_LoadSound_from_Memory)(strFullName.c_str(), (void**)&pSound.pMemoryData, (int*)&exinfo.length)


    # Pack 되지 않은 사운드 파일인지 검사
    if not pSound.pMemoryData:
        return FMOD_ERR_MEMORY_CANTPOINT


    mode |= FMOD_OPENMEMORY
    return CNtlSoundGlobal.m_pFMODSystem.createStream(pSound.pMemoryData, mode, exinfo, &(pSound.m_pFMODSound) )

def API_Create_Sound(pSound, pParameta, mode, strFullName) -> "FMOD_RESULT":
    # Sound 반복 연주
    if pParameta.bLoop:
        mode |= FMOD_LOOP_NORMAL


    pFMODSound = GetSoundPool().GetFMODSound( pSound.m_strName.c_str() )

    if pFMODSound:
        pSound.m_bCreatedfromSoundPool = True
        pSound.m_pFMODSound = pFMODSound

        return FMOD_OK


    # File에 직접 접근
    if not g_fnCallback_LoadSound_from_Memory:
        return CNtlSoundGlobal.m_pFMODSystem.createSound(strFullName.c_str(), mode, 0, &(pSound.m_pFMODSound) )


    # Pack 모드
    pData = None
    exinfo: "FMOD_CREATESOUNDEXINFO" = None
    memset(exinfo, 0, len(FMOD_CREATESOUNDEXINFO))
    exinfo.cbsize = len(FMOD_CREATESOUNDEXINFO)

    (*g_fnCallback_LoadSound_from_Memory)(strFullName.c_str(), (void**)&pData, (int*)&exinfo.length)


    # Pack 되지 않은 사운드 파일인지 검사
    if not pData:
        return FMOD_ERR_MEMORY_CANTPOINT


    mode |= FMOD_OPENMEMORY
    result = CNtlSoundGlobal.m_pFMODSystem.createSound(pData, mode, exinfo, &(pSound.m_pFMODSound) )

    NTL_ARRAY_DELETE( pData )

    return result
