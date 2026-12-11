# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlBGMGroup.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlBGMGroup.cpp` (613 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlBGMGroup import *  # noqa: F403 (it is fine)

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)
from NtlSoundGlobal import *  # noqa: F403 (it is fine)
from NtlSoundEvent import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)
from NtlSound import *  # noqa: F403 (it is fine)
from NtlFadeInOut import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlBGMPlayList import *  # noqa: F403 (it is fine)


dDEFAULT_REPLAY_REST_TIME = (10.)
dREST_TIME_AFTER_RANGE_BGM_STOP = (7.)
dREST_TIME_LEAVE_WORLD_CONCEPT = (60.)


def __init__(self, eGroup):
    super().__init__()  # was a C++ initializer list: CNtlChannelGroup(eGroup)
    ,m_fReplayElapsed(dDEFAULT_REPLAY_REST_TIME)
,m_pBGMPlayList(None)
    m_tPlaySound.hHandle = INVALID_SOUND_HANDLE
    m_tPlaySound.eType = INVALID_BGM_TYPE

    m_tPostSound.hHandle = INVALID_SOUND_HANDLE
    m_tPostSound.eType = INVALID_BGM_TYPE

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pChannelGroup, uiSoundDuplicatoin=0 */) -> "bool":
    m_pBGMPlayList = NTL_NEW CNtlBGMPlayList
    if not m_pBGMPlayList.Create():
        return False

    LinkMsg(g_EventSoundFinishFade)
    LinkMsg(g_EventSoundRestTime)
    LinkMsg(g_EventSoundEventMusic)
    LinkMsg(g_EventSoundAddListShareBGM)
    LinkMsg(g_EventSoundDeleteAllListShareBGM)
    LinkMsg(g_EventSoundShareBGMPlayRate)

    return CNtlChannelGroup.Create(pChannelGroup, uiSoundDuplicatoin)

def Destory(self) -> None:
    if m_pBGMPlayList:
        m_pBGMPlayList.Destroy()
        NTL_DELETE(m_pBGMPlayList)

    UnLinkMsg(g_EventSoundFinishFade)
    UnLinkMsg(g_EventSoundRestTime)
    UnLinkMsg(g_EventSoundEventMusic)
    UnLinkMsg(g_EventSoundAddListShareBGM)
    UnLinkMsg(g_EventSoundDeleteAllListShareBGM)
    UnLinkMsg(g_EventSoundShareBGMPlayRate)

    CNtlChannelGroup.Destory()

def Update(self, fElapsed) -> None:
    Update_Replay(fElapsed)

    CNtlChannelGroup.Update(fElapsed)

def Update_Replay(self, fElapsed) -> None:
    if INVALID_SOUND_HANDLE != m_tPlaySound.hHandle:
        return

    m_fReplayElapsed -= fElapsed
    if m_fReplayElapsed > 0.:
        return
    else:
        m_fReplayElapsed = 0.

    pPLAY_BGM_PARAMETA = m_pBGMPlayList.GetBGM_TopPriority()
    if not pPLAY_BGM_PARAMETA:
        return

    if False == pPLAY_BGM_PARAMETA.bEnableParameta:
        return


    tSoundParam: "sNtlSoundPlayParameta" = None
    tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
    tSoundParam.eBGM_Type = pPLAY_BGM_PARAMETA.eType
    tSoundParam.pcFileName = pPLAY_BGM_PARAMETA.strFileName.c_str()
    tSoundParam.bLoop = pPLAY_BGM_PARAMETA.bLoop

    if SOUNDRESULT_OK == GetSoundManager().Play(tSoundParam):
        m_tPlaySound.hHandle = tSoundParam.hHandle
        m_tPlaySound.eType = pPLAY_BGM_PARAMETA.eType

        m_fReplayElapsed = pPLAY_BGM_PARAMETA.fReplayRestTime
    else:
        m_fReplayElapsed = dDEFAULT_REPLAY_REST_TIME

