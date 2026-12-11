# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobDynamicObject.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobDynamicObject.cpp` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobDynamicObject import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# Sound
from NtlSoundManager import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from DynamicObjectTable import *  # noqa: F403 (it is fine)
from NtlSobDynamicObjectAttr import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobDynamicObjectProxy import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self, arg1):
        m_byCurState = eDYNAMIC_OBJECT_STATE_SPAWN
        # m_byFareRate = 기본값;

        SetFlags(SLFLAG_ADD_UPDATE | SLFLAG_TARGET_NEAR_APPROACH )
        SetActorFlags( SLFLAG_ACTOR_HAVE_LIFE)

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CNtlSobDynamicObject::Create")

    # TODO: Proxy 설정
    m_pSobProxy = NTL_NEW CNtlSobDynamicObjectProxy
    m_pSobProxy.Create(0)
    m_pSobProxy.SetSobObj(self)

    if not CNtlSobActor.Create():
        NTL_RETURN(False)

    # Class Name
    SetClassName(SLCLASS_NAME_DYNAMIC_OBJECT)

    NTL_RETURN(True)

def Destroy(self, arg1) -> None:
    NTL_FUNCTION("CNtlSobDynamicObject::Destroy")

    CNtlSobActor.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    CNtlSobActor.Update(fElapsed)

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSobTriggerObject::HandleEvents")

    if pMsg.Id == g_EventSobCreate:
        pSobCreate = SNtlEventSobDynamicObjectCreate(pMsg.pData)

        #// 좌표와 방향 세팅.
        sHStuff: "SWorldHeightStuff" = None
        vPos = pSobCreate.vLoc
        Logic_GetWorldHeight(self, vPos, sHStuff)
        vPos.y = sHStuff.fFinialHeight

        pSobCreate.vLoc.y = vPos.y

        #// trigger object attribute events.
        InitState( pSobCreate.byState )

        GetSobAttr().HandleEvents(pMsg)

        #// proxy setting
        GetSobProxy().HandleEvents(pMsg)
        SetOwnerID( pSobCreate.hOwner )

        vDir = GetSobProxy().GetDirection()
        SetDirection( vDir )
        SetPosition( vPos )
    elif pMsg.Id == g_EventAnimEnd:
        GetSobProxy().HandleEvents(pMsg)
    elif pMsg.Id == g_EventDynamicObjectUpdateState:
        pData = SNtlEventDynamicObjectUpdateState( pMsg.pData )

        UpdateState( pData.pState.byState )

        GetSobProxy().HandleEvents(pMsg)

    CNtlSobActor.HandleEvents(pMsg)

    NTL_RETURNVOID()

def SetDirection(self, pDir) -> None:
    RwV3dAssignMacro(m_vDirection, pDir)

def InitState(self, byState) -> None:
    m_byCurState = byState
    m_byPreState = byState

def UpdateState(self, byState) -> None:
    m_byPreState = m_byCurState
    m_byCurState = byState
