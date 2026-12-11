# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundManager.cpp` (1407 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "precomp_ntlsound.h"
from NtlSoundManager import *  # noqa: F403 (it is fine)

import crtdbg  # surely this is on PyPI

# sound
from NtlSoundGlobal import *  # noqa: F403 (it is fine)
from NtlChannelGroup import *  # noqa: F403 (it is fine)
from NtlMusicGroup import *  # noqa: F403 (it is fine)
from NtlObjectGroup import *  # noqa: F403 (it is fine)
from NtlWeatherGroup import *  # noqa: F403 (it is fine)
from NtlJingleGroup import *  # noqa: F403 (it is fine)
from NtlWeatherGroup import *  # noqa: F403 (it is fine)
from NtlFadeInOut import *  # noqa: F403 (it is fine)
from NtlSound import *  # noqa: F403 (it is fine)
from NtlSoundSubSystem import *  # noqa: F403 (it is fine)
from NtlFMODSoundPool import *  # noqa: F403 (it is fine)
from NtlBGMGroup import *  # noqa: F403 (it is fine)
from NtlSoundLogic import *  # noqa: F403 (it is fine)


dSET_INVALID_SOUND_HANDLE = lambda phSoundHandle: None
if phSoundHandle:
    \
*phSoundHandle = INVALID_SOUND_HANDLE

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pMasterChannelGroup(NULL)
    ,m_pMasterDSP(None)
,m_pSubSystem(None)
    for i in range(CHANNEL_GROUP_FIRST, NUM_CHANNEL_GROUP):
        m_apChannelGroup[i] = None

def __init__(self, soundManager):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    Release()

    # #ifdef _DEBUG  (preprocessor? i barely know her)
    _CrtSetDbgFlag( m_iDebugFlag )
    # #endif

def GetInstance(self) -> "CNtlSoundManager":
    soundManager: "CNtlSoundManager" = None
    return &soundManager

def IsUsableSound(self) -> "RwBool":
    if CNtlSoundGlobal.m_pFMODSystem == None:
        return False

    return True

def Init(self, pcPath, fMasterVolume=1.0 */, fDopplerScale=1.0 */, fDistacneFactor=1.0 */, fRollOffScale=1.0 */) -> None:
    NTL_FUNCTION("CNtlSoundManager::Create")

    result: "FMOD_RESULT" = None

    # #ifdef _DEBUG
    m_iDebugFlag =_CrtSetDbgFlag( _CRTDBG_ALLOC_MEM_DF | _CRTDBG_LEAK_CHECK_DF)
    # #endif

    # 사운드 파일의 경로 지정
    CNtlSoundGlobal.m_strFilePath = pcPath


    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    # FMOD EX System create
    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    result = FMOD.System_Create(CNtlSoundGlobal.m_pFMODSystem)
    if result != FMOD_OK:
        Logic_NtlSoundLog("CNtlSoundManager::Init, FMOD Ex system fail to create", result)
        Release()
        NTL_RETURNVOID()


    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    #	Version check
    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    uiVersion: "int" = None
    CNtlSoundGlobal.m_pFMODSystem.getVersion(uiVersion)
    if uiVersion < FMOD_VERSION:
        acCondition = ""
        sprintf_s(acCondition, "Error!  You are using an old version of FMOD %08x.  This program requires %08x\n", uiVersion, FMOD_VERSION)

        Logic_NtlSoundLog(acCondition)

        Release()
        NTL_RETURNVOID()

    result = CNtlSoundGlobal.m_pFMODSystem.init(MAX_DBO_CHANNELS, FMOD_INIT_NORMAL, None)
    if result != FMOD_OK:
        Logic_NtlSoundLog("CNtlSoundManager::Init, fail to init FMOD system", result)
        Release()
        NTL_RETURNVOID()

    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    # 0.1 second streaming buffer size
    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    result = CNtlSoundGlobal.m_pFMODSystem.setStreamBufferSize(100, FMOD_TIMEUNIT_MS)
    Logic_NtlSoundLog("CNtlSoundManager::Init, fail to set stream buffer size", result)

    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    # FMOD system 3d setting
    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    result = CNtlSoundGlobal.m_pFMODSystem.set3DSettings(fDopplerScale, fDistacneFactor, fRollOffScale)
    Logic_NtlSoundLog("CNtlSoundManager::Init, fail to set 3D setting", result)


    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    # FMOD::System으로 부터 MasterChannelGroup 얻어오기
    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    result = CNtlSoundGlobal.m_pFMODSystem.getMasterChannelGroup(m_pMasterChannelGroup)
    if result != FMOD_OK:
        Logic_NtlSoundLog("CNtlSoundManager::Init, fail to get master channel group", result)
        Release()
        NTL_RETURNVOID()

    CNtlSoundGlobal.m_tMasterVolume.fMainVolume = Logic_GetFMODValidVolume(fMasterVolume)
    m_pMasterChannelGroup.setVolume(CNtlSoundGlobal.m_tMasterVolume.fMainVolume)


    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    # Create sub system
    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    m_pSubSystem = NTL_NEW CNtlSoundSubSystem
    if not m_pSubSystem.Create():
        Logic_NtlSoundLog("CNtlSoundManager::Init, fail to create sub system")
        Release()
        NTL_RETURNVOID()

    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    # Channel Group Creation
    #//////////////////////////////////////////////////////////////////////////////////////////////////////
    CreateChannelGroups()

