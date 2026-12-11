# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlVehicleHelper.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlVehicleHelper.cpp` (524 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlVehicleHelper import *  # noqa: F403 (it is fine)

# shared
from GraphicDataTable import *  # noqa: F403 (it is fine)
from VehicleTable import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)

# sound
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlSound import *  # noqa: F403 (it is fine)

# simmulation
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)
from NtlSobVehicle import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobVehicleAttr import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


dVEHICLE_SOUND_PATH_IDLE = "vehicle\\v_bik_idle" // v_bik_idle[1-3].wav
dVEHICLE_SOUND_PATH_RUN = "vehicle\\v_bik_run" // v_bik_run[1-2].wav
dVEHICLE_SOUND_PATH_START = "vehicle\\v_bik_start" // v_bik_start[1-2].wav
dVEHICLE_SOUND_PATH_STOP = "vehicle\\v_bik_stop" // v_bik_stop[1-2].wav
dVEHICLE_SOUND_PATH_JUMP = "vehicle\\v_bik_jump" // v_bik_jump[1-2].wav
dVEHICLE_SOUND_PATH_LANDING = "vehicle\\v_bik_landing" // v_bik_landing[1-2].wav

# irregular naming, can't be built from a common prefix + index
static const char* s_apcVehicleSoundTurn[] =
    "vehicle\\v_bik_left_right_1.wav",
    "vehicle\\v_bik_left_rihgt_2.wav",
    "vehicle\\v_bik_left_right_3.wav",
    "vehicle\\v_bik_left_right_4.wav",


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


# #if ((VEHICLE_SRP1_ANIMATION_END - VEHICLE_SRP1_ANIMATION_START) != (VEHICLE_SRP_X_ANIMATION_END - VEHICLE_SRP_X_ANIMATION_START))  (preprocessor? i barely know her)
# #error Please checking the vehicle animation list
# #endif


def BuildVehicleSoundFileName(pcBuffer, uiBufferSize, pcPrefix, iMinIndex, iMaxIndex) -> None:
    sprintf_s( pcBuffer, uiBufferSize, "%s%u.wav", pcPrefix, NtlRandomNumber( iMinIndex, iMaxIndex ) )


def __init__(self):
    # Vehicle animation mapper
    m_defAminMapper[1] = VEHICLE_SRP1_ANIMATION_START
    m_defAminMapper[2] = VEHICLE_SRP2_ANIMATION_START

    m_pPlayer = None
    m_pVehicle = None

    m_pVehicleTblData = None

    m_bStrunAniPlay = False

    m_hVehicleLoopSoundHandle = INVALID_SOUND_HANDLE
    m_eVehicleSoundLoop = VEHICLE_SOUND_LOOP_NONE
    m_acLastLoopFileName[0] = '\0'

def __del__(self):
    DetachPlayer()

def AttachPlayer(self, hDriver, hVehicle) -> None:
    pPlayer = GetNtlSobManager().GetSobObject( hDriver )
    pVehicle = GetNtlSobManager().GetSobObject( hVehicle )

    if pPlayer:
        uiClassID = pPlayer.GetClassID()

        if uiClassID == SLCLASS_PLAYER or uiClassID == SLCLASS_AVATAR:
            m_pPlayer = pPlayer
            m_pVehicle = pVehicle
            m_pVehicleTblData = (m_pVehicle.GetSobAttr()).GetVehicleTable()
        else:
            m_pPlayer = None
            m_pVehicle = None
            m_pVehicleTblData = None
    else:
        m_pPlayer = None
        m_pVehicle = None
        m_pVehicleTblData = None

def DetachPlayer(self) -> None:
    Vehicle_StopLoopSound()

    m_pPlayer = None
    m_pVehicle = None
    m_pVehicleTblData = None

def IsDriver(self) -> "RwBool":
    return Logic_IsVehicleDriver( m_pPlayer )

def Vehicle_EnableVisible(self, bVisible) -> None:
    if m_pPlayer:
        m_pPlayer.EnableVisible( bVisible )

    if m_pVehicle:
        m_pVehicle.EnableVisible( bVisible )

def Vehicle_Anim_Idle(self, bBlend=True*/) -> None:
    if not IsDriver():
        return

    if m_bStrunAniPlay:
        return

    if m_pPlayer and m_pVehicleTblData:
        if not bBlend:
            m_pPlayer.GetSobProxy().SetAnimBlendNoneOneTime()

        uiVehicleAnimIdx = GetVehicleAnimIdxFromSRPType( m_pVehicleTblData.bySRPType, VEHICLE_SRP_X_IDLE )

        if uiVehicleAnimIdx != 0xffffffff:
            m_pPlayer.GetSobProxy().SetBaseAnimation(uiVehicleAnimIdx)

    if m_pVehicle:
        if not bBlend:
            m_pVehicle.GetSobProxy().SetAnimBlendNoneOneTime()

        m_pVehicle.GetSobProxy().SetBaseAnimation( VEHICLE_IDLE )