def StoreSound(self, pSound, pParameta) -> "eStoreResult":
    if m_pBGMPlayList.IsExistMorePriorityBGM(pParameta.eBGM_Type):
        if BGM_TYPE_SHARE_THEME != pParameta.eBGM_Type:
            if BGM_TYPE_LOCAL_THEME == pParameta.eBGM_Type:
                m_pBGMPlayList.AddBGMList(BGM_TYPE_LOCAL_THEME, pParameta.pcFileName)
                return STORE_LIST

            return STORE_FAIL

    if BGM_TYPE_LOCAL_THEME < pParameta.eBGM_Type:
        m_pBGMPlayList.SetLock(BGM_TYPE_SHARE_THEME, True)
        m_pBGMPlayList.SetLock(BGM_TYPE_LOCAL_THEME, True)

    iChannelCount = m_mapGroup.size()
    if iChannelCount == 2:
        StopImmediately(m_tPostSound.hHandle)
        Stop(m_tPlaySound.hHandle)
    elif iChannelCount == 1:
        Stop(m_tPlaySound.hHandle)

    if BGM_TYPE_LOCAL_THEME < pParameta.eBGM_Type:
        m_pBGMPlayList.SetLock(BGM_TYPE_SHARE_THEME, False)
        m_pBGMPlayList.SetLock(BGM_TYPE_LOCAL_THEME, False)


    pSound.m_pFMODChannel.setChannelGroup(m_pMasterLayer)

    if pSound.m_bLoop:
        mode: "FMOD_MODE" = None

        pSound.m_pFMODSound.getMode(mode)

        mode &= not FMOD_LOOP_OFF
        mode &= FMOD_LOOP_NORMAL

        pSound.m_pFMODSound.setMode(mode)
    else:
        mode: "FMOD_MODE" = None

        pSound.m_pFMODSound.getMode(mode)

        mode = FMOD_DEFAULT

        pSound.m_pFMODSound.setMode(mode)

    eResult = CNtlChannelGroup.StoreSound(pSound, pParameta)

    if STORE_READY_TO_PLAY == eResult:
        # 따로 이벤트로 받았을 때만 기록
        if BGM_TYPE_SHARE_THEME != pParameta.eBGM_Type:
            m_pBGMPlayList.AddBGMList(pParameta.eBGM_Type, pParameta.pcFileName)

        m_fReplayElapsed = m_pBGMPlayList.GetRestTime(pParameta.eBGM_Type)

        m_tPlaySound.hHandle = pSound.m_hHandle
        m_tPlaySound.eType = pParameta.eBGM_Type

    return eResult

def Stop(self, hHandle) -> "bool":
    it = m_mapGroup.find(hHandle)
    if it == m_mapGroup.end():
        return False

    pSound = it.second

    if hHandle == m_tPostSound.hHandle:
        # 즉각 해제
        CNtlChannelGroup.Stop(m_tPostSound.hHandle)
        ClearBGMList(m_tPostSound.hHandle)
        return True

    m_tPostSound.hHandle = m_tPlaySound.hHandle
    m_tPostSound.eType = m_tPlaySound.eType

    ClearBGMList(m_tPlaySound.hHandle)


    # 무한루프 무조건 해제후 Fade out
    mode: "FMOD_MODE" = None
    pSound.m_pFMODSound.getMode(mode)
    mode &= not FMOD_LOOP_NORMAL
    mode &= FMOD_LOOP_OFF
    pSound.m_pFMODSound.setMode(mode)


    GetFadeInOut().FadeOut(pSound, 0.0, dBGM_FADE_OUT_TIME)

    return False

def StopImmediately(self, hHandle) -> None:
    it = m_mapGroup.find(hHandle)
    if it == m_mapGroup.end():
        return

    ClearBGMList(hHandle)
    CNtlChannelGroup.Stop(hHandle)