def CreateChannelGroups(self) -> None:
    m_pFMODChannelGroup: "FMOD.ChannelGroup" = None

    # so that changing the order of eChannelGroupType in NtlSoundDefines.h will not affect
    # create a class against each index 濾뚤첼몸乞多눼쉔寧몸잚
    for i in range(CHANNEL_GROUP_FIRST, NUM_CHANNEL_GROUP):
        if i == CHANNEL_GROUP_UI_SOUND:
            m_apChannelGroup[i] = NTL_NEW CNtlChannelGroup(CHANNEL_GROUP_UI_SOUND)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_UI_SOUND", m_pFMODChannelGroup)  # 새로운 FMOD::ChannelGroup 을 생성한다
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)  # MasterChannelÀÇ subGroupÀ¸·Î µî·Ï
            m_apChannelGroup[i].Create(m_pFMODChannelGroup, 0)  # CNtlChannelGroup ÃÊ±âÈ­
        elif i == CHANNEL_GROUP_JINGLE_MUSIC:
            m_apChannelGroup[i] = NTL_NEW CNtlJingleGroup(CHANNEL_GROUP_JINGLE_MUSIC)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_JINGLE_MUSIC", m_pFMODChannelGroup)
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)
            m_apChannelGroup[i].Create(m_pFMODChannelGroup, 0)
        elif i == CHANNEL_GROUP_FLASH_MUSIC:
            m_apChannelGroup[i] = NTL_NEW CNtlMusicGroup(CHANNEL_GROUP_FLASH_MUSIC)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_FLASH_MUSIC", m_pFMODChannelGroup)
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)
            m_apChannelGroup[i].Create(m_pFMODChannelGroup, 1)
        elif i == CHANNEL_GROUP_BGM:
            m_apChannelGroup[i] = NTL_NEW CNtlBGMGroup(CHANNEL_GROUP_BGM)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_BGM", m_pFMODChannelGroup)
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)
            m_apChannelGroup[i].Create(m_pFMODChannelGroup, 1)
        elif i == CHANNEL_GROUP_AVATAR_VOICE_SOUND:
            m_apChannelGroup[i] = NTL_NEW CNtlChannelGroup(CHANNEL_GROUP_AVATAR_VOICE_SOUND)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_AVATAR_VOICE_SOUND", m_pFMODChannelGroup)
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)
            m_apChannelGroup[i].Create(m_pFMODChannelGroup, 3)
        elif i == CHANNEL_GROUP_AVATAR_EFFECT_SOUND:
            m_apChannelGroup[i] = NTL_NEW CNtlChannelGroup(CHANNEL_GROUP_AVATAR_EFFECT_SOUND)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_AVATAR_EFFECT_SOUND", m_pFMODChannelGroup)
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)
            m_apChannelGroup[i].Create(m_pFMODChannelGroup, 3)
        elif i == CHANNEL_GROUP_VOICE_SOUND:
            m_apChannelGroup[i] = NTL_NEW CNtlChannelGroup(CHANNEL_GROUP_VOICE_SOUND)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_VOICE_SOUND", m_pFMODChannelGroup)
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)
            m_apChannelGroup[i].Create(m_pFMODChannelGroup, 3)
        elif i == CHANNEL_GROUP_EFFECT_SOUND:
            m_apChannelGroup[i] = NTL_NEW CNtlChannelGroup(CHANNEL_GROUP_EFFECT_SOUND)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_EFFECT_SOUND", m_pFMODChannelGroup)
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)
            m_apChannelGroup[i].Create(m_pFMODChannelGroup, 3)
        elif i == CHANNEL_GROUP_OBJECT_MUSIC:
            m_apChannelGroup[i] = NTL_NEW CNtlObjectGroup(CHANNEL_GROUP_OBJECT_MUSIC)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_OBJECT_MUSIC", m_pFMODChannelGroup)
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)
            m_apChannelGroup[i].Create(m_pFMODChannelGroup)
        elif i == CHANNEL_GROUP_AMBIENT_MUSIC:
            m_apChannelGroup[i] = NTL_NEW CNtlMusicGroup(CHANNEL_GROUP_AMBIENT_MUSIC)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_AMBIENT_MUSIC", m_pFMODChannelGroup)
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)
            m_apChannelGroup[i].Create(m_pFMODChannelGroup, 1)
        elif i == CHANNEL_GROUP_WEATHER_EFFECT_SOUND:
            m_apChannelGroup[i] = NTL_NEW CNtlChannelGroup(CHANNEL_GROUP_WEATHER_EFFECT_SOUND)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_WEATHER_EFFECT_SOUND", m_pFMODChannelGroup)
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)
            m_apChannelGroup[i].Create(m_pFMODChannelGroup, 0)
        elif i == CHANNEL_GROUP_WEATHER_MUSIC:
            m_apChannelGroup[i] = NTL_NEW CNtlWeatherGroup(CHANNEL_GROUP_WEATHER_MUSIC)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_WEATHER_MUSIC", m_pFMODChannelGroup)
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)
            m_apChannelGroup[i].Create(m_pFMODChannelGroup, 1)
        elif i == CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE:
            m_apChannelGroup[i] = NTL_NEW CNtlChannelGroup(CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE)
            CNtlSoundGlobal.m_pFMODSystem.createChannelGroup("CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE", m_pFMODChannelGroup)
            m_pMasterChannelGroup.addGroup(m_pFMODChannelGroup)
            m_apChannelGroup[i].Create(m_pFMODChannelGroup, 0)

def Release(self) -> None:
    NTL_FUNCTION("CNtlSoundManager::Release")

    if m_pMasterDSP:
        NTL_DELETE(m_pMasterDSP)

    for i in range(CHANNEL_GROUP_FIRST, NUM_CHANNEL_GROUP):
        if m_apChannelGroup[i]:
            m_apChannelGroup[i].Destory()
            NTL_DELETE(m_apChannelGroup[i])

    if m_pSubSystem:
        m_pSubSystem.Destroy()
        NTL_DELETE(m_pSubSystem)

    if m_pMasterChannelGroup:
        m_pMasterChannelGroup.release()
        m_pMasterChannelGroup = None

    CNtlSound.Shutdown()

    if CNtlSoundGlobal.m_pFMODSystem:
        CNtlSoundGlobal.m_pFMODSystem.close()
        CNtlSoundGlobal.m_pFMODSystem.release()
        CNtlSoundGlobal.m_pFMODSystem = None

    NTL_RETURNVOID()

def Reset(self) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    for i in range(0, NUM_CHANNEL_GROUP):
        m_apChannelGroup[i].Reset()

def SetListenerPosition(self, fXPos, fYPos, fZPos) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    listenerPos = [ dCONVERT_COORDINATE_X(fXPos), fYPos, fZPos ]
    CNtlSoundGlobal.m_pFMODSystem.set3DListenerAttributes(0, listenerPos, 0, 0, 0)

