# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlDTCinematicNode.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlDTCinematicNode.cpp` (1950 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTCinematicNode import *  # noqa: F403 (it is fine)

# shared
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from NtlDirection import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# sound
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)

# simulation
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)


def __init__(self):
    m_bFinish = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Finish(self) -> None:
    m_bFinish = True

def Enter(self) -> None:
    pass  # TODO(snake): port the rest of this


def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def InteractiveDirectFinish(self) -> None:
    Finish()

def Break(self) -> None:
    pass  # TODO(snake): port the rest of this


def IsFinish(self) -> "RwBool":
    return m_bFinish

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_bViewClose = False
        m_bShow = False
        m_fDelayTime = 0.0
        m_fCurrTime = 0.0

def __del__(self):
    # <형석>
    # cinematic view를 close를 하지 않았을 경우...
    # 방어 코드를 작성했다.

    if not m_bShow and not m_bViewClose:
        CNtlPLEventGenerator.CinematicViewShow(False)

def Enter(self) -> None:
    if m_fDelayTime <= 0.0:
        # event 발생.
        CNtlPLEventGenerator.CinematicViewShow(m_bShow)

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    if IsFinish():
        return

    m_fCurrTime += fElapsed
    if m_fCurrTime >= m_fDelayTime:
        # event 발생.
        CNtlPLEventGenerator.CinematicViewShow(m_bShow)
        Finish()

def SetData(self, bShow, fDelayTime) -> None:
    m_bShow = bShow
    m_fDelayTime = fDelayTime

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_byState = DTCI_BALLON_DEALY
        m_fDelayTime = 0.0
        m_fCurrTime = 0.0
        m_byPlayType = CTCI_BALLON_PLAY_SINGLE

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    if m_fDelayTime <= 0.0:
        # ballon 생성 event 발생.

        byBalloonPlayType = GetBallonPlayType()

        CNtlPLEventGenerator.CinematicBalloonShow(m_hSerialId, m_uiQuestTextTblId, m_byBalloonType, m_byEmotionType, byBalloonPlayType)

        if m_byPlayType == CTCI_BALLON_PLAY_BEGIN or m_byPlayType == CTCI_BALLON_PLAY_PROGRESS:
            Finish()
        else:
            m_byState = DTCI_BALLON_IDLE

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    if IsFinish():
        return

    m_fCurrTime += fElapsed

    if m_byState == DTCI_BALLON_DEALY:
        if m_fCurrTime >= m_fDelayTime:
            byBalloonPlayType = GetBallonPlayType()
            CNtlPLEventGenerator.CinematicBalloonShow(m_hSerialId, m_uiQuestTextTblId, m_byBalloonType, m_byEmotionType, byBalloonPlayType)
            if m_byPlayType == CTCI_BALLON_PLAY_BEGIN or m_byPlayType == CTCI_BALLON_PLAY_PROGRESS:
                Finish()
                return

            m_fCurrTime = 0.0
            m_byState = DTCI_BALLON_IDLE
    elif m_byState == DTCI_BALLON_IDLE:
        if m_fCurrTime >= m_fLifeTime:
            CNtlPLEventGenerator.CinematicBalloonHide()
            m_fCurrTime = 0.0
            m_byState = DTCI_BALLON_DESTROY
    else:
        if m_fCurrTime >= 1.0:
            # 소멸 delay
            Finish()

def GetBallonPlayType(self) -> "RwUInt8":
    byBallonPlayType = SNtlEventCinematicBalloon.PLAY_BEGIN

    match m_byPlayType:
        case CTCI_BALLON_PLAY_PROGRESS:
            case CTCI_BALLON_PLAY_END:
                byBallonPlayType = SNtlEventCinematicBalloon.PLAY_PROGRESS
        break
        case _:
            byBallonPlayType = SNtlEventCinematicBalloon.PLAY_BEGIN
        break

    return byBallonPlayType

def SetData(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime) -> None:
    m_fLifeTime = fLifeTime
    m_fDelayTime = fDelayTime
    m_hSerialId = hSerialId
    m_uiQuestTextTblId = uiQuestTextTblId
    m_byBalloonType = byBalloonType
    m_byEmotionType = byEmotionType
    m_byPlayType = CTCI_BALLON_PLAY_SINGLE

def SetDataBegin(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime) -> None:
    m_fLifeTime = 0.0
    m_fDelayTime = fDelayTime
    m_hSerialId = hSerialId
    m_uiQuestTextTblId = uiQuestTextTblId
    m_byBalloonType = byBalloonType
    m_byEmotionType = byEmotionType
    m_byPlayType = CTCI_BALLON_PLAY_BEGIN

def SetDataProgress(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime) -> None:
    m_fLifeTime = 0.0
    m_fDelayTime = fDelayTime
    m_hSerialId = hSerialId
    m_uiQuestTextTblId = uiQuestTextTblId
    m_byBalloonType = byBalloonType
    m_byEmotionType = byEmotionType
    m_byPlayType = CTCI_BALLON_PLAY_PROGRESS

def SetDataEnd(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime) -> None:
    m_fLifeTime = fLifeTime
    m_fDelayTime = fDelayTime
    m_hSerialId = hSerialId
    m_uiQuestTextTblId = uiQuestTextTblId
    m_byBalloonType = byBalloonType
    m_byEmotionType = byEmotionType
    m_byPlayType = CTCI_BALLON_PLAY_END

def SetDataSingle(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime) -> None:
    m_fLifeTime = fLifeTime
    m_fDelayTime = fDelayTime
    m_hSerialId = hSerialId
    m_uiQuestTextTblId = uiQuestTextTblId
    m_byBalloonType = byBalloonType
    m_byEmotionType = byEmotionType
    m_byPlayType = CTCI_BALLON_PLAY_SINGLE

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        m_byState = DTCI_FLASH_DEALY
        m_fCurrTime = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    if m_fDelayTime <= 0.0:
        # flash 생성 event 발생.
        PlayFlash()
        m_byState = DTCI_FLASH_IDLE

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    if IsFinish():
        return

    m_fCurrTime += fElapsed

    if m_byState == DTCI_FLASH_DEALY:
        if m_fCurrTime >= m_fDelayTime:
            # flash 생성 event 발생.
            PlayFlash()

            m_fCurrTime = 0.0
            m_byState = DTCI_FLASH_IDLE
    elif m_byState == DTCI_FLASH_IDLE:
        if m_fCurrTime >= 30.0:
            Finish()