def ClearBGMList(self, hHandle) -> None:
    if m_tPlaySound.hHandle == hHandle:
        if BGM_TYPE_RANGE == m_tPlaySound.eType:
            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_REMOVE_RAGNE_BGM)

        m_pBGMPlayList.ClearBGMList(m_tPlaySound.eType)
        m_tPlaySound.hHandle = INVALID_SOUND_HANDLE
        m_tPlaySound.eType = INVALID_BGM_TYPE
    elif m_tPostSound.hHandle == hHandle:
        if BGM_TYPE_RANGE == m_tPostSound.eType:
            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_REMOVE_RAGNE_BGM)

        m_pBGMPlayList.ClearBGMList(m_tPostSound.eType)
        m_tPostSound.hHandle = INVALID_SOUND_HANDLE
        m_tPostSound.eType = INVALID_BGM_TYPE

def ReleaseFinishedSound(self, fElapsed) -> None:
    mode: "FMOD_MODE" = None

    it = m_mapGroup.begin()
    while it != m_mapGroup.end():
        pSound = it.second
        if pSound.m_pFMODChannel and pSound.m_pFMODSound:
            pSound.m_pFMODChannel.getMode(mode)

            if mode ^ FMOD_LOOP_NORMAL:
                bPlaying: "bool" = None

                # paused 된 사운드도 true 값이 리턴된다
                pSound.m_pFMODChannel.isPlaying(bPlaying)

                if not bPlaying:
                    if m_tPlaySound.hHandle == pSound.m_hHandle:
                        m_tPlaySound.hHandle = INVALID_SOUND_HANDLE
                        m_tPlaySound.eType = INVALID_BGM_TYPE
                    elif m_tPostSound.hHandle == pSound.m_hHandle:
                        m_tPostSound.hHandle = INVALID_SOUND_HANDLE
                        m_tPostSound.eType = INVALID_BGM_TYPE

                    pSound.Release()
                    it = m_mapGroup.erase(it)
                    continue

        it += 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CNtlBGMGroup::HandleEvents")

    if msg.Id == g_EventSoundFinishFade:
        pSound = CNtlSound(msg.pData)

        if pSound:
            it = m_mapGroup.begin()
            while True:  # was: for(; it != m_mapGroup.end(); ++it)  TODO(snake): figure out what this loop does
                if pSound.m_hHandle == (*it.second).m_hHandle:
                    if pSound.m_eState == SPS_PLAY_FADE_OUT:
                        CNtlChannelGroup.Stop(it.first)

                    break
    elif msg.Id == g_EventSoundRestTime:
        pEvent = SNtlEventMusicRestTime( msg.pData )

        if pEvent.byChannelGroup == m_eGroup:
            if pEvent.byBGMType == BGM_TYPE_SHARE_THEME or pEvent.byBGMType == BGM_TYPE_LOCAL_THEME:
                m_pBGMPlayList.SetRestTime(BGM_TYPE_SHARE_THEME, pEvent.fRestTime)
                m_pBGMPlayList.SetRestTime(BGM_TYPE_LOCAL_THEME, pEvent.fRestTime)
            else:
                m_pBGMPlayList.SetRestTime(pEvent.byBGMType, pEvent.fRestTime)

            if m_tPlaySound.hHandle != INVALID_SOUND_HANDLE:
                if m_tPlaySound.eType == pEvent.byBGMType:
                    m_fReplayElapsed = pEvent.fRestTime
    elif msg.Id == g_EventSoundEventMusic:
        pEvent = SNtlEeventMusic( msg.pData )

        match pEvent.byType:
            case EVENT_MUSIC_LEAVE_MAIN_WORLD_CONCEPT:
                if m_tPlaySound.hHandle != INVALID_SOUND_HANDLE:
                    Stop(m_tPlaySound.hHandle)

                # A new world concept, a break that waits for loading to end
                m_fReplayElapsed = dREST_TIME_LEAVE_WORLD_CONCEPT

                break
            case EVENT_MUSIC_START_PVP_BGM:
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                tSoundParam.pcFileName = GSD_BGM_PVP
                tSoundParam.eBGM_Type = BGM_TYPE_PVP
                GetSoundManager().Play(tSoundParam)
                break
            case EVENT_MUSIC_END_PVP_BGM:
                if BGM_TYPE_PVP == m_tPlaySound.eType:
                    Stop(m_tPlaySound.hHandle)

                break
            case EVENT_MUSIC_WAIT_PVP_BGM:
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                tSoundParam.pcFileName = GSD_SYSTEM_NOTICE
                tSoundParam.bLoop = True
                tSoundParam.eBGM_Type = BGM_TYPE_WAIT
                GetSoundManager().Play(tSoundParam)
                break
            case EVENT_MUSIC_END_WAIT:
                if BGM_TYPE_WAIT == m_tPlaySound.eType:
                    Stop(m_tPlaySound.hHandle)
                break
            case EVENT_MUSIC_START_PRIVATE_RANKBATTLE_BGM:
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                tSoundParam.pcFileName = GSD_BGM_PRIVATE_RANKBATTLE
                tSoundParam.eBGM_Type = BGM_TYPE_RANKBATTLE_BATTLE
                GetSoundManager().Play(tSoundParam)
                break
            case EVENT_MUSIC_START_PARTY_RANKBATTLE_BGM:
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                tSoundParam.pcFileName = GSD_BGM_PARTY_RANKBATTLE
                tSoundParam.eBGM_Type = BGM_TYPE_RANKBATTLE_BATTLE
                GetSoundManager().Play(tSoundParam)
                break
            case EVENT_MUSIC_END_PRIVATE_RANKBATTLE_BGM:
                case EVENT_MUSIC_END_PARTY_RANKBATTLE_BGM:
                    if BGM_TYPE_RANKBATTLE_BATTLE == m_tPlaySound.eType:
                        Stop(m_tPlaySound.hHandle)

                    break
            case EVENT_MUSIC_END_CINEMATIC_BGM:
                if BGM_TYPE_CINEMATIC == m_tPlaySound.eType:
                    Stop(m_tPlaySound.hHandle)

                break
            case EVENT_MUSIC_START_MAIN_THEME:
                if BGM_TYPE_MAIN_THEME == m_tPlaySound.eType:
                    return

                # The main BGM is repeatedly played until the BGM is separately played in the game stage
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                tSoundParam.pcFileName = GSD_BGM_MAIN_THEME
                tSoundParam.eBGM_Type = BGM_TYPE_MAIN_THEME
                GetSoundManager().Play(tSoundParam)
                break
            case EVENT_MUSIC_PROLOG_THMEM_BGM_PLAY:
                # The main BGM is repeatedly played until the BGM is separately played in the game stage
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                tSoundParam.pcFileName = GSD_BGM_PROLOG
                tSoundParam.eBGM_Type = BGM_TYPE_MAIN_THEME
                GetSoundManager().Play(tSoundParam)
                break
            case EVENT_MUSIC_END_MAIN_THEME:
                if BGM_TYPE_MAIN_THEME == m_tPlaySound.eType:
                    Stop(m_tPlaySound.hHandle)

                break
            case EVENT_MUSIC_IMMEDIATELY_END_MAIN_THEME:
                StopImmediately(m_tPlaySound.hHandle)
                StopImmediately(m_tPostSound.hHandle)
                break
            case EVENT_MUSIC_FINISH_THEME_BGM:
                if BGM_TYPE_THEME_BGM == m_tPlaySound.eType:
                    Stop(m_tPlaySound.hHandle)

                m_pBGMPlayList.ClearBGMList(BGM_TYPE_THEME_BGM)

                break
            case EVENT_MUSIC_LOOP_THEME_BGM:
                m_pBGMPlayList.SetLoop(BGM_TYPE_THEME_BGM, False)
                break
            case EVENT_MUSIC_NOT_LOOP_THEME_BGM:
                m_pBGMPlayList.SetLoop(BGM_TYPE_THEME_BGM, True)
                break
            case EVENT_MUSIC_TEMP_FINISH_TMQ:
                if BGM_TYPE_SERVER_PLAYED == m_tPlaySound.eType:
                    Stop(m_tPlaySound.hHandle)

                break
            case EVENT_MUSIC_TB_DIRECTION_BGM_PLAY:
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                tSoundParam.pcFileName = GSD_BGM_TB_STANDBY
                tSoundParam.eBGM_Type = BGM_TYPE_LOCAL_THEME
                tSoundParam.bLoop = True
                GetSoundManager().Play(tSoundParam)
                break
            case EVENT_MUSIC_TB_PARTY_BGM_PLAY:
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                tSoundParam.pcFileName = GSD_BGM_TB_PARTY_BATTLE
                tSoundParam.eBGM_Type = BGM_TYPE_LOCAL_THEME
                tSoundParam.bLoop = True
                GetSoundManager().Play(tSoundParam)
                break
            case EVENT_MUSIC_TB_PRIVATE_BGM_PLAY:
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                tSoundParam.pcFileName = GSD_BGM_TB_PRIVATE_BATTLE
                tSoundParam.eBGM_Type = BGM_TYPE_LOCAL_THEME
                tSoundParam.bLoop = True
                GetSoundManager().Play(tSoundParam)
                break
            case EVENT_MUSIC_TB_DIRECTION_BGM_STOP:
                case EVENT_MUSIC_TB_PARTY_BGM_STOP:
                    case EVENT_MUSIC_TB_PRIVATE_BGM_STOP:
                        if BGM_TYPE_LOCAL_THEME == m_tPlaySound.eType:
                            Stop(m_tPlaySound.hHandle)

                        break
            case EVENT_MUSIC_RAGNE_STOP:
                if BGM_TYPE_RANGE == m_tPlaySound.eType:
                    Stop(m_tPlaySound.hHandle)
                    ClearBGMList(m_tPlaySound.hHandle)

                    m_fReplayElapsed = dREST_TIME_AFTER_RANGE_BGM_STOP

                    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_REMOVE_RAGNE_BGM)
                elif BGM_TYPE_RANGE == m_tPostSound.eType:
                    ClearBGMList(m_tPostSound.hHandle)

                    m_fReplayElapsed = dREST_TIME_AFTER_RANGE_BGM_STOP

                    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_REMOVE_RAGNE_BGM)

                break
            case EVENT_MUSIC_START_SCRAMBLE_READY_BGM:
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                tSoundParam.pcFileName = GSD_BGM_DOJO_SCRAMBLE_READY
                tSoundParam.eBGM_Type = BGM_TYPE_MAIN_THEME
                GetSoundManager().Play(tSoundParam)
                break
            case EVENT_MUSIC_STOP_SCRAMBLE_READY_BGM:
                if BGM_TYPE_MAIN_THEME == m_tPlaySound.eType:
                    Stop(m_tPlaySound.hHandle)

                break
            case EVENT_MUSIC_START_SCRAMBLE_START_BGM:
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
                tSoundParam.pcFileName = GSD_BGM_DOJO_SCRAMBLE_START
                tSoundParam.eBGM_Type = BGM_TYPE_MAIN_THEME
                tSoundParam.bLoop = True
                GetSoundManager().Play(tSoundParam)
                break
            case EVENT_MUSIC_END_SCRAMBLE_START_BGM:
                if BGM_TYPE_MAIN_THEME == m_tPlaySound.eType:
                    Stop(m_tPlaySound.hHandle)
                break
    elif msg.Id == g_EventSoundAddListShareBGM:
        pEvent = SNtlEventAddListShareBGM( msg.pData )
        m_pBGMPlayList.AddBGMList(BGM_TYPE_SHARE_THEME, pEvent.pcFileName)
    elif msg.Id == g_EventSoundDeleteAllListShareBGM:
        m_pBGMPlayList.ClearBGMList(BGM_TYPE_SHARE_THEME)
    elif msg.Id == g_EventSoundShareBGMPlayRate:
        pEvent = SNtlEventShareBGMPlayRate( msg.pData )
        m_pBGMPlayList.SetShareBGMSelectRate(pEvent.fPlayRate)

    NTL_RETURNVOID()