def NormalizeVector(vec) -> "FMOD_VECTOR":
    length = sqrt(vec.x * vec.x + vec.y * vec.y + vec.z * vec.z)
    normalizedVec = [ vec.x / length, vec.y / length, vec.z / length ]
    return normalizedVec

def SetListenerPosition(self, fXPos, fYPos, fZPos, fXFoward, fYFoward, fZFoward, fXUp, fYUp, fZUp) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    listenerPos = [ dCONVERT_COORDINATE_X(fXPos), fYPos, fZPos ]
    listenerFoward = [ dCONVERT_COORDINATE_X(fXFoward), fYFoward, fZFoward ]
    listenerUp = [ dCONVERT_COORDINATE_X(fXUp), fYUp, fZUp ]

    # Normalize the forward and up vectors
    listenerFoward = NormalizeVector(listenerFoward)
    listenerUp = NormalizeVector(listenerUp)

    CNtlSoundGlobal.m_pFMODSystem.set3DListenerAttributes(0, listenerPos, 0, listenerFoward, listenerUp)

def Play(self, pParameta) -> "int":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return SOUNDRESULT_OK

    #
    # // When you take a play position log
    # char pcResult[256] = "";
    # sprintf_s(pcResult, "Group : %s, File : %s, X : %f, Y : %f, Z : %f, Volmue : %f, mix : %f, max : %f\n", GetChannelGroupName(iChannelGroup), pcName, fXPos, fYPos, fZPos, fVolume, fMinDistance, fMaxDistance);
    # NtlLogFilePrint(pcResult);

    if IsProhibition(pParameta.iChannelGroup):
        return SOUNDRESULT_PROHIBITION_STATE

    if pParameta.iChannelGroup == CHANNEL_GROUP_FLASH_MUSIC:
        return SOUNDRESULT_DISABLE_FLASH_MUSIC

    result: "FMOD_RESULT" = None

    # Check if you can play a new sound
    iResult = CanPlay(pParameta)
    #DBO_WARNING_MESSAGE("CanPlay: iResult: " << iResult);
    if iResult == SOUNDRESULT_RECOVERY_FROM_FADE_OUT:
        pWeatherGroup = CNtlWeatherGroup( m_apChannelGroup[CHANNEL_GROUP_WEATHER_MUSIC] )
        pParameta.hHandle = pWeatherGroup.GetRecoverySoundHandle()

        return SOUNDRESULT_OK
    elif iResult != SOUNDRESULT_OK:
        return iResult

    # Adjust sound attenuation range
    if pParameta.fMinDistance + MIN_DISTANCE_BETWEEN_MINMAX >= pParameta.fMaxDistance:
        Logic_NtlSoundLog("CNtlSoundManager::Play, The min distance is longer far than max distacne", pParameta.iChannelGroup, pParameta.pcFileName)
        pParameta.fMinDistance = pParameta.fMaxDistance - MIN_DISTANCE_BETWEEN_MINMAX

    fullName = CNtlSoundGlobal.m_strFilePath + pParameta.pcFileName


    #/////////////////////////////////////////////////////////////////////////////////////////////////////
    # Sound 데이터 초기화
    #/////////////////////////////////////////////////////////////////////////////////////////////////////
    pSound = NTL_NEW CNtlSound(Logic_GetNewSoundHandle(), pParameta.pcFileName )
    pSound.m_iChannelGroup = pParameta.iChannelGroup
    pSound.m_eState = SPS_PLAYING
    pSound.m_bLoop = pParameta.bLoop
    pSound.m_tVolume.fMainVolume = Logic_GetFMODValidVolume(pParameta.fVolume)
    pSound.m_tVolume.fFadeVolume = 1.
    pSound.m_tVolume.fWhenMoviePlayVolume = 1.
    pSound.m_fXPos = pParameta.fXPos
    pSound.m_fYPos = pParameta.fYPos
    pSound.m_fZPos = pParameta.fZPos
    pSound.m_fMinDistance = pParameta.fMinDistance
    pSound.m_fMaxDistance = pParameta.fMaxDistance

    #/////////////////////////////////////////////////////////////////////////////////////////////////////
    # Sound Call in
    #/////////////////////////////////////////////////////////////////////////////////////////////////////
    match pParameta.iChannelGroup:
        case CHANNEL_GROUP_UI_SOUND:
            case CHANNEL_GROUP_WEATHER_EFFECT_SOUND:
                case CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE:
                    result = API_Create_Sound(pSound, pParameta, d2D_SOUND_MODE, fullName)
        break
        case CHANNEL_GROUP_JINGLE_MUSIC:
            case CHANNEL_GROUP_FLASH_MUSIC:
                case CHANNEL_GROUP_BGM:
                    case CHANNEL_GROUP_AMBIENT_MUSIC:
                        case CHANNEL_GROUP_WEATHER_MUSIC:
                            result = API_Create_Stream(pSound, pParameta, d2D_SOUND_MODE, fullName)
        break
        case CHANNEL_GROUP_AVATAR_VOICE_SOUND:
            case CHANNEL_GROUP_AVATAR_EFFECT_SOUND:
                iCount = 0

                iCount += m_apChannelGroup[CHANNEL_GROUP_AVATAR_VOICE_SOUND].GetPlayingChannels()
                iCount += m_apChannelGroup[CHANNEL_GROUP_AVATAR_EFFECT_SOUND].GetPlayingChannels()
                iCount += m_apChannelGroup[CHANNEL_GROUP_VOICE_SOUND].GetPlayingChannels()
                iCount += m_apChannelGroup[CHANNEL_GROUP_EFFECT_SOUND].GetPlayingChannels()
                if iCount >= MAX_EFFECT_CHANNELS:
                    pSound.Release()
                    return SOUNDRESULT_MAX_EFFECT_CHANNELS

                result = API_Create_Sound(pSound, pParameta, d2D_SOUND_MODE, fullName)
        break
        case CHANNEL_GROUP_VOICE_SOUND:
            case CHANNEL_GROUP_EFFECT_SOUND:
                iCount = 0

                iCount += m_apChannelGroup[CHANNEL_GROUP_AVATAR_VOICE_SOUND].GetPlayingChannels()
                iCount += m_apChannelGroup[CHANNEL_GROUP_AVATAR_EFFECT_SOUND].GetPlayingChannels()
                iCount += m_apChannelGroup[CHANNEL_GROUP_VOICE_SOUND].GetPlayingChannels()
                iCount += m_apChannelGroup[CHANNEL_GROUP_EFFECT_SOUND].GetPlayingChannels()
                if iCount >= MAX_EFFECT_CHANNELS:
                    pSound.Release()
                    return SOUNDRESULT_MAX_EFFECT_CHANNELS

                result = API_Create_Sound(pSound, pParameta, d3D_SOUND_MODE, fullName)
        break
        case CHANNEL_GROUP_OBJECT_MUSIC:
            pEnvironmentGroup = CNtlObjectGroup(m_apChannelGroup[pParameta.iChannelGroup])
            fL = LengthFromListenerToSound(pParameta.fXPos, pParameta.fYPos, pParameta.fZPos)
            #DBO_WARNING_MESSAGE("fL: " << fL << ", pParameta->fMaxDistance: " << pParameta->fMaxDistance);
            if fL > pParameta.fMaxDistance:
                if Logic_IsExistFile(fullName.c_str()) == False:
                    Logic_NtlSoundLog("CNtlSoundManager::Play, Not exist sound file", CHANNEL_GROUP_OBJECT_MUSIC, pSound.m_strName.c_str())
                    pSound.Release()
                    return SOUNDRESULT_NOT_EXIST_FILE

                pEnvironmentGroup.StoreSleepingSound(pSound)

                pParameta.hHandle = pSound.m_hHandle

                return SOUNDRESULT_OK

            result = API_Create_Stream(pSound, pParameta, d3D_SOUND_MODE, fullName)
        break
        case _:
            Logic_NtlSoundLog("CNtlSoundManager::Play, Invalid channel group", pSound.m_strName.c_str())
            pSound.Release()
            return SOUNDRESULT_INVALID_CHANNELGROUP
        break
    #DBO_WARNING_MESSAGE("CREATE SOUND RESULT: " << result);
    if result != FMOD_OK:
        pSound.FreeMemoryData()
        Logic_NtlSoundLog("CNtlSoundManager::Play, fail to create sound or stream", result, pParameta.pcFileName)
        pSound.Release()
        return SOUNDRESULT_NOT_CREATED_SOUND

    #/////////////////////////////////////////////////////////////////////////////////////////////////////
    # Play Sound
    #/////////////////////////////////////////////////////////////////////////////////////////////////////
    # Do not play sound until the third argument is set to true to finish setting all sounds.
    result = CNtlSoundGlobal.m_pFMODSystem.playSound(pSound.m_pFMODSound, 0, True, &(pSound.m_pFMODChannel) )
    #DBO_WARNING_MESSAGE("PLAY SOUND RESULT: " << result);
    if result != FMOD_OK:
        pSound.FreeMemoryData()
        Logic_NtlSoundLog("CNtlSoundManager::Play, fail to play sound", result, pSound.m_strName.c_str())
        pSound.Release()
        return SOUNDRESULT_FAIL_PLAY

    match pSound.m_iChannelGroup:
        case CHANNEL_GROUP_VOICE_SOUND:
            case CHANNEL_GROUP_EFFECT_SOUND:
                case CHANNEL_GROUP_OBJECT_MUSIC:
                    pos = [ dCONVERT_COORDINATE_X(pSound.m_fXPos), pSound.m_fYPos, pSound.m_fZPos]
                    vel = [ dCONVERT_COORDINATE_X(0.0), 0.0, 0.0 ]

                    pSound.m_pFMODChannel.set3DAttributes(pos, vel)
                    pSound.SetMinMax(pSound.m_fMinDistance, pSound.m_fMaxDistance)
        break

    pSound.m_pFMODChannel.setVolume( Logic_CalcPlayVolume(pSound.m_tVolume) )
    #DBO_WARNING_MESSAGE("Volume: " << Logic_CalcPlayVolume(&pSound->m_tVolume) << ", pSound->m_hHandle: " << pSound->m_hHandle);

    EStoreResult = m_apChannelGroup[pParameta.iChannelGroup].StoreSound(pSound, pParameta)

    match EStoreResult:
        case STORE_READY_TO_PLAY:
            # I actually play the sound.
            pSound.m_pFMODChannel.setPaused(False)
        break
        case STORE_LIST:
            pParameta.hHandle = pSound.m_hHandle
            pSound.Release()
            return SOUNDRESULT_OK
        break
        case STORE_FAIL:
            pSound.Release()
            return SOUNDRESULT_FAILT_STORE_SOUND
        break
        case _:
            NTL_ASSERT(False, "CNtlSoundManager::Play, Invalid eStoreResult type")
        break


    # Handle returned
    pParameta.hHandle = pSound.m_hHandle

    CNtlSoundGlobal.m_setPlayingSoundHandle.insert(pParameta.hHandle)

    return SOUNDRESULT_OK

