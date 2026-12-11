# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMVehicleActState.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMVehicleActState.cpp` (485 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMVehicleActState import *  # noqa: F403 (it is fine)

from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlFSMCharActEventProc import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlBehaviorVehicleMove import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobVehicle import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)
from NtlBehaviorVehicle import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlFSMCharActAgent import *  # noqa: F403 (it is fine)
from NtlFSMLayer import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from NtlFSMEventQueuingHelper import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlPacketLockManager import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetStateId( NTL_FSMSID_RIDEONOFF )
        SetStateName( NTL_FSMSN_RIDEONOFF )
        SetFlags( NTL_FSMSF_NOT_ALL )

        m_hDriver = INVALID_SERIAL_ID

def Enter(self) -> None:
    m_hDriver = m_pActor.GetOwnerID()

    pDriver = GetNtlSobManager().GetSobObject( m_hDriver )
    if None == pDriver:
        Finish()
        return

    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    pCtrlStuff = pBeData.GetCtrlStuff()

    if pCtrlStuff.sVehicle.bRideOn:
        pBehaivor = NTL_NEW CNtlBahaviorVehicleRideOn
        pBehaivor.SetData( pDriver )
        AddBehavior( pBehaivor )
    else:
        pBehaivor = NTL_NEW CNtlBahaviorVehicleRideOff
        pBehaivor.SetData( pDriver )
        AddBehavior( pBehaivor )

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    CNtlFSMVehicleActStateBase.Update( fElapsed )

def HandleEvents(self, pMsg) -> "RwUInt32":
    return CNtlFSMVehicleActStateBase.HandleEvents( pMsg )


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetStateId( NTL_FSMSID_IDLE )
        SetStateName( NTL_FSMSN_IDLE )
        SetFlags(NTL_FSMSF_NOT_HURT_STATE)

def Enter(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.byType = NTL_MOVETARGET_NONE
    pMoveStuff.byMoveFlags = NTL_MOVE_NONE

    AttachPlayer( m_pActor.GetOwnerID(), m_pActor.GetSerialID() )

    Vehicle_Anim_Idle()

def Exit(self) -> None:
    DetachPlayer()

def Update(self, fElapsed) -> None:
    vCurPos = m_pVehicle.GetPosition()

    sHStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight( vCurPos, sHStuff )
    vCurPos.y = sHStuff.fFinialHeight + m_pVehicle.GetRideOnHeight() / 100.

    m_pVehicle.SetPosition( vCurPos )

    UpdateVehicleIdleSound()

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventKeyboardMoveStop:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.byType = NTL_MOVETARGET_NONE
        pMoveStuff.byMoveFlags = NTL_MOVE_NONE

        return NTL_FSM_EVENTRES_QUEUING_REFRESH
    elif pMsg.Id == g_EventKeyboardMove or pMsg.Id == g_EventTerrainClick:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()

        idxFuel = Logic_GetRegisterFuelItemTableIndex()

        if not pCtrlStuff.sVehicle.bEngineOn and not API_GetSLPacketLockManager().IsLock_withoutMessage(GU_VEHICLE_ENGINE_START_RES):
            API_GetSLPacketGenerator().SendVehicle_EngineStartReq(idxFuel)

            return NTL_FSM_EVENTRES_QUEUING
    elif pMsg.Id == g_EventSobVehicleEngine:
        pData = pMsg.pData

        if VEHICLE_ENGINE_START == pData.byMessage:
            Finish()

    return CNtlFSMVehicleActStateBase.HandleEvents( pMsg )


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetStateId( NTL_FSMSID_MOVE )
        SetStateName( NTL_FSMSN_MOVE )
        SetFlags(NTL_FSMSF_NOT_HURT_STATE)
        m_byMoveType = NTL_MOVETARGET_NONE

def Enter(self) -> None:
    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )

    pCtrlStuff = pBeData.GetCtrlStuff()

    if pCtrlStuff.sVehicle.bEngineOn:
        pMoveStuff = pBeData.GetMoveStuff()

        if NTL_MOVETARGET_DIR == pMoveStuff.byType:
            m_byMoveType = NTL_MOVETARGET_DIR

            pBehavior = NTL_NEW CNtlBehaviorVehicleKeyboardMove
            AddBehavior(pBehavior)
        elif NTL_MOVETARGET_LOC == pMoveStuff.byType:
            m_byMoveType = NTL_MOVETARGET_LOC

            pBehavior = NTL_NEW CNtlBehaviorVehicleMouseMove
            AddBehavior(pBehavior)
        else:
            Finish()

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    CNtlFSMVehicleActStateBase.Update(fElapsed)

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())

    pCtrlStuff = pBeData.GetCtrlStuff()
    if not pCtrlStuff.sVehicle.bEngineOn:
        Finish()

        return

    pMoveStuff = pBeData.GetMoveStuff()
    if pMoveStuff.byMoveResult & NTL_MOVE_RESULT_FALLING:
        Finish()

        SetNextStateId(NTL_FSMSID_FALLING)

        return

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventTerrainClick:
        if m_byMoveType != NTL_MOVETARGET_LOC:
            m_byMoveType = NTL_MOVETARGET_LOC

            RemoveAllBehavior()

            pBehavior = NTL_NEW CNtlBehaviorVehicleMouseMove

            AddBehavior( pBehavior )
    elif pMsg.Id == g_EventKeyboardMove:
        if m_byMoveType != NTL_MOVETARGET_DIR:
            m_byMoveType = NTL_MOVETARGET_DIR

            RemoveAllBehavior()

            pBehavior = NTL_NEW CNtlBehaviorVehicleKeyboardMove

            AddBehavior( pBehavior )
    elif pMsg.Id == g_EventSobMove:
        FSMEvent_CharActSobMove( m_pActor, pMsg.pData )

        UpdateBehavior()

        return NTL_FSM_EVENTRES_PASS

    return CNtlFSMVehicleActStateBase.HandleEvents( pMsg )


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetStateId( NTL_FSMSID_FOLLOW )
        SetFlags(NTL_FSMSF_NOT_HURT_STATE)
        SetStateName( NTL_FSMSN_FOLLOW )