def PlayFlash(self) -> None:
    CNtlPLEventGenerator.CinematicFlashShow( m_strFileName.c_str(), m_bLoop, m_fLifeTime, self, 0.3, 1.0, SNtlEventCinematicFlash.PLAY_END)

def SetData(self, pFileName, bLoop, fLifeTime, fDelayTime) -> None:
    m_byState = DTCI_FLASH_DEALY
    m_strFileName = pFileName
    m_fDelayTime = fDelayTime
    m_fLifeTime = fLifeTime
    m_bLoop = bLoop

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_fLifeTime = 0.0
        m_fCurrLifeTime = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    m_fCurrLifeTime += fElapsed
    if m_fCurrLifeTime >= m_fLifeTime:
        Finish()

def SetData(self, fLifeTime) -> None:
    m_fLifeTime = fLifeTime

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_bDelayCheckStep = True
        m_fDelayTime = 0.0
        m_fCurrTime = 0.0

        m_sStuff.bySobCmd = DTCI_SOB_CRTATE
        m_sStuff.hSerialId = INVALID_SERIAL_ID
        m_sStuff.uiTblId = INVALID_TBLIDX
        m_sStuff.fAngleY = 0.0

        CNtlMath.MathRwV3dAssign(m_sStuff.vMoveDest, 0.0, 0.0, 0.0)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    if m_fDelayTime <= 0.0:
        m_bDelayCheckStep = False

        if m_sStuff.bySobCmd == DTCI_SOB_CRTATE:
            if m_sStuff.bySubCmd == DTCI_SOB_CREATE_MOB:
                CreateMob()
            elif m_sStuff.bySubCmd == DTCI_SOB_CREATE_NPC:
                CreateNpc()
        elif m_sStuff.bySobCmd == DTCI_SOB_DELETE:
            GetNtlDTCinematicManager().UnRegisterSob(m_sStuff.hSerialId)
            CNtlSLEventGenerator.SobDelete(m_sStuff.hSerialId)
        elif m_sStuff.bySobCmd == DTCI_SOB_MOVE:
            pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sStuff.hSerialId) )
            vCurrLoc = pActor.GetPosition()

            CNtlSLEventGenerator.SobDestMove(m_sStuff.hSerialId, NTL_MOVE_FLAG_RUN, vCurrLoc, m_sStuff.vMoveDest, 0)
        elif m_sStuff.bySobCmd == DTCI_SOB_SPLINE_MOVE:
            CNtlSLEventGenerator.SobSplineMove(m_sStuff.hSerialId, m_sStuff.bSplineGroundMove, m_sStuff.bRunMove, m_sStuff.strSpline.c_str(), m_sStuff.vLoc)
        elif m_sStuff.bySobCmd == DTCI_SOB_TRIGGER_OBJECT_STATE:
            hSerialId = GetNtlSobManager().GetObjectTriggerSerialFromId(m_sStuff.uiTblId)
            CNtlSLEventGenerator.TObjectUpdateState(hSerialId, m_sStuff.uiTblId, m_sStuff.byTriggerObjMainState, m_sStuff.byTriggerObjSubState, 0)
        elif m_sStuff.bySobCmd == DTCI_SOB_DIRECT_PLAY:
            CNtlSLEventGenerator.SobDirectPlay(m_sStuff.hSerialId, DIRECT_PLAY_NORMAL, m_sStuff.uiTblId, m_sStuff.bTimeLoop, m_sStuff.fLoopTime)
        elif m_sStuff.bySobCmd == DTCI_SOB_ANIM_PLAY:
            CNtlSLEventGenerator.SobAnimPlay(m_sStuff.hSerialId, m_sStuff.uiAnimId, m_sStuff.bTimeLoop, m_sStuff.fLoopTime)
        elif m_sStuff.bySobCmd == DTCI_SOB_ANIM_PLAY_POSITION_SETTING:
            PositionSetting()
            CNtlSLEventGenerator.SobAnimPlay(m_sStuff.hSerialId, m_sStuff.uiAnimId, m_sStuff.bTimeLoop, m_sStuff.fLoopTime)
        elif m_sStuff.bySobCmd == DTCI_SOB_POSITION_SETTING:
            PositionSetting()
        elif m_sStuff.bySobCmd == DTCI_SOB_DIRECT_SETTING:
            DirectSetting()
        elif m_sStuff.bySobCmd == DTCI_SOB_SCALE:
            CNtlSLEventGenerator.SobCinematicScale(m_sStuff.hSerialId, m_sStuff.fScaling, m_sStuff.fScaleTime)

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    #	DBO_WARNING_MESSAGE("CNtlDTCinematicSobNode::Update cmd: " << (int)m_sStuff.bySobCmd << " m_fCurrTime: " << m_fCurrTime << " m_bDelayCheckStep: " << (int)m_bDelayCheckStep);
    if IsFinish():
        return

    if not m_bDelayCheckStep:
        if m_sStuff.bySobCmd == DTCI_SOB_CRTATE:
            UpdateSobCreate(fElapsed)
        elif m_sStuff.bySobCmd == DTCI_SOB_DELETE:
            UpdateSobDelete(fElapsed)
        elif m_sStuff.bySobCmd == DTCI_SOB_MOVE:
            UpdateSobMove(fElapsed)
        elif m_sStuff.bySobCmd == DTCI_SOB_SPLINE_MOVE:
            UpdateSobSplineMove(fElapsed)
        elif m_sStuff.bySobCmd == DTCI_SOB_TRIGGER_OBJECT_STATE:
            UpdateSobTriggetObjectState(fElapsed)
        elif m_sStuff.bySobCmd == DTCI_SOB_DIRECT_PLAY:
            UpdateSobDirectPlay(fElapsed)
        elif m_sStuff.bySobCmd == DTCI_SOB_ANIM_PLAY:
            UpdateSobAnimPlay(fElapsed)
        elif m_sStuff.bySobCmd == DTCI_SOB_ANIM_PLAY_POSITION_SETTING:
            UpdateSobAnimPlay(fElapsed)
        elif m_sStuff.bySobCmd == DTCI_SOB_POSITION_SETTING:
            UpdateSobPositionSetting(fElapsed)
        elif m_sStuff.bySobCmd == DTCI_SOB_DIRECT_SETTING:
            UpdateSobDirectSetting(fElapsed)
        elif m_sStuff.bySobCmd == DTCI_SOB_SCALE:
            Finish()
    else:
        m_fCurrTime += fElapsed
        if m_fCurrTime >= m_fDelayTime:
            m_bDelayCheckStep = False

            if m_sStuff.bySobCmd == DTCI_SOB_CRTATE:
                CreateMob()
            elif m_sStuff.bySobCmd == DTCI_SOB_DELETE:
                GetNtlDTCinematicManager().UnRegisterSob(m_sStuff.hSerialId)
                CNtlSLEventGenerator.SobDelete(m_sStuff.hSerialId)
            elif m_sStuff.bySobCmd == DTCI_SOB_MOVE:
                pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sStuff.hSerialId) )
                vCurrLoc = pActor.GetPosition()

                CNtlSLEventGenerator.SobDestMove(m_sStuff.hSerialId, NTL_MOVE_FLAG_RUN, vCurrLoc, m_sStuff.vMoveDest, 0)
            elif m_sStuff.bySobCmd == DTCI_SOB_SPLINE_MOVE:
                CNtlSLEventGenerator.SobSplineMove(m_sStuff.hSerialId, m_sStuff.bSplineGroundMove, m_sStuff.bRunMove, m_sStuff.strSpline.c_str(), m_sStuff.vLoc)
            elif m_sStuff.bySobCmd == DTCI_SOB_TRIGGER_OBJECT_STATE:
                hSerialId = GetNtlSobManager().GetObjectTriggerSerialFromId(m_sStuff.uiTblId)
                CNtlSLEventGenerator.TObjectUpdateState(hSerialId, m_sStuff.uiTblId, m_sStuff.byTriggerObjMainState, m_sStuff.byTriggerObjSubState, 0)
            elif m_sStuff.bySobCmd == DTCI_SOB_DIRECT_PLAY:
                CNtlSLEventGenerator.SobDirectPlay(m_sStuff.hSerialId, DIRECT_PLAY_NORMAL, m_sStuff.uiTblId, m_sStuff.bTimeLoop, m_sStuff.fLoopTime)
            elif m_sStuff.bySobCmd == DTCI_SOB_ANIM_PLAY:
                CNtlSLEventGenerator.SobAnimPlay(m_sStuff.hSerialId, m_sStuff.uiAnimId, m_sStuff.bTimeLoop, m_sStuff.fLoopTime)
            elif m_sStuff.bySobCmd == DTCI_SOB_ANIM_PLAY_POSITION_SETTING:
                PositionSetting()
                CNtlSLEventGenerator.SobAnimPlay(m_sStuff.hSerialId, m_sStuff.uiAnimId, m_sStuff.bTimeLoop, m_sStuff.fLoopTime)
            elif m_sStuff.bySobCmd == DTCI_SOB_POSITION_SETTING:
                PositionSetting()
            elif m_sStuff.bySobCmd == DTCI_SOB_DIRECT_SETTING:
                DirectSetting()
            elif m_sStuff.bySobCmd == DTCI_SOB_SCALE:
                CNtlSLEventGenerator.SobCinematicScale(m_sStuff.hSerialId, m_sStuff.fScaling, m_sStuff.fScaleTime)