def ReplayEnvironmentSound(self, pSound) -> "int":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return SOUNDRESULT_OK
    #
    # // 플레이 위치 로그를 찍을 때
    # char pcResult[256] = "";
    # sprintf_s(pcResult, "Group : %s, File : %s, X : %f, Y : %f, Z : %f, Volmue : %f, mix : %f, max : %f\n", GetChannelGroupName(iChannelGroup), pcName, fXPos, fYPos, fZPos, fVolume, fMinDistance, fMaxDistance);
    # NtlLogFilePrint(pcResult);

    result: "FMOD_RESULT" = None

    # 새로운 사운드를 플레이 할 수 있는 상황인지 체크
    iResult = CanPlay(CHANNEL_GROUP_OBJECT_MUSIC, pSound.m_strName.c_str(), pSound.m_fXPos, pSound.m_fYPos, pSound.m_fZPos)
    if iResult != SOUNDRESULT_OK:
        return iResult

    fullName = CNtlSoundGlobal.m_strFilePath + pSound.m_strName


    #/////////////////////////////////////////////////////////////////////////////////////////////////////
    # Sound를 불러들인다
    #/////////////////////////////////////////////////////////////////////////////////////////////////////
    pEnvironmentGroup = CNtlObjectGroup(m_apChannelGroup[CHANNEL_GROUP_OBJECT_MUSIC])
    if LengthFromListenerToSound(pSound.m_fXPos, pSound.m_fYPos, pSound.m_fZPos) > pSound.m_fMaxDistance:
        return SOUNDRESULT_OK


    mode = d3D_SOUND_MODE

    #/< Sound ¹Ýº¹ ¿¬ÁÖ
    if pSound.m_bLoop:
        mode |= FMOD_LOOP_NORMAL

    if g_fnCallback_LoadSound_from_Memory:
        pData = None
        exinfo: "FMOD_CREATESOUNDEXINFO" = None
        memset(exinfo, 0, len(FMOD_CREATESOUNDEXINFO))
        exinfo.cbsize = len(FMOD_CREATESOUNDEXINFO)

        (*g_fnCallback_LoadSound_from_Memory)(fullName.c_str(), (void**)&pSound.pMemoryData, (int*)&exinfo.length)

        if pSound.pMemoryData:
            mode |= FMOD_OPENMEMORY
            result = CNtlSoundGlobal.m_pFMODSystem.createStream(pSound.pMemoryData, mode, exinfo, &(pSound.m_pFMODSound) )
        else:
            result = FMOD_ERR_MEMORY_CANTPOINT
    else:
        result = CNtlSoundGlobal.m_pFMODSystem.createStream(fullName.c_str(), mode, 0, &(pSound.m_pFMODSound) )


    if result != FMOD_OK:
        pSound.FreeMemoryData()
        Logic_NtlSoundLog("CNtlSoundManager::ReplayEnvironmentSound, fail to create environment sound", result, pSound.m_strName.c_str())
        return SOUNDRESULT_NOT_CREATED_SOUND

    #/////////////////////////////////////////////////////////////////////////////////////////////////////
    # Sound를 연주한다
    #/////////////////////////////////////////////////////////////////////////////////////////////////////
    # 3번째 인자를 true를 주어 모든 사운드의 세팅이 끝날 때 까지 사운드 플레이를 하지 않는다.
    result = CNtlSoundGlobal.m_pFMODSystem.playSound(pSound.m_pFMODSound, 0, True, &(pSound.m_pFMODChannel) )
    if result != FMOD_OK:
        pSound.FreeMemoryData()
        Logic_NtlSoundLog("CNtlSoundManager::ReplayEnvironmentSound, fail to play environment sound", result)
        return SOUNDRESULT_FAIL_PLAY

    pos = [ dCONVERT_COORDINATE_X(pSound.m_fXPos), pSound.m_fYPos, pSound.m_fZPos ]
    vel = [ dCONVERT_COORDINATE_X(0.0), 0.0, 0.0 ]

    pSound.m_pFMODChannel.set3DAttributes(pos, vel)
    pSound.m_pFMODChannel.setVolume( Logic_CalcPlayVolume( &(pSound.m_tVolume) ) )
    pSound.SetMinMax(pSound.m_fMinDistance, pSound.m_fMaxDistance)


    # 실제로 사운드를 플레이 한다.
    pSound.m_pFMODChannel.setPaused(False)


    # soundInfo¿¡ ºÎ°¡Á¤º¸ ÀÔ·Â
    pSound.m_iChannelGroup = CHANNEL_GROUP_OBJECT_MUSIC
    pSound.m_strName = pSound.m_strName


    # Channel Group에 연주정보를 저장한다
    EStoreResult = m_apChannelGroup[CHANNEL_GROUP_OBJECT_MUSIC].StoreSound(pSound, None)
    match EStoreResult:
        case STORE_READY_TO_PLAY:
            # 실제로 사운드를 플레이 한다.
            pSound.m_pFMODChannel.setPaused(False)
            break
        case STORE_LIST:
            pSound.Release()
            return SOUNDRESULT_OK
            break
        case STORE_FAIL:
            pSound.Release()
            return SOUNDRESULT_FAILT_STORE_SOUND
        case _:
            NTL_ASSERT(False, "CNtlSoundManager::ReplayEnvironmentSound, Invalid eStoreResult type")
            break

    pSound.m_eState = SPS_PLAYING

    CNtlSoundGlobal.m_setPlayingSoundHandle.insert(pSound.m_hHandle)

    return SOUNDRESULT_OK