def Enter(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    if pCtrlStuff.sVehicle.bEngineOn:
        pBehavior = NTL_NEW CNtlBehaviorVehicleFollowMove

        AddBehavior(pBehavior)
    else:
        idxFuel = Logic_GetRegisterFuelItemTableIndex()

        API_GetSLPacketGenerator().SendVehicle_EngineStartReq(idxFuel)

        SetNextStateId(NTL_FSMSID_FOLLOW)

        Finish()

def Exit(self) -> None:
    CNtlFSMVehicleActStateBase.Exit()

def Update(self, fElapsed) -> None:
    CNtlFSMVehicleActStateBase.Update(fElapsed)

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())

    pCtrlStuff = pBeData.GetCtrlStuff()
    if not pCtrlStuff.sVehicle.bEngineOn:
        Finish()

def HandleEvents(self, pMsg) -> "RwUInt32":
    return CNtlFSMVehicleActStateBase.HandleEvents( pMsg )


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetStateId( NTL_FSMSID_ADJUSTMOVE )
        SetStateName( NTL_FSMSN_ADJUSTMOVE )
        SetFlags(NTL_FSMSF_NOT_HURT_STATE)

def Enter(self) -> None:
    pBehavior = NTL_NEW CNtlBehaviorVehicleAdjustMove
    AddBehavior( pBehavior )

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    CNtlFSMVehicleActStateBase.Update( fElapsed )

def HandleEvents(self, pMsg) -> "RwUInt32":
    return CNtlFSMVehicleActStateBase.HandleEvents( pMsg )


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetStateId( NTL_FSMSID_FALLING )
        SetStateName( NTL_FSMSN_FALLING )

        SetFlags( NTL_FSMSF_NOT_JUMP| NTL_FSMSF_NOT_SIT| NTL_FSMSF_NOT_SKILLUSE| NTL_FSMSF_NOT_SOCIALUSE| NTL_FSMSF_NOT_MOVE| NTL_FSMSF_NOT_CAHNGE_HEADING| NTL_FSMSF_NOT_ATTACK_STATE| NTL_FSMSF_NOT_HURT_STATE| NTL_FSMSF_NOT_ATTACK_CAN )

def Enter(self) -> None:
    if m_pActor.GetFlags() & SLFLAG_SERVER_SENDER:
        pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
        pMoveStuff = pBeData.GetMoveStuff()
        if pMoveStuff.byType == NTL_MOVETARGET_LOC:
            AgentQueuingTerrainClick( GetFSMAgent(), pMoveStuff.vDest )
        elif pMoveStuff.byType == NTL_MOVETARGET_DIR:
            AgentQueuingKeyboardMove( GetFSMAgent(), pMoveStuff.byMoveFlags )

    pBehavior = NTL_NEW CNtlBehaviorVehicleFalling
    AddBehavior( pBehavior )

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    CNtlFSMVehicleActStateBase.Update( fElapsed )

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventKeyboardMove:
        pKeyboardMove = SNtlEventKeyboardMove( pMsg.pData )

        pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
        pMoveStuff = pBeData.GetMoveStuff()

        pMoveStuff.byMoveFlags = JumpKeyMapping( pMoveStuff.byMoveFlags, pKeyboardMove.byMoveFlags )

        return NTL_FSM_EVENTRES_QUEUING
    elif pMsg.Id == g_EventKeyboardMoveStop:
        pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.byType = NTL_MOVETARGET_NONE
        pMoveStuff.byMoveFlags = NTL_MOVE_NONE

        return NTL_FSM_EVENTRES_QUEUING
    elif pMsg.Id == g_EventSobMove:
        return NTL_FSM_EVENTRES_QUEUING
    elif pMsg.Id == g_EventSobMoveStop:
        return NTL_FSM_EVENTRES_QUEUING
    elif pMsg.Id == g_EventInputChangeHeading:
        pChangeHeading = SNtlEventInputChangeHading( pMsg.pData )

        if not pChangeHeading.bSoothing:
            pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )

            m_pActor.SetDeltaAngleY( pChangeHeading.fDeltaAngleY )

            return NTL_FSM_EVENTRES_BLOCK

        return NTL_FSM_EVENTRES_BLOCK
    elif pMsg.Id == g_EventSobDirectionFloat:
        pFloat = SNtlEventSobDirectionFloat( pMsg.pData )

        FSMEvent_CharActSobDirectionFloat( m_pActor, pFloat )

        return NTL_FSM_EVENTRES_BLOCK

    return CNtlFSMCharActStateBase.HandleEvents( pMsg )