def CreateMob(self) -> None:
    sMobBrief: "sMOB_BRIEF" = None
    sCharState: "sCHARSTATE" = None

    Logic_MakeMobBrief(sMobBrief, m_sStuff.uiTblId)
    Logic_MakeMobSpawnState(sCharState, m_sStuff.vLoc, m_sStuff.vDir)

    CNtlSLEventGenerator.SobMonsterCreate(SLCLASS_MONSTER, m_sStuff.hSerialId, m_sStuff.vLoc, m_sStuff.vDir, sMobBrief, sCharState, True)

    if not m_sStuff.bShow:
        pSobObj = GetNtlSobManager().GetSobObject(m_sStuff.hSerialId)
        if pSobObj:
            pSobObj.GetSobProxy().EnableProxySystemVisible(False)

    GetNtlDTCinematicManager().RegisterSob(m_sStuff.hSerialId)

def CreateNpc(self) -> None:
    sNPCBrief: "sNPC_BRIEF" = None
    sCharState: "sCHARSTATE" = None

    Logic_MakeNPCBrief(sNPCBrief, m_sStuff.uiTblId)
    Logic_MakeNPCSpawnState(sCharState, m_sStuff.vLoc, m_sStuff.vDir)

    CNtlSLEventGenerator.SobNpcCreate(SLCLASS_NPC, m_sStuff.hSerialId, m_sStuff.vLoc, m_sStuff.vDir, sNPCBrief, sCharState, False, True)

    if not m_sStuff.bShow:
        pSobObj = GetNtlSobManager().GetSobObject(m_sStuff.hSerialId)
        if pSobObj:
            pSobObj.GetSobProxy().EnableProxySystemVisible(False)

    GetNtlDTCinematicManager().RegisterSob(m_sStuff.hSerialId)

def PositionSetting(self) -> None:
    pSobObj = GetNtlSobManager().GetSobObject(m_sStuff.hSerialId)
    if pSobObj:
        sStuff: "SWorldHeightStuff" = None
        bSuccess = Logic_GetWorldHeight(m_sStuff.vLoc, sStuff)
        if bSuccess:
            m_sStuff.vLoc.y = sStuff.fWorldHeight
            pSobObj.SetPosition(m_sStuff.vLoc)


def DirectSetting(self) -> None:
    pSobObj = GetNtlSobManager().GetSobObject(m_sStuff.hSerialId)
    if pSobObj:
        pSobObj.SetDirection(m_sStuff.vDir)

def UpdateSobCreate(self, fElapsed) -> None:
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sStuff.hSerialId) )

    if pActor.CanMove():
        Finish()

def UpdateSobDelete(self, fElapsed) -> None:
    Finish()

def UpdateSobMove(self, fElapsed) -> None:
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sStuff.hSerialId) )

    pStateBase = pActor.GetCurrentState()
    uiStateId = pStateBase.GetStateId()
    if uiStateId == NTL_FSMSID_IDLE:
        Finish()

def UpdateSobSplineMove(self, fElapsed) -> None:
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sStuff.hSerialId) )

    pStateBase = pActor.GetCurrentState()
    uiStateId = pStateBase.GetStateId()
    if uiStateId == NTL_FSMSID_IDLE:
        Finish()

def UpdateSobTriggetObjectState(self, fElapsed) -> None:
    Finish()

def UpdateSobDirectPlay(self, fElapsed) -> None:
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sStuff.hSerialId) )

    pStateBase = pActor.GetCurrentState()
    uiStateId = pStateBase.GetStateId()
    if uiStateId == NTL_FSMSID_IDLE:
        Finish()

def UpdateSobAnimPlay(self, fElapsed) -> None:
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sStuff.hSerialId) )

    pStateBase = pActor.GetCurrentState()
    uiStateId = pStateBase.GetStateId()
    if uiStateId == NTL_FSMSID_IDLE:
        Finish()