def Replay(self, pSound) -> "int":
    if not pSound:
        return SOUNDRESULT_INVALID_HANDLE_PTR

    fullName = CNtlSoundGlobal.m_strFilePath + pSound.m_strName

    result = CNtlSoundGlobal.m_pFMODSystem.playSound(pSound.m_pFMODSound, 0, False, &(pSound.m_pFMODChannel) )

    if result != FMOD_OK:
        Logic_NtlSoundLog("CNtlSoundManager::Replay, fail to play", result, pSound.m_strName.c_str())
        pSound.Release()
        return SOUNDRESULT_FAIL_PLAY

    CNtlSoundGlobal.m_setPlayingSoundHandle.insert(pSound.m_hHandle)

    return SOUNDRESULT_OK

def Stop(self, rHandle) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        rHandle = INVALID_SOUND_HANDLE
        return

    if rHandle == INVALID_SOUND_HANDLE:
        return

    for i in range(0, NUM_CHANNEL_GROUP):
        if m_apChannelGroup[i].Stop(rHandle):
            break

    # 사운드 핸들이 가지고 있는 sNtlSound의 데이터의 무결성은 보장하지 않는다.
    # 가지고 있는 사운드 핸들에 해당하는 sNtlSound의 플레이가 끝나서 데이터가 존재하지 않을 수도 있다.
    # 어쨋든 Stop을 호출하면 INVALID_SOUND_HANDLE을 넣어주자
    rHandle = INVALID_SOUND_HANDLE

def StopGroup(self, iChannelGroup) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    m_apChannelGroup[iChannelGroup].StopGroup()