def Vehicle_Anim_Run(self) -> None:
    if not IsDriver():
        return

    if m_bStrunAniPlay:
        return

    if m_pPlayer and m_pVehicleTblData:
        uiVehicleAnimIdx = GetVehicleAnimIdxFromSRPType( m_pVehicleTblData.bySRPType, VEHICLE_SRP_X_RUN )

        if uiVehicleAnimIdx != 0xffffffff:
            m_pPlayer.GetSobProxy().SetBaseAnimation( uiVehicleAnimIdx )

    if m_pVehicle:
        m_pVehicle.GetSobProxy().SetBaseAnimation( VEHICLE_RUN )

    acSoundFile = [None] * 64  # was char[64]
    BuildVehicleSoundFileName( acSoundFile, len(acSoundFile), dVEHICLE_SOUND_PATH_RUN, 1, 2 )
    Vehicle_SetLoopSound( VEHICLE_SOUND_LOOP_RUN, acSoundFile )

def Vehicle_Anim_Start(self) -> None:
    if not IsDriver():
        return

    if m_bStrunAniPlay:
        return

    if m_pPlayer and m_pVehicleTblData:
        uiVehicleAnimIdx = GetVehicleAnimIdxFromSRPType( m_pVehicleTblData.bySRPType, VEHICLE_SRP_X_START )

        if uiVehicleAnimIdx != 0xffffffff:
            m_pPlayer.GetSobProxy().SetBaseAnimation(uiVehicleAnimIdx)

    if m_pVehicle:
        m_pVehicle.GetSobProxy().SetBaseAnimation( VEHICLE_START, False )

    Vehicle_SetLoopSound( VEHICLE_SOUND_LOOP_NONE, None )

    acSoundFile = [None] * 64  # was char[64]
    BuildVehicleSoundFileName( acSoundFile, len(acSoundFile), dVEHICLE_SOUND_PATH_START, 1, 2 )
    Vehicle_PlayOneShotSound( acSoundFile )

def Vehicle_Anim_Stop(self) -> None:
    if not IsDriver():
        return

    if m_bStrunAniPlay:
        return

    if m_pPlayer and m_pVehicleTblData:
        uiVehicleAnimIdx = GetVehicleAnimIdxFromSRPType( m_pVehicleTblData.bySRPType, VEHICLE_SRP_X_STOP )

        if uiVehicleAnimIdx != 0xffffffff:
            m_pPlayer.GetSobProxy().SetBaseAnimation(uiVehicleAnimIdx)

    if m_pVehicle:
        m_pVehicle.GetSobProxy().SetBaseAnimation( VEHICLE_STOP, False )

    Vehicle_SetLoopSound( VEHICLE_SOUND_LOOP_NONE, None )

    acSoundFile = [None] * 64  # was char[64]
    BuildVehicleSoundFileName( acSoundFile, len(acSoundFile), dVEHICLE_SOUND_PATH_STOP, 1, 2 )
    Vehicle_PlayOneShotSound( acSoundFile )

def Vehicle_Anim_Jump(self) -> None:
    if not IsDriver():
        return

    if m_bStrunAniPlay:
        return

    if m_pPlayer and m_pVehicleTblData:
        uiVehicleAnimIdx = GetVehicleAnimIdxFromSRPType( m_pVehicleTblData.bySRPType, VEHICLE_SRP_X_JUMP )

        if uiVehicleAnimIdx != 0xffffffff:
            m_pPlayer.GetSobProxy().SetBaseAnimation(uiVehicleAnimIdx)

    if m_pVehicle:
        m_pVehicle.GetSobProxy().SetBaseAnimation( VEHICLE_JUMP, False )

    acSoundFile = [None] * 64  # was char[64]
    BuildVehicleSoundFileName( acSoundFile, len(acSoundFile), dVEHICLE_SOUND_PATH_JUMP, 1, 2 )
    Vehicle_PlayOneShotSound( acSoundFile )

def Vehicle_Anim_TurnLeft(self) -> None:
    if not IsDriver():
        return

    if m_bStrunAniPlay:
        return

    if m_pPlayer and m_pVehicleTblData:
        uiVehicleAnimIdx = GetVehicleAnimIdxFromSRPType( m_pVehicleTblData.bySRPType, VEHICLE_SRP_X_TURN_LEFT )

        if uiVehicleAnimIdx != 0xffffffff:
            m_pPlayer.GetSobProxy().SetBaseAnimation(uiVehicleAnimIdx)

    if m_pVehicle:
        m_pVehicle.GetSobProxy().SetBaseAnimation( VEHICLE_TURN_LEFT, False )

    Vehicle_PlayOneShotSound( s_apcVehicleSoundTurn[ NtlRandomNumber( 0, 3 ) ] )