def UpdateSobPositionSetting(self, fElapsed) -> None:
    Finish()

def UpdateSobDirectSetting(self, fElapsed) -> None:
    Finish()

def SetDataMobCreate(self, hSerialId, uiTblId, vLoc, fAngleY, bShow, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_sStuff.bySobCmd = DTCI_SOB_CRTATE
    m_sStuff.bySubCmd = DTCI_SOB_CREATE_MOB
    m_sStuff.hSerialId = hSerialId
    m_sStuff.uiTblId = uiTblId
    m_sStuff.fAngleY = fAngleY
    m_sStuff.bShow = bShow

    RwV3dAssignMacro(m_sStuff.vLoc, vLoc)

    pMat = RwMatrixCreate()

    RwMatrixSetIdentity(pMat)
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vYAxisV3, m_sStuff.fAngleY, rwCOMBINEPOSTCONCAT)
    RwMatrixUpdate(pMat)

    RwV3dAssignMacro(m_sStuff.vDir, pMat.at)

    RwMatrixDestroy(pMat)

def SetDataNpcCreate(self, hSerialId, uiTblId, vLoc, fAngleY, bShow, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_sStuff.bySobCmd = DTCI_SOB_CRTATE
    m_sStuff.bySubCmd = DTCI_SOB_CREATE_NPC
    m_sStuff.hSerialId = hSerialId
    m_sStuff.uiTblId = uiTblId
    m_sStuff.fAngleY = fAngleY
    m_sStuff.bShow = bShow

    RwV3dAssignMacro(m_sStuff.vLoc, vLoc)

    pMat = RwMatrixCreate()

    RwMatrixSetIdentity(pMat)
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vYAxisV3, m_sStuff.fAngleY, rwCOMBINEPOSTCONCAT)
    RwMatrixUpdate(pMat)

    RwV3dAssignMacro(m_sStuff.vDir, pMat.at)

    RwMatrixDestroy(pMat)