def SetSoundPosition(self, hHandle, fPosX, fPosY, fPosZ) -> "int":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return 0

    pSound = GetSound(hHandle)
    if pSound:
        # If object music is stopped playing, let it play again
        if pSound.m_iChannelGroup == CHANNEL_GROUP_OBJECT_MUSIC and pSound.m_eState == SPS_SLEEP:
            pSound.m_fXPos = fPosX
            pSound.m_fYPos = fPosY
            pSound.m_fZPos = fPosZ

            ReplayEnvironmentSound(pSound)
        else:
            if pSound.m_pFMODChannel:
                pos = [ dCONVERT_COORDINATE_X(fPosX), fPosY, fPosZ ]
                vel = [ dCONVERT_COORDINATE_X(0.0), 0.0, 0.0 ]
                pSound.m_pFMODChannel.set3DAttributes(pos, vel)

                return SOUNDRESULT_OK
            else:
                assert(False)
                return SOUNDRESULT_INVALID_HANDLE_PTR

    return SOUNDRESULT_INVALID_HANDLE_PTR

def SetMinMaxDistance(self, hHandle, fMinDistance, fMaxDistance) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    pSound = GetSound(hHandle)
    if not pSound:
        return

    pSound.SetMinMax(fMinDistance, fMaxDistance)

def GetMinMaxDistance(self, hHandle, fMinDistance, fMaxDistance) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        fMinDistance = -1
        fMaxDistance = -1
        return

    pSound = GetSound(hHandle)
    if not pSound:
        return

    fMinDistance = pSound.m_tMinMax.fMin * CNtlSoundGlobal.m_fMinMaxRate
    fMaxDistance = pSound.m_tMinMax.fMax * CNtlSoundGlobal.m_fMinMaxRate

def Update(self, fElapsed) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    # Inside the update of channel, things like 3D sound,
    # virtual channel updates, and emulated voice updates are executed.
    CNtlSoundGlobal.m_pFMODSystem.update()

    iBeforeChannelCount = 0, iAfterChannelCount = 0
    CNtlSoundGlobal.m_pFMODSystem.getChannelsPlaying(iBeforeChannelCount)

    # °¢ Ã¤³Î Update
    for i in range(CHANNEL_GROUP_FIRST, NUM_CHANNEL_GROUP):
        m_apChannelGroup[i].Update(fElapsed)

    CNtlSoundGlobal.m_pFMODSystem.getChannelsPlaying(iAfterChannelCount)

    # If there is a channel released after each channel update, play the channel that was terminated.
    if iBeforeChannelCount > iAfterChannelCount:
        for i in range(0, iBeforeChannelCount - iAfterChannelCount):
            pSound = (m_apChannelGroup[CHANNEL_GROUP_OBJECT_MUSIC]).GetReleasedSoundbyPriority()
            if pSound:
                iResult = ReplayEnvironmentSound(pSound)

                if iResult == SOUNDRESULT_OK:
                    (m_apChannelGroup[CHANNEL_GROUP_OBJECT_MUSIC]).SuccessRelay()
                else:
                    break


    # Environment Group Post Update
    listenerPos: "FMOD_VECTOR" = None
    pEnvironmentGroup = CNtlObjectGroup(m_apChannelGroup[CHANNEL_GROUP_OBJECT_MUSIC])

    CNtlSoundGlobal.m_pFMODSystem.get3DListenerAttributes(0, listenerPos, 0, 0, 0)

    listenerPos.x = dCONVERT_COORDINATE_X(listenerPos.x)
    pEnvironmentGroup.PostUpdate(listenerPos.x, listenerPos.y, listenerPos.z)

    #Fade In/Out Update
    #GetFadeInOut()->Update();

def SetValidGroupRange(self, iChannelGroup, fRange) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    m_apChannelGroup[iChannelGroup].SetValidGroupRange(fRange)

def GetValidGroupRange(self, iChannelGroup) -> "float":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return 0.

    return m_apChannelGroup[iChannelGroup].GetValidGroupRange()

def GetSoundName(self, hHandle) -> "char":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return None

    for i in range(CHANNEL_GROUP_FIRST, NUM_CHANNEL_GROUP):
        # 어차피 어떤 채널 그룹인지를 알아야 하기에 각각의 채널 그룹을 검색해야 한다
        pSound = m_apChannelGroup[i].GetSound(hHandle)
        if pSound:
            return pSound.m_strName.c_str()

    return None

def SetMasterVolume(self, fVolume) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    if not m_pMasterChannelGroup:
        return

    CNtlSoundGlobal.m_tMasterVolume.fMainVolume = Logic_GetFMODValidVolume(fVolume)

    fResultVolume = Logic_CalcPlayVolume(CNtlSoundGlobal.m_tMasterVolume)
    #DBO_WARNING_MESSAGE("SetMasterVolume: fVolume=" << fVolume << ", fResultVolume=" << fResultVolume);
    m_pMasterChannelGroup.setVolume(fResultVolume)

def GetMasterVolume(self) -> "float":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return -1

    return CNtlSoundGlobal.m_tMasterVolume.fMainVolume

def SetMasterEffect(self, eType) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    if m_mapMasterDSP.find(eType) != m_mapMasterDSP.end():
        return

    pDSP = None
    result = CNtlSoundGlobal.m_pFMODSystem.createDSPByType(eType, pDSP)
    if result == FMOD_OK and pDSP:
        m_pMasterChannelGroup.addDSP(0, pDSP)
        pDSP.setActive(True)
        m_mapMasterDSP[eType] = pDSP

def ReleaseMasterEffect(self, eType) -> None:
    it = m_mapMasterDSP.find(eType)
    if it != m_mapMasterDSP.end():
        pDSP = it.second
        pDSP.setActive(False)
        m_pMasterChannelGroup.removeDSP(pDSP)
        pDSP.release()
        m_mapMasterDSP.erase(it)

def SetGroupVolume(self, iChannelGroup, fVolume) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    m_apChannelGroup[iChannelGroup].SetGroupVolume(fVolume)

def GetGroupVolume(self, iChannelGroup) -> "float":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return 1.

    return m_apChannelGroup[iChannelGroup].GetGroupVolume()

def SetGroupEffect(self, iChannelGroup, eType) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    if m_mapGroupDSP[iChannelGroup].find(eType) != m_mapGroupDSP[iChannelGroup].end():
        return

    pDSP = None
    result = CNtlSoundGlobal.m_pFMODSystem.createDSPByType(eType, pDSP)
    if result == FMOD_OK and pDSP:
        m_apChannelGroup[iChannelGroup].GetFMODChannelGroup().addDSP(0, pDSP)
        pDSP.setActive(True)
        m_mapGroupDSP[iChannelGroup][eType] = pDSP

