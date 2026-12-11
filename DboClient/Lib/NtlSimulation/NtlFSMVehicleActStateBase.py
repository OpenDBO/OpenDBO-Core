# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMVehicleActStateBase.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMVehicleActStateBase.cpp` (192 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMVehicleActStateBase import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSLLogicDef import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlFSMCharActEventProc import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    return CNtlFSMCharActStateBase.Create()

def Destroy(self) -> None:
    CNtlFSMCharActStateBase.Destroy()

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def HandleEvents(self, pMsg) -> "RwUInt32":
    return CNtlFSMCharActStateBase.HandleEvents( pMsg )

def Clone(self, pState) -> None:
    CNtlFSMCharActStateBase.Clone( pState )

def EventProcInputTerrainClick(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION( "CNtlFSMVehicleActStateBase::EventProcInputTerrainClick" )

    if GetFlags() & NTL_FSMSF_NOT_MOVE:
        NTL_RETURN( NTL_FSM_EVENTRES_BLOCK )

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN( NTL_FSM_EVENTRES_BLOCK )

    FSMEvent_CharActTerrainClick( m_pActor, SNtlEventTerrainClick( pMsg.pData ) )

    uiStateId = GetStateId()

    if uiStateId == NTL_FSMSID_MOVE:
        UpdateBehavior()
    else:
        Finish()

        SetNextStateId( NTL_FSMSID_MOVE )

        NTL_RETURN( NTL_FSM_EVENTRES_CHANGE_STATE )

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcInputKeyboardMove(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION( "CNtlFSMVehicleActStateBase::EventProcInputKeyboardMove" )

    if GetFlags() & NTL_FSMSF_NOT_MOVE:
        NTL_RETURN( NTL_FSM_EVENTRES_BLOCK )

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN( NTL_FSM_EVENTRES_BLOCK )

    pKeyboardMove = SNtlEventKeyboardMove( pMsg.pData )

    if GetStateId() == NTL_FSMSID_MOVE:
        pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
        pMoveStuff = pBeData.GetMoveStuff()

        if pMoveStuff.byType == NTL_MOVETARGET_DIR and pKeyboardMove.byMoveFlags == pMoveStuff.byMoveFlags:
            if pKeyboardMove.bAvatarAngleChange:
                m_pActor.SetAngleY( pKeyboardMove.fAvatarAngleY )

            NTL_RETURN( NTL_FSM_EVENTRES_BLOCK )

    FSMEvent_CharActKeyboardMove( m_pActor, pKeyboardMove )

    uiStateId = GetStateId()

    if uiStateId == NTL_FSMSID_MOVE:
        UpdateBehavior()
    else:
        Finish()

        SetNextStateId( NTL_FSMSID_MOVE )

        NTL_RETURN( NTL_FSM_EVENTRES_CHANGE_STATE )

    NTL_RETURN( NTL_FSM_EVENTRES_PASS )

def EventProcInputKeyboardMoveStop(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION( "CNtlFSMVehicleActStateBase::EventProcInputKeyboardMoveStop" )

    if GetFlags() & NTL_FSMSF_NOT_MOVE:
        NTL_RETURN( NTL_FSM_EVENTRES_BLOCK )

    FSMEvent_CharActKeyboardMoveStop( m_pActor )

    Finish()
    SetNextStateId( NTL_FSMSID_IDLE )

    NTL_RETURN( NTL_FSM_EVENTRES_CHANGE_STATE )

def EventProcSobMoveStop(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION( "CNtlFSMVehicleActStateBase::EventProcSobMoveStop" )

    uiResult: "RwUInt32" = None

    pMoveStop = SNtlEventSobMoveStop( pMsg.pData )

    vPos = m_pActor.GetPosition()

    RwV3dSubMacro( vPos, vPos, pMoveStop.vLoc )

    fLen = RwV3dLength( vPos )

    if fLen >= 0.1:
        pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
        pMoveStuff = pBeData.GetMoveStuff()

        if NTL_MOVETARGET_DIR == pMoveStuff.byType:
            SetNextStateId( NTL_FSMSID_ADJUSTMOVE )

            uiResult = NTL_FSM_EVENTRES_CHANGE_STATE
        else:
            uiResult = NTL_FSM_EVENTRES_PASS
    else:
        Behavior_AdjustPositionJumping( m_pActor, pMoveStop.vLoc )
        m_pActor.SetDirection( pMoveStop.vDir )

        uiResult = NTL_FSM_EVENTRES_CHANGE_STATE

    FSMEvent_CharActSobMoveStop( m_pActor, pMoveStop )

    NTL_RETURN( uiResult )