def Vehicle_Anim_TurnRight(self) -> None:
    if not IsDriver():
        return

    if m_bStrunAniPlay:
        return

    if m_pPlayer and m_pVehicleTblData:
        uiVehicleAnimIdx = GetVehicleAnimIdxFromSRPType( m_pVehicleTblData.bySRPType, VEHICLE_SRP_X_TURN_RIGHT )

        if uiVehicleAnimIdx != 0xffffffff:
            m_pPlayer.GetSobProxy().SetBaseAnimation(uiVehicleAnimIdx)

    if m_pVehicle:
        m_pVehicle.GetSobProxy().SetBaseAnimation( VEHICLE_TURN_RIGHT, False )

    Vehicle_PlayOneShotSound( s_apcVehicleSoundTurn[ NtlRandomNumber( 0, 3 ) ] )

def Vehicle_Anim_Landing(self) -> None:
    if not IsDriver():
        return

    if m_bStrunAniPlay:
        return

    if m_pPlayer and m_pVehicleTblData:
        uiVehicleAnimIdx = GetVehicleAnimIdxFromSRPType( m_pVehicleTblData.bySRPType, VEHICLE_SRP_X_LANDING )

        if uiVehicleAnimIdx != 0xffffffff:
            m_pPlayer.GetSobProxy().SetBaseAnimation(uiVehicleAnimIdx)

    if m_pVehicle:
        m_pVehicle.GetSobProxy().SetBaseAnimation( VEHICLE_LANDING, False )

    acSoundFile = [None] * 64  # was char[64]
    BuildVehicleSoundFileName( acSoundFile, len(acSoundFile), dVEHICLE_SOUND_PATH_LANDING, 1, 2 )
    Vehicle_PlayOneShotSound( acSoundFile )

def UpdateEvent(self, pMsg) -> None:
    if pMsg.Id == g_EventSobVehicleStunt:
        Vehicle_Anim_Jump()

        m_bStrunAniPlay = True
    elif pMsg.Id == g_EventAnimEnd:
        pData = pMsg.pData

        if pData.uiBaseAnimKey == VEHICLE_JUMP:
            m_bStrunAniPlay = False

def GetVehicleAnimIdxFromSRPType(self, bySRPType, byRVAnimIdx) -> "RwUInt32":
    it = m_defAminMapper.find( bySRPType )
    if it == m_defAminMapper.end():
        return 0xffffffff

    return it.second + byRVAnimIdx

# Called every frame while idle (see CNtlFSMVehicleActIdleState::Update), since the engine can be
# turned on/off while already parked, unlike the other Vehicle_Anim_* triggers which are edge-fired
# from a move-state transition and can just rely on that transition happening at the right time.
def UpdateVehicleIdleSound(self) -> None:
    if not IsDriver() or m_bStrunAniPlay or not m_pVehicle:
        Vehicle_StopLoopSound()
        return

    pBeData = CNtlBeCharData( m_pVehicle.GetBehaviorData() )
    pCtrlStuff = pBeData.GetCtrlStuff()

    if not pCtrlStuff.sVehicle.bEngineOn:
        Vehicle_StopLoopSound()
        return

    if m_eVehicleSoundLoop != VEHICLE_SOUND_LOOP_IDLE or not Vehicle_IsLoopSoundAlive():
        acSoundFile = [None] * 64  # was char[64]
        BuildVehicleSoundFileName( acSoundFile, len(acSoundFile), dVEHICLE_SOUND_PATH_IDLE, 1, 3 )
        Vehicle_SetLoopSound( VEHICLE_SOUND_LOOP_IDLE, acSoundFile )

    UpdateVehicleLoopSoundPosition()

# The loop is only positioned once, at the moment it starts - a 3D sound's volume is computed from
# the (fixed) distance between that position and the listener, so left alone it fades out as the
# vehicle drives away from wherever it happened to be when the sound started, then fades back in if
# it happens to circle back, which reads as random volume drift rather than a clean loop. Called every
# frame from both the idle state and the move behaviors to keep it pinned to the vehicle's live position.
def UpdateVehicleLoopSoundPosition(self) -> None:
    if m_hVehicleLoopSoundHandle == INVALID_SOUND_HANDLE or not m_pVehicle:
        return

    vPos = m_pVehicle.GetPosition()
    GetSoundManager().SetSoundPosition( m_hVehicleLoopSoundHandle, vPos.x, vPos.y, vPos.z )