def SetDataSobDelete(self, hSerialId, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_sStuff.bySobCmd = DTCI_SOB_DELETE
    m_sStuff.hSerialId = hSerialId

def SetDataSobMove(self, hSerialId, vDest, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_sStuff.bySobCmd = DTCI_SOB_MOVE
    m_sStuff.hSerialId = hSerialId
    m_sStuff.vMoveDest = vDest

def SetDataSobSplineMove(self, hSerialId, vPos, bGroundMove, bRunMove, pKey, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_sStuff.bySobCmd = DTCI_SOB_SPLINE_MOVE
    m_sStuff.hSerialId = hSerialId
    m_sStuff.vLoc = vPos
    m_sStuff.bSplineGroundMove = bGroundMove
    m_sStuff.bRunMove = bRunMove
    m_sStuff.strSpline = pKey

def SetDataSobTriggerObjectState(self, uiTblId, byMainState, bySubState, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_sStuff.bySobCmd = DTCI_SOB_TRIGGER_OBJECT_STATE
    m_sStuff.uiTblId = uiTblId
    m_sStuff.byTriggerObjMainState = byMainState
    m_sStuff.byTriggerObjSubState = bySubState

def SetDataSobDirectPlay(self, hSerialId, uiTblId, bTimeLoop, fLoopTime, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_sStuff.bySobCmd = DTCI_SOB_DIRECT_PLAY
    m_sStuff.hSerialId = hSerialId
    m_sStuff.uiTblId = uiTblId
    m_sStuff.bTimeLoop = bTimeLoop
    m_sStuff.fLoopTime = fLoopTime


def SetDataSobAnimPlay(self, hSerialId, uiAnimId, bTimeLoop, fLoopTime, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_sStuff.bySobCmd = DTCI_SOB_ANIM_PLAY
    m_sStuff.hSerialId = hSerialId
    m_sStuff.uiAnimId = uiAnimId
    m_sStuff.bTimeLoop = bTimeLoop
    m_sStuff.fLoopTime = fLoopTime

def SetDataSobAnimPlayPositionSetting(self, hSerialId, uiAnimId, bTimeLoop, fLoopTime, vPos, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_sStuff.bySobCmd = DTCI_SOB_ANIM_PLAY_POSITION_SETTING
    m_sStuff.hSerialId = hSerialId
    m_sStuff.uiAnimId = uiAnimId
    m_sStuff.bTimeLoop = bTimeLoop
    m_sStuff.vLoc = vPos
    m_sStuff.fLoopTime = fLoopTime

def SetDataSobPositionSetting(self, hSerialId, vPos, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_sStuff.bySobCmd = DTCI_SOB_POSITION_SETTING
    m_sStuff.hSerialId = hSerialId
    RwV3dAssignMacro(m_sStuff.vLoc, vPos)

def SetDataSobDirectSetting(self, hSerialId, vDir, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_sStuff.bySobCmd = DTCI_SOB_DIRECT_SETTING
    m_sStuff.hSerialId = hSerialId
    RwV3dAssignMacro(m_sStuff.vDir, vDir)

def SetDataSobScale(self, hSerialId, fScale, fScaleTime, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_sStuff.bySobCmd = DTCI_SOB_SCALE
    m_sStuff.hSerialId = hSerialId
    m_sStuff.fScaling = fScale
    m_sStuff.fScaleTime = fScaleTime

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_fDelayTime = 0.0
        m_fCurrTime = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    if m_fDelayTime <= 0.0:
        CreatePLEffect()

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    if IsFinish():
        return

    if m_fDelayTime <= 0.0:
        Finish()
        return

    m_fCurrTime += fElapsed

    if m_fCurrTime >= m_fDelayTime:
        CreatePLEffect()
        Finish()

def CreatePLEffect(self) -> None:
    pPLEntity = None

    if m_byEffectType == CN_PLEFFECT_TYPE_ACTOR_BONE:
        pSobObj = GetNtlSobManager().GetSobObject(m_hSerialId)
        if pSobObj == None:
            return

        pPLEntity = pSobObj.GetSobProxy().CreatePLChildEffect(m_strKey.c_str(), m_strBond.c_str())

        if pPLEntity:
            GetNtlDTCinematicManager().RegisterPLEntity(m_hInstance, True, m_hSerialId, pPLEntity)
    elif m_byEffectType == CN_PLEFFECT_TYPE_ACTOR_OFFSET:
        pSobObj = GetNtlSobManager().GetSobObject(m_hSerialId)
        if pSobObj == None:
            return

        pPLEntity = pSobObj.GetSobProxy().CreatePLChildEffect(m_strKey.c_str(), m_vOffset)

        if pPLEntity:
            GetNtlDTCinematicManager().RegisterPLEntity(m_hInstance, True, m_hSerialId, pPLEntity)
    else:
        pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_strKey.c_str())
        if pPLEntity:
            pPLEntity.SetPosition(m_vWorld)

        if pPLEntity:
            GetNtlDTCinematicManager().RegisterPLEntity(m_hInstance, False, INVALID_SERIAL_ID, pPLEntity)


def SetData(self, hInstance, pKey, hSerialId, pBoneName, fDelayTime) -> None:
    m_hInstance = hInstance
    m_byEffectType = CN_PLEFFECT_TYPE_ACTOR_BONE
    m_strKey = pKey
    m_hSerialId = hSerialId
    m_strBond = pBoneName
    m_fDelayTime = fDelayTime

def SetData(self, hInstance, pKey, hSerialId, vOffset, fDelayTime) -> None:
    m_hInstance = hInstance
    m_byEffectType = CN_PLEFFECT_TYPE_ACTOR_OFFSET
    m_strKey = pKey
    m_hSerialId = hSerialId
    m_vOffset = vOffset
    m_fDelayTime = fDelayTime

def SetData(self, hInstance, pKey, vWorld, fDelayTime) -> None:
    m_hInstance = hInstance
    m_byEffectType = CN_PLEFFECT_TYPE_WORLD
    m_strKey = pKey
    m_vWorld = vWorld
    m_fDelayTime = fDelayTime

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_fDelayTime = 0.0
        m_fCurrTime = 0.0
        m_bCreateCamera = False
        m_byDTType = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    if m_fDelayTime <= 0.0:
        CreateCameraDTNode()
        m_bCreateCamera = True

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    if m_bCreateCamera:
        # Camera does not manage the life time of the cinematic node.
        if m_bAsync:
            Finish()

        return

    m_fCurrTime += fElapsed

    if m_fCurrTime >= m_fDelayTime:
        CreateCameraDTNode()
        m_bCreateCamera = True

        # Camera does not manage the life time of the cinematic node.
        if m_bAsync:
            Finish()

def CreateCameraDTNode(self) -> None:
    hCinematic = None
    if not m_bAsync:
        hCinematic = self

    if m_byDTType == CN_CAMERA_SOFT_ACTOR_DIST:
        GetNtlGameCameraManager().AddDTSoftActorDistNode(m_uCameraStuff.sSoftActorDist.hSerialId, m_uCameraStuff.sSoftActorDist.fHeightOffset, m_uCameraStuff.sSoftActorDist.fAngleX, m_uCameraStuff.sSoftActorDist.fAngleY, m_uCameraStuff.sSoftActorDist.fDistance, m_uCameraStuff.sSoftActorDist.fLifeTime, m_uCameraStuff.sSoftActorDist.vLookAt, hCinematic)
    elif m_byDTType == CN_CAMERA_SOFT_ACTOR_DYNAMIC_LOOKAT_DIST:
        GetNtlGameCameraManager().AddDTSoftActorDynamicLookAtDistNode(m_uCameraStuff.sSoftActorDynaLookAtDist.hSerialId, m_uCameraStuff.sSoftActorDynaLookAtDist.fHeightOffset, m_uCameraStuff.sSoftActorDynaLookAtDist.fAngleX, m_uCameraStuff.sSoftActorDynaLookAtDist.fAngleY, m_uCameraStuff.sSoftActorDynaLookAtDist.fDistance, m_uCameraStuff.sSoftActorDynaLookAtDist.fLifeTime, hCinematic)
    elif m_byDTType == CN_CAMERA_SOFT_CURRENT_ROTATE_X:
        GetNtlGameCameraManager().AddDTSoftCurrentRotateX(m_uCameraStuff.sSoftCurrRot.fLastAngle, m_uCameraStuff.sSoftCurrRot.fInterTime, m_uCameraStuff.sSoftCurrRot.fLifeTime, hCinematic)
    elif m_byDTType == CN_CAMERA_SOFT_CURRENT_ROTATE_Y:
        GetNtlGameCameraManager().AddDTSoftCurrentRotateY(m_uCameraStuff.sSoftCurrRot.fLastAngle, m_uCameraStuff.sSoftCurrRot.fInterTime, m_uCameraStuff.sSoftCurrRot.fLifeTime, hCinematic)
    elif m_byDTType == CN_CAMERA_SOFT_CURRENT_ROTATE_Z:
        GetNtlGameCameraManager().AddDTSoftCurrentRotateZ(m_uCameraStuff.sSoftCurrRot.fLastAngle, m_uCameraStuff.sSoftCurrRot.fInterTime, m_uCameraStuff.sSoftCurrRot.fLifeTime, hCinematic)
    elif m_byDTType == CN_CAMERA_SOFT_CURRENT_FOV:
        GetNtlGameCameraManager().AddDTSoftCurrentFov(m_uCameraStuff.sSoftCurrFov.fLastFov, m_uCameraStuff.sSoftCurrFov.fInterTime, hCinematic)
    elif m_byDTType == CN_CAMERA_SOFT_PAUSE:
        GetNtlGameCameraManager().AddDTSoftPauseNode(m_uCameraStuff.sSoftPause.fLifeTime, m_uCameraStuff.sSoftPause.bLoop, hCinematic)
    elif m_byDTType == CN_CAMERA_SPLINE_CURRENT_DYNAMIC_LOOKAT:
        GetNtlGameCameraManager().AddDTSplineCurrentDynamicLookAtNode(m_uCameraStuff.sSplineCurrDynaLookAt.hSerialId, m_uCameraStuff.sSplineCurrDynaLookAt.fHeightOffset, m_uCameraStuff.sSplineCurrDynaLookAt.chPropKey, m_uCameraStuff.sSplineCurrDynaLookAt.fLifeTime, hCinematic)
    elif m_byDTType == CN_CAMERA_SPLINE_SELF:
        GetNtlGameCameraManager().AddDTSplineSelfNode(m_uCameraStuff.sSplineSelf.vPos, m_uCameraStuff.sSplineSelf.fAngleX, m_uCameraStuff.sSplineSelf.fAngleY, m_uCameraStuff.sSplineSelf.fAngleZ, m_uCameraStuff.sSplineSelf.chPropKey, hCinematic)
    elif m_byDTType == CN_CAMERA_SPLINE_SELF_ACTOR:
        pSobObj = GetNtlSobManager().GetSobObject(m_uCameraStuff.sSplineSelfActor.hSerialId)
        if not pSobObj:
            Finish()
            return

        vPos = pSobObj.GetPosition()
        fHeight = pSobObj.GetSobProxy().GetPLEntityHeight()

        vPos.y += fHeight*m_uCameraStuff.sSplineSelfActor.fHeightRate

        GetNtlGameCameraManager().AddDTSplineSelfNode(vPos, m_uCameraStuff.sSplineSelfActor.fAngleX, m_uCameraStuff.sSplineSelfActor.fAngleY, m_uCameraStuff.sSplineSelfActor.fAngleZ, m_uCameraStuff.sSplineSelfActor.chPropKey, hCinematic)
    elif m_byDTType == CN_CAMERA_LOCK_UNLOCK:
        if m_uCameraStuff.sLockUnLock.bLock:
            GetNtlGameCameraManager().FinishLock()
        else:
            GetNtlGameCameraManager().FinishUnLock()
    else:
        Finish()


def SetDataSoftActorDist(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt, fDelayTime, bAsync) -> None:
    m_fDelayTime = fDelayTime
    m_byDTType = CN_CAMERA_SOFT_ACTOR_DIST
    m_bAsync = bAsync

    m_uCameraStuff.sSoftActorDist.hSerialId = hSerialId
    m_uCameraStuff.sSoftActorDist.fHeightOffset = fHeightOffset
    m_uCameraStuff.sSoftActorDist.fAngleX = fAngleX
    m_uCameraStuff.sSoftActorDist.fAngleY = fAngleY
    m_uCameraStuff.sSoftActorDist.fDistance = fDistance
    m_uCameraStuff.sSoftActorDist.fLifeTime = fLifeTime
    m_uCameraStuff.sSoftActorDist.vLookAt = vLookAt


def SetDataSoftActorDynamicLookAtDist(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, fDelayTime, bAsync) -> None:
    m_fDelayTime = fDelayTime
    m_byDTType = CN_CAMERA_SOFT_ACTOR_DYNAMIC_LOOKAT_DIST
    m_bAsync = bAsync

    m_uCameraStuff.sSoftActorDynaLookAtDist.hSerialId = hSerialId
    m_uCameraStuff.sSoftActorDynaLookAtDist.fHeightOffset = fHeightOffset
    m_uCameraStuff.sSoftActorDynaLookAtDist.fAngleX = fAngleX
    m_uCameraStuff.sSoftActorDynaLookAtDist.fAngleY = fAngleY
    m_uCameraStuff.sSoftActorDynaLookAtDist.fDistance = fDistance
    m_uCameraStuff.sSoftActorDynaLookAtDist.fLifeTime = fLifeTime

def SetDataSoftCurrentRotateX(self, fLastAngle, fInterTime, fLifeTime, fDelayTime, bAsync) -> None:
    m_fDelayTime = fDelayTime
    m_byDTType = CN_CAMERA_SOFT_CURRENT_ROTATE_X
    m_bAsync = bAsync

    m_uCameraStuff.sSoftCurrRot.fLastAngle = fLastAngle
    m_uCameraStuff.sSoftCurrRot.fInterTime = fInterTime
    m_uCameraStuff.sSoftCurrRot.fLifeTime = fLifeTime

def SetDataSoftCurrentRotateY(self, fLastAngle, fInterTime, fLifeTime, fDelayTime, bAsync) -> None:
    m_fDelayTime = fDelayTime
    m_byDTType = CN_CAMERA_SOFT_CURRENT_ROTATE_Y
    m_bAsync = bAsync

    m_uCameraStuff.sSoftCurrRot.fLastAngle = fLastAngle
    m_uCameraStuff.sSoftCurrRot.fInterTime = fInterTime
    m_uCameraStuff.sSoftCurrRot.fLifeTime = fLifeTime

def SetDataSoftCurrentRotateZ(self, fLastAngle, fInterTime, fLifeTime, fDelayTime, bAsync) -> None:
    m_fDelayTime = fDelayTime
    m_byDTType = CN_CAMERA_SOFT_CURRENT_ROTATE_Z
    m_bAsync = bAsync

    m_uCameraStuff.sSoftCurrRot.fLastAngle = fLastAngle
    m_uCameraStuff.sSoftCurrRot.fInterTime = fInterTime
    m_uCameraStuff.sSoftCurrRot.fLifeTime = fLifeTime

def SetDataSoftCurrentFov(self, fLastFov, fInterTime, fDelayTime, bAsync) -> None:
    m_fDelayTime = fDelayTime
    m_byDTType = CN_CAMERA_SOFT_CURRENT_FOV
    m_bAsync = bAsync

    m_uCameraStuff.sSoftCurrFov.fLastFov = fLastFov
    m_uCameraStuff.sSoftCurrFov.fInterTime = fInterTime

def SetDataSoftPause(self, fLifeTime, bLoop, fDelayTime, bAsync) -> None:
    m_fDelayTime = fDelayTime
    m_byDTType = CN_CAMERA_SOFT_PAUSE
    m_bAsync = bAsync

    m_uCameraStuff.sSoftPause.fLifeTime = fLifeTime
    m_uCameraStuff.sSoftPause.bLoop = bLoop

def SetDataSplineCurrentDynamicLookAt(self, hSerialId, fHeightOffset, pPropKey, fLifeTime, fDelayTime, bAsync) -> None:
    m_fDelayTime = fDelayTime
    m_byDTType = CN_CAMERA_SPLINE_CURRENT_DYNAMIC_LOOKAT
    m_bAsync = bAsync

    m_uCameraStuff.sSplineCurrDynaLookAt.hSerialId = hSerialId
    m_uCameraStuff.sSplineCurrDynaLookAt.fHeightOffset = fHeightOffset
    strcpy_s(m_uCameraStuff.sSplineCurrDynaLookAt.chPropKey, 32, pPropKey)
    m_uCameraStuff.sSplineCurrDynaLookAt.fLifeTime = fLifeTime

def SetDataSPlineSelf(self, vPos, fAngleX, fAngleY, fAngleZ, pPropKey, fDelayTime, bAsync) -> None:
    m_fDelayTime = fDelayTime
    m_byDTType = CN_CAMERA_SPLINE_SELF
    m_bAsync = bAsync

    m_uCameraStuff.sSplineSelf.vPos = vPos
    m_uCameraStuff.sSplineSelf.fAngleX = fAngleX
    m_uCameraStuff.sSplineSelf.fAngleY = fAngleY
    m_uCameraStuff.sSplineSelf.fAngleZ = fAngleZ
    strcpy_s(m_uCameraStuff.sSplineSelf.chPropKey, 32, pPropKey)


def SetDataSPlineSelfActor(self, hSerialId, fHeightRate, fAngleX, fAngleY, fAngleZ, pPropKey, fDelayTime, bAsync) -> None:
    m_fDelayTime = fDelayTime
    m_byDTType = CN_CAMERA_SPLINE_SELF_ACTOR
    m_bAsync = bAsync

    m_uCameraStuff.sSplineSelfActor.hSerialId = hSerialId
    m_uCameraStuff.sSplineSelfActor.fHeightRate = fHeightRate
    m_uCameraStuff.sSplineSelfActor.fAngleX = fAngleX
    m_uCameraStuff.sSplineSelfActor.fAngleY = fAngleY
    m_uCameraStuff.sSplineSelfActor.fAngleZ = fAngleZ

    strcpy_s(m_uCameraStuff.sSplineSelfActor.chPropKey, 32, pPropKey)

def SetDataLockUnLock(self, bLock, fDelayTime) -> None:
    m_fDelayTime = fDelayTime
    m_byDTType = CN_CAMERA_LOCK_UNLOCK
    m_uCameraStuff.sLockUnLock.bLock = bLock
    m_bAsync = True  # by daneos

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_byShakeType = CN_CAMERA_SHAKE
        m_fDelayTime = 0.0
        m_fCurrTime = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    if m_fDelayTime <= 0.0:
        if m_byShakeType == CN_CAMERA_SHAKE:
            CNtlCameraShakeController.SetShakeFactor(m_fWeightValue, m_fHeightValue)
            CNtlSLEventGenerator.CameraShake(0, True)
        elif m_byShakeType == CN_CAMERA_SHAKE_FACTOR:
            CNtlCameraShakeController.SetShakeFactor(m_fWeightValue, m_fHeightValue)
        else:
            CNtlCameraShakeController.ResetShakeFactor()

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    if m_fDelayTime <= 0.0:
        Finish()
        return

    m_fCurrTime += fElapsed

    if m_fCurrTime >= m_fDelayTime:
        if m_byShakeType == CN_CAMERA_SHAKE:
            CNtlCameraShakeController.SetShakeFactor(m_fWeightValue, m_fHeightValue)
            CNtlSLEventGenerator.CameraShake(0, True)
        elif m_byShakeType == CN_CAMERA_SHAKE_FACTOR:
            CNtlCameraShakeController.SetShakeFactor(m_fWeightValue, m_fHeightValue)
        else:
            CNtlCameraShakeController.ResetShakeFactor()

        Finish()

def SetData(self, fWeightValue, fHeightValue, fDelayTime) -> None:
    m_byShakeType = CN_CAMERA_SHAKE
    m_fDelayTime = fDelayTime
    m_fWeightValue = fWeightValue
    m_fHeightValue = fHeightValue

def SetDataShakeFactor(self, fWeightValue, fHeightValue) -> None:
    m_byShakeType = CN_CAMERA_SHAKE_FACTOR
    m_fDelayTime = 0.0
    m_fWeightValue = fWeightValue
    m_fHeightValue = fHeightValue


def SetDataShakeFactorReset(self) -> None:
    m_byShakeType = CN_CAMERA_SHAKE_FACTOR_RESET
    m_fDelayTime = 0.0


#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_fDelayTime = 0.0
        m_fCurrTime = 0.0
        m_fLifeTime = 0.0
        m_bFadeIn = True
        m_byRed = 255
        m_byGreen = 255
        m_byBlue = 255
        m_bSend = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    if m_fDelayTime <= 0.0:
        if m_bFadeIn:
            CNtlPLEventGenerator.CinematicFadeIn(m_byFadeType, m_fLifeTime, m_byRed, m_byGreen, m_byBlue, 0)
        else:
            CNtlPLEventGenerator.CinematicFadeOut(m_byFadeType, m_fLifeTime, m_byRed, m_byGreen, m_byBlue, 255)

        m_bSend = True

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    m_fCurrTime += fElapsed

    if not m_bSend:
        if m_fCurrTime >= m_fDelayTime:
            if m_bFadeIn:
                CNtlPLEventGenerator.CinematicFadeIn(m_byFadeType, m_fLifeTime, m_byRed, m_byGreen, m_byBlue, 0)
            else:
                CNtlPLEventGenerator.CinematicFadeOut(m_byFadeType, m_fLifeTime, m_byRed, m_byGreen, m_byBlue, 255)

            m_fCurrTime = m_fCurrTime - m_fDelayTime
            m_bSend = True
    else:
        if m_fCurrTime >= m_fLifeTime:
            Finish()

def SetData(self, byFadeType, bFadeIn, fLifeTime, byRed, byGreen, byBlue, fDelayTime) -> None:
    m_byFadeType = byFadeType
    m_fDelayTime = fDelayTime
    m_fLifeTime = fLifeTime
    m_bFadeIn = bFadeIn
    m_byRed = byRed
    m_byGreen = byGreen
    m_byBlue = byBlue

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_fCurrTime = 0.0
        m_fDelayTime = 0.0
        m_bLoop = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    pass  # TODO(snake): port the rest of this

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    m_fCurrTime += fElapsed

    if m_fCurrTime < m_fDelayTime:
        return

    PlaySound()
    Finish()

def PlaySound(self) -> None:
    tSoundParam: "sNtlSoundPlayParameta" = None
    tSoundParam.iChannelGroup = m_byChannelGroup
    tSoundParam.pcFileName = m_strFileName.c_str()
    tSoundParam.fXPos = m_vPos.x
    tSoundParam.fYPos = m_vPos.y
    tSoundParam.fZPos = m_vPos.z

    # Loop 기능은 막아둔다. Loop 기능을 쓰려면 Stop도 할 수 있어야 한다.
    #tSoundParam.bLoop			= B2b(m_bLoop);

    if tSoundParam.iChannelGroup == CHANNEL_GROUP_BGM:
        tSoundParam.eBGM_Type = BGM_TYPE_CINEMATIC

    GetSoundManager().Play(tSoundParam)

def SetData(self, byChannelGroup, pFileName, pv3Pos, fDelayTime, bLoop=False */) -> None:
    m_byChannelGroup = byChannelGroup
    m_fDelayTime = fDelayTime
    m_strFileName = pFileName
    m_bLoop = bLoop

    if pv3Pos:
        RwV3dAssignMacro(m_vPos, pv3Pos)


#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_END_CINEMATIC_BGM)
    Finish()

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    match m_byOpt:
        case CINEMATIC_CHAROPT_SHADOW:
            CNtlSobCharDecorationProxy.m_bShadowCreate = m_bOnOff
        break
        case CINEMATIC_CHAROPT_SHOW:
            pSobObj = GetNtlSobManager().GetSobObject(m_hSerialId)
            if pSobObj:
                pSobObj.GetSobProxy().EnableProxySystemVisible(m_bOnOff)
        break

    Finish()

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    Finish()

def SetDataShoadow(self, bOnOff) -> None:
    m_byOpt = CINEMATIC_CHAROPT_SHADOW
    m_bOnOff = bOnOff

def SetDataShow(self, hSerialId, bOnOff) -> None:
    m_byOpt = CINEMATIC_CHAROPT_SHOW
    m_bOnOff = bOnOff
    m_hSerialId = hSerialId


#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    match m_byOpt:
        case CINEMATIC_MOONOPT_SHOW:
            GetSceneManager().SetVisiblePlanet(m_bOnOff)
        break
        case CINEMATIC_RAIN_BLOOM_LIGHT:
            GetSceneManager().RunableRainBloomLight(m_fFadeInTime, m_fFadeOutTime)
        break
        case CINEMATIC_RAIN_SKY_LIGHT:
            GetSceneManager().RunableRainSkyLight(m_fFadeInTime, m_fFadeOutTime)
        break

    Finish()

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    Finish()

def SetDataMoon(self, bOnOff) -> None:
    m_byOpt = CINEMATIC_MOONOPT_SHOW
    m_bOnOff = bOnOff

def SetRainBloomLight(self, fFadeInTime, fFadeOutTime) -> None:
    m_byOpt = CINEMATIC_RAIN_BLOOM_LIGHT
    m_fFadeInTime = fFadeInTime
    m_fFadeOutTime = fFadeOutTime

def SetRainSkyLight(self, fFadeInTime, fFadeOutTime) -> None:
    m_byOpt = CINEMATIC_RAIN_SKY_LIGHT
    m_fFadeInTime = fFadeInTime
    m_fFadeOutTime = fFadeOutTime

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_fCurrTime = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    if m_fDelayTime <= 0.0:
        if m_bShow:
            GetNtlDTCinematicManager().RegisterGuiCmd(m_strCmdKey.c_str())
        else:
            GetNtlDTCinematicManager().UnRegisterGuiCmd(m_strCmdKey.c_str())

        CNtlSLEventGenerator.CinematicGuiCommand(m_strCmdKey.c_str(), m_bShow)

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    if m_fDelayTime <= 0.0:
        Finish()
        return

    m_fCurrTime += fElapsed

    if m_fCurrTime >= m_fDelayTime:
        if m_bShow:
            GetNtlDTCinematicManager().RegisterGuiCmd(m_strCmdKey.c_str())
        else:
            GetNtlDTCinematicManager().UnRegisterGuiCmd(m_strCmdKey.c_str())

        CNtlSLEventGenerator.CinematicGuiCommand(m_strCmdKey.c_str(), m_bShow)
        Finish()

def SetData(self, pCmdKey, bShow, fDelayTime) -> None:
    m_strCmdKey = pCmdKey
    m_bShow = bShow
    m_fDelayTime = fDelayTime


#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    API_GetSLPacketGenerator().SendCharDirectPlayAck()
    Logic_SendTutorialCondition( ETL_CONDITION_TYPE_CINEMATIC_PLAY_FINISH )

    Finish()

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    Finish()

def SetData(self) -> None:
    pass  # TODO(snake): port the rest of this




#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_pNode = None
        m_pParent = None

        m_bFinish = False

def __del__(self):
    if m_pNode:
        m_pNode.Exit()
        NTL_DELETE( m_pNode )

def Enter(self) -> None:
    if m_pNode:
        m_pNode.Enter()
    else:
        pChainNode: "CNtlDTCinematicNodeChain" = None

        if not m_listChild.empty():
            it = m_listChild.begin()
            pChainNode = (*it)

            pChainNode.Enter()

        # sibling 실행.
        if not m_listSibling.empty():
            itsibling: "ListChild.iterator" = None
            for itsibling in range(m_listSibling.begin(), m_listSibling.end()):
                pChainNode = (*itsibling)

                pChainNode.Enter()


def Exit(self) -> None:
    if m_pNode:
        m_pNode.Exit()

        NTL_DELETE( m_pNode )


def Update(self, fElapsed) -> None:
    if m_pNode and not m_pNode.IsFinish():
        m_pNode.Update(fElapsed)

    pChainNode: "CNtlDTCinematicNodeChain" = None

    # child 실행.
    if not m_listChild.empty():
        itchild = m_listChild.begin()
        pChainNode = (*itchild)

        pChainNode.Update(fElapsed)

        if pChainNode.IsFinish():

            pChainNode.Exit()

            itchild = m_listChild.erase(itchild)

            if not m_listChild.empty():
                pChainNode = (*itchild)
                pChainNode.Enter()

    # sibling 실행.
    if not m_listSibling.empty():
        itsibling: "ListChild.iterator" = None
        while True:  # was: for(itsibling = m_listSibling.begin(); itsibling != m_listSibling.end();)  TODO(snake): figure out what this loop does
            pChainNode = (*itsibling)

            pChainNode.Update(fElapsed)

            if pChainNode.IsFinish():
                pChainNode.Exit()

                itsibling = m_listSibling.erase(itsibling)
            else:
                itsibling += 1


def SetNode(self, pNode) -> None:
    NTL_ASSERT(m_pNode == None, "CNtlDTCinematicNodeChain::SetNode")

    m_pNode = CNtlDTCinematicNode( pNode )

def SetParentChain(self, pChain) -> None:
    m_pParent = CNtlDTCinematicNodeChain( pChain )

def AddSiblingChain(self, pChain) -> None:
    NTL_ASSERT(pChain != None, "CNtlDTCinematicNodeChain::AddSiblingChain")
    m_listSibling.push_back(CNtlDTCinematicNodeChain( pChain ))

def AddChildChain(self, pChain) -> None:
    NTL_ASSERT(pChain != None, "CNtlDTCinematicNodeChain::AddChildChain")
    m_listChild.push_back(CNtlDTCinematicNodeChain( pChain ))

def IsFinish(self) -> "RwBool":
    if m_pNode:
        if not m_pNode.IsFinish():
            return False

    if m_listSibling.empty() and m_listChild.empty():
        return True

    return False

def GetNode(self) -> "CNtlDTCinematicNode":
    return m_pNode

def GetParentChain(self) -> "CNtlDTCinematicNodeChain":
    return m_pParent