def ReleaseGroupEffect(self, iChannelGroup, eType) -> None:
    it = m_mapGroupDSP[iChannelGroup].find(eType)
    if it != m_mapGroupDSP[iChannelGroup].end():
        pDSP = it.second
        pDSP.setActive(False)
        m_apChannelGroup[iChannelGroup].GetFMODChannelGroup().removeDSP(pDSP)
        pDSP.release()
        m_mapGroupDSP[iChannelGroup].erase(it)

def SetChannelVolume(self, hHandle, fVolume) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    for i in range(CHANNEL_GROUP_FIRST, NUM_CHANNEL_GROUP):
        if m_apChannelGroup[i].SetChannelVolume(hHandle, fVolume):
            return

def GetChannelVolume(self, hHandle) -> "float":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return -1.

    pSound = GetSound(hHandle)
    if pSound:
        return pSound.m_tVolume.fMainVolume

    return -1.

def SetChannelEffect(self, hHandle, eType) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    pSound = GetSound(hHandle)
    if pSound and pSound.m_pFMODChannel:
        pDSP = None
        result = CNtlSoundGlobal.m_pFMODSystem.createDSPByType(eType, pDSP)
        if result == FMOD_OK and pDSP:
            pSound.m_pFMODChannel.addDSP(0, pDSP)
            pDSP.setActive(True)

def ReleaseChannelEffect(self, hHandle, eType) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    pSound = GetSound(hHandle)
    if pSound and pSound.m_pFMODChannel:
        numDSPs = 0
        pSound.m_pFMODChannel.getNumDSPs(numDSPs)

        for i in range(0, numDSPs):
            pDSP = None
            pSound.m_pFMODChannel.getDSP(i, pDSP)
            if pDSP:
                type: "FMOD_DSP_TYPE" = None
                pDSP.getType(type)
                if type == eType:
                    pDSP.setActive(False)
                    pSound.m_pFMODChannel.removeDSP(pDSP)
                    pDSP.release()
                    break

def CanPlay(self, pParameta) -> "int":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return SOUNDRESULT_OK

    if not IsExistGroup(pParameta.iChannelGroup):
        Logic_NtlSoundLog("CNtlSoundManager::CanPlay, Not exist channel group", pParameta.iChannelGroup, pParameta.pcFileName)
        return SOUNDRESULT_INVALID_CHANNELGROUP

    if not pParameta.pcFileName or strlen(pParameta.pcFileName) == 0:
        Logic_NtlSoundLog("CNtlSoundManager::CanPlay, Empty sound file name", pParameta.iChannelGroup, pParameta.pcFileName)
        return SOUNDRESULT_EMPTY_FILENAME

    # Checks whether the sound range is playable in each channel group
    if not IsValidGroupRange(pParameta.iChannelGroup, pParameta.fXPos, pParameta.fYPos, pParameta.fZPos):
        # #ifdef SOUND_DEBUG_LOG
        Logic_NtlSoundLog("CNtlSoundManager::CanPlay, out of range", pParameta.iChannelGroup, pParameta.pcFileName)
        # #endif
        return SOUNDRESULT_OUT_OF_RANGE

    iResult: "int" = None

    # °¢ channelGroup ´Ü¿¡¼­ÀÇ Play °¡´É ¿©ºÎ ÆÇ´Ü
    iResult = m_apChannelGroup[pParameta.iChannelGroup].CanPlay(pParameta.pcFileName)
    if iResult != SOUNDRESULT_OK:
        return iResult

    # no more extra channels
    # Stop any channels in the most subchannel group and play a new sound
    # do. If the sound you want to play is the lowest group, it will not play.
    # Also, Jingle Music, BGM groups are not interrupted due to their priority.
    iChannelCount = 0
    CNtlSoundGlobal.m_pFMODSystem.getChannelsPlaying(iChannelCount)

    if iChannelCount >= MAX_DBO_CHANNELS:
        iLowRankChannelGroup = NUM_CHANNEL_GROUP - 1
        uiCurChannelCount: "int" = None  # 채널 그룹에 속한 플레이중인 채널

        while True:  # was: for(; iLowRankChannelGroup > pParameta->iChannelGroup && iLowRankChannelGroup > CHANNEL_GROUP_AMBIENT_MUSIC ; --iLowRankChannelGroup)  TODO(snake): figure out what this loop does
            uiCurChannelCount = m_apChannelGroup[iLowRankChannelGroup].GetPlayingChannels()

            if uiCurChannelCount > 0:
                if m_apChannelGroup[iLowRankChannelGroup].ReleaseLowRankChannel():
                    return SOUNDRESULT_OK

    return SOUNDRESULT_OK

def CanPlay(self, iChannelGroups, pcName, fPosX, fPosY, fPosZ) -> "int":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return SOUNDRESULT_OK

    if not IsExistGroup(iChannelGroups):
        Logic_NtlSoundLog("CNtlSoundManager::CanPlay, Not exist channel group", iChannelGroups, pcName)
        return SOUNDRESULT_INVALID_CHANNELGROUP

    if not pcName or strlen(pcName) == 0:
        Logic_NtlSoundLog("CNtlSoundManager::CanPlay, Empty sound file name", iChannelGroups, pcName)
        return SOUNDRESULT_EMPTY_FILENAME

    # 각 채널그룹별 연주 가능한 지역 범위의 사운드인지 검사
    if not IsValidGroupRange(iChannelGroups, fPosX, fPosY, fPosZ):
        # #ifdef SOUND_DEBUG_LOG
        Logic_NtlSoundLog("CNtlSoundManager::CanPlay, out of range", iChannelGroups, pcName)
        # #endif
        return SOUNDRESULT_OUT_OF_RANGE

    iResult: "int" = None

    # °¢ channelGroup ´Ü¿¡¼­ÀÇ Play °¡´É ¿©ºÎ ÆÇ´Ü
    iResult = m_apChannelGroup[iChannelGroups].CanPlay(pcName)
    if iResult != SOUNDRESULT_OK:
        return iResult

    # 더 이상 여분의 채널이 없을 시
    # 가장 하위 채널 그룹의 임의의 채널을 중단시키고 새로운 사운드를 플레이
    # 한다. 새로 플레이하려는 사운드가 최하위 그룹이라면 플레이되지 않는다.
    # 또한 Jingle Music, BGM 그룹은 우선순위에 영향을 받아 중단되지 않는다.
    iChannelCount = 0
    CNtlSoundGlobal.m_pFMODSystem.getChannelsPlaying(iChannelCount)

    if iChannelCount >= MAX_DBO_CHANNELS:
        iLowRankChannelGroup = NUM_CHANNEL_GROUP - 1
        uiCurChannelCount: "int" = None  # 채널 그룹에 속한 플레이중인 채널

        while True:  # was: for(; iLowRankChannelGroup > iChannelGroups && iLowRankChannelGroup > CHANNEL_GROUP_AMBIENT_MUSIC ; --iLowRankChannelGroup)  TODO(snake): figure out what this loop does
            uiCurChannelCount = m_apChannelGroup[iLowRankChannelGroup].GetPlayingChannels()

            if uiCurChannelCount > 0:
                if m_apChannelGroup[iLowRankChannelGroup].ReleaseLowRankChannel():
                    return SOUNDRESULT_OK

    return SOUNDRESULT_OK