def Vehicle_PlayOneShotSound(self, pcFileName) -> None:
    if not m_pVehicle or not pcFileName:
        return

    vPos = m_pVehicle.GetPosition()

    # CHANNEL_GROUP_OBJECT_MUSIC only ever keeps one sound active at a time (it queues the rest via
    # its own released/sleeping-sound priority replay), which stepped on the vehicle's own looping
    # idle/run sound. CHANNEL_GROUP_EFFECT_SOUND is the same group footsteps already use for several
    # overlapping positional one-shots, so it plays fine alongside the loop.
    tParam: "sNtlSoundPlayParameta" = None
    tParam.iChannelGroup = CHANNEL_GROUP_EFFECT_SOUND
    tParam.pcFileName = pcFileName
    tParam.bLoop = False
    tParam.fVolume = NtlRandomNumber( 0.85, 1. )
    tParam.fXPos = vPos.x
    tParam.fYPos = vPos.y
    tParam.fZPos = vPos.z
    tParam.fMinDistance = 7.
    tParam.fMaxDistance = 30.

    GetSoundManager().Play( tParam )

def Vehicle_SetLoopSound(self, eLoop, pcFileName) -> None:
    if m_eVehicleSoundLoop == eLoop and Vehicle_IsLoopSoundAlive():
        return

    # Stopping and immediately requesting a new sound with the same file name can hit FMOD before it
    # has actually freed the previous channel (the stop is only fully processed on the sound system's
    # own next update tick), so a fast stop/restart with the same random pick can get silently
    # rejected as a duplicate. Remember what was playing and avoid re-picking it right away.
    acPrevFileName = [None] * 64  # was char[64]
    strncpy_s( acPrevFileName, len(acPrevFileName), m_acLastLoopFileName, _TRUNCATE )

    Vehicle_StopLoopSound()

    if eLoop != VEHICLE_SOUND_LOOP_NONE and m_pVehicle and pcFileName and strcmp( pcFileName, acPrevFileName ) == 0:
        # caller handed us the file it just tried to stop - nudge it back to NONE so the next
        # self-heal pass on the following frame retries with a fresh random pick instead.
        m_eVehicleSoundLoop = VEHICLE_SOUND_LOOP_NONE
        return

    if eLoop != VEHICLE_SOUND_LOOP_NONE and m_pVehicle and pcFileName:
        vPos = m_pVehicle.GetPosition()

        tParam: "sNtlSoundPlayParameta" = None
        tParam.iChannelGroup = CHANNEL_GROUP_EFFECT_SOUND
        tParam.pcFileName = pcFileName
        tParam.bLoop = True
        tParam.fVolume = NtlRandomNumber( 0.85, 1. )
        tParam.fXPos = vPos.x
        tParam.fYPos = vPos.y
        tParam.fZPos = vPos.z
        tParam.fMinDistance = 7.
        tParam.fMaxDistance = 30.

        iResult = GetSoundManager().Play( tParam )

        if iResult == SOUNDRESULT_OK and tParam.hHandle != INVALID_SOUND_HANDLE:
            m_hVehicleLoopSoundHandle = tParam.hHandle
            strncpy_s( m_acLastLoopFileName, len(m_acLastLoopFileName), pcFileName, _TRUNCATE )
            m_eVehicleSoundLoop = eLoop
        else:
            # Play() was rejected (duplicate name still winding down, channel cap, etc.) - leave
            # the loop state at NONE so the per-frame self-heal check retries next frame instead
            # of believing a sound is playing when nothing actually started.
            m_eVehicleSoundLoop = VEHICLE_SOUND_LOOP_NONE

        return

    m_eVehicleSoundLoop = eLoop

def Vehicle_StopLoopSound(self) -> None:
    if m_hVehicleLoopSoundHandle != INVALID_SOUND_HANDLE:
        GetSoundManager().Stop( m_hVehicleLoopSoundHandle )
        m_hVehicleLoopSoundHandle = INVALID_SOUND_HANDLE

    m_eVehicleSoundLoop = VEHICLE_SOUND_LOOP_NONE

# Self-heals against the loop sound having been stopped/evicted by something other than us
# (channel exhaustion, engine hiccups, etc.) instead of trusting m_eVehicleSoundLoop blindly.
def Vehicle_IsLoopSoundAlive(self) -> "RwBool":
    if m_hVehicleLoopSoundHandle == INVALID_SOUND_HANDLE:
        return False

    pSound = GetSoundManager().GetSound( m_hVehicleLoopSoundHandle )

    return ( pSound and pSound.m_eState != SPS_NONE ) ? True : False


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