def IsValidGroupRange(self, iChannelGroup, fPosX, fPosY, fPosZ) -> "bool":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return False

    match iChannelGroup:
        case CHANNEL_GROUP_UI_SOUND:
            case CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE:
                case CHANNEL_GROUP_JINGLE_MUSIC:
                    case CHANNEL_GROUP_FLASH_MUSIC:
                        case CHANNEL_GROUP_BGM:
                            case CHANNEL_GROUP_AMBIENT_MUSIC:
                                case CHANNEL_GROUP_OBJECT_MUSIC:
                                    case CHANNEL_GROUP_WEATHER_MUSIC:
                                        break
        case CHANNEL_GROUP_AVATAR_VOICE_SOUND:
            case CHANNEL_GROUP_AVATAR_EFFECT_SOUND:
                case CHANNEL_GROUP_VOICE_SOUND:
                    case CHANNEL_GROUP_EFFECT_SOUND:
                        case CHANNEL_GROUP_WEATHER_EFFECT_SOUND:
                            # When requesting Play from PLSound, set the position to 0,0,0 so that you cannot actually hear the sound.
                            # It is a structure that readjusts the position after Play request
                            #if( LengthFromListenerToSound(fPosX, fPosY, fPosZ) > m_apChannelGroup[iChannelGroup]->GetValidGroupRange() )
                            #	return false;

                            break
        case _:
            NTL_ASSERT(False, "CNtlSoundManager::IsValidGroupRange, Invalid sound channel group type : " << iChannelGroup)
            break

    return True

def LengthFromListenerToSound(self, fPosX, fPosY, fPosZ) -> "float":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return 0.

    listenerPos: "FMOD_VECTOR" = None
    CNtlSoundGlobal.m_pFMODSystem.get3DListenerAttributes(0, listenerPos, 0, 0, 0)

    listenerPos.x = dCONVERT_COORDINATE_X(listenerPos.x)

    x = (listenerPos.x - fPosX)
    y = (listenerPos.y - fPosY)
    z = (listenerPos.z - fPosZ)

    fLength = sqrt( x*x + y*y + z*z )

    return fLength

def GetSound(self, hHandle) -> "CNtlSound":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return None

    pSound: "CNtlSound" = None
    for i in range(CHANNEL_GROUP_FIRST, NUM_CHANNEL_GROUP):
        pSound = m_apChannelGroup[i].GetSound(hHandle)
        if pSound:
            return pSound

    return None

def FadeIn(self, iGroup, fDestVolume, ulTime) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    GetFadeInOut().FadeIn(m_apChannelGroup[iGroup], fDestVolume, ulTime)

def FadeOut(self, iGroup, fDestVolume, ulTime) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    GetFadeInOut().FadeOut(m_apChannelGroup[iGroup], fDestVolume, ulTime)

def FadeIn(self, hHandle, fDestVolume, ulTime) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    pSound = GetSound(hHandle)
    if pSound:
        GetFadeInOut().FadeIn(pSound, fDestVolume, ulTime)

def FadeOut(self, hHandle, fDestVolume, ulTime) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    pSound = GetSound(hHandle)
    if pSound:
        GetFadeInOut().FadeOut(pSound, fDestVolume, ulTime)
def GetPlayingChannels(self) -> "int":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return 0

    iChannels: "int" = None
    CNtlSoundGlobal.m_pFMODSystem.getChannelsPlaying(iChannels)
    return iChannels

def SetMute(self, bMute) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    if m_pMasterChannelGroup:
        m_pMasterChannelGroup.setMute(bMute)

def SetMute(self, iChannelGroup, bMute) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    m_apChannelGroup[iChannelGroup].SetMute(bMute)

def IsMute(self, iChannelGroup) -> "bool":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return False

    return m_apChannelGroup[iChannelGroup].IsMute()

def SetProhibition(self, iChannelGroup, bProhibition) -> None:
    if not CNtlSoundGlobal.m_pFMODSystem:
        return

    m_apChannelGroup[iChannelGroup].SetProhibition(bProhibition)

def IsProhibition(self, iChannelGroup) -> "RwBool":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return False

    return m_apChannelGroup[iChannelGroup].IsProhibition()

def IsExistGroup(self, iChannelGroup) -> "bool":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return False

    if CHANNEL_GROUP_FIRST <= iChannelGroup and iChannelGroup < NUM_CHANNEL_GROUP:
        return True

    return False

def GetChannelGroup(self, iChannelGroup) -> "CNtlChannelGroup":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return None

    return m_apChannelGroup[iChannelGroup]

def GetGroupName(self, iChannelGroup) -> "char":
    if not CNtlSoundGlobal.m_pFMODSystem:
        return None

    acBuffer = ""
    pChannelGroup = m_apChannelGroup[iChannelGroup].GetFMODChannelGroup()
    pChannelGroup.getName(acBuffer, 256)

    return acBuffer
