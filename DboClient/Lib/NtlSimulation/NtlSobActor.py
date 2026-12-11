# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobActor.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobActor.cpp` (387 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlFSMLayer import *  # noqa: F403 (it is fine)
from NtlFSMAgent import *  # noqa: F403 (it is fine)
from NtlFSMCharActAgent import *  # noqa: F403 (it is fine)
from NtlFSMUtil import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlSobInfluence import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)


def __init__(self):
    m_uiActFlags = 0
    m_pFSMLayer = None
    m_pSobInfluence = None
    m_byServerSyncAvatarType = 0

    m_hFinialHurtSerialId = INVALID_SERIAL_ID
    m_fHurtOverTime = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetServerFullState(self) -> "sCHARSTATE":
    if m_pFSMLayer:
        pAgent = CNtlFSMCharActAgent( m_pFSMLayer.GetFSMAgent() )

        if pAgent:
            return pAgent.GetServerFullState()

    return None

def ServerChangeOut(self) -> None:
    if m_pSobInfluence:
        m_pSobInfluence.SetSobParent(None)
        m_pSobInfluence.Destroy()

        NTL_DELETE( m_pSobInfluence )

    CNtlSob.ServerChangeOut()

def ServerChangeIn(self) -> None:
    m_pSobInfluence = CreateSobInfluence()
    if m_pSobInfluence:
        m_pSobInfluence.SetSobParent(self)

    CNtlSob.ServerChangeIn()

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobActor::Create")

    m_pFSMLayer = CreateFSM()
    m_pSobInfluence = CreateSobInfluence()
    if m_pSobInfluence:
        m_pSobInfluence.SetSobParent(self)

    if not CNtlSob.Create():
        NTL_RETURN(False)

    # event handler function link
    m_mapEventFunc[g_EventSobTargetSelect.Get_pEventId()] = CNtlSobActor.SobTargetSelectEventHandler
    m_mapEventFunc[g_EventSobAttackSelect.Get_pEventId()] = CNtlSobActor.SobAttackSelectEventHandler
    m_mapEventFunc[g_EventSobTargetSelectRelease.Get_pEventId()] = CNtlSobActor.SobTargetSelectReleaseEventHandler

    # Proxy에서 처리하는 이벤트를
    m_mapEventFunc[g_EventSobAttackMarkRelease.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventSobGotFocus.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventSobLostFocus.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventShareTargetSelect.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventShareTargetRelease.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventTenkaichiMarking.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler

    m_mapEventFunc[g_EventSobEventTitleEffect.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler

    m_mapEventFunc[g_EventSobTargetMarkSelect.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventSobTargetMarkRelease.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventTransform.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventMobTransform.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventTransformCandy.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventTransformRollingAttack.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventSobSkillAction.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventSobSkillActioned.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler
    m_mapEventFunc[g_EventAnimHit.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler

    m_mapEventFunc[g_EventCinematicScale.Get_pEventId()] = CNtlSobActor.SobProxyEventHandler

    NTL_RETURN(True)

def Destroy(self) -> None:
    if m_pSobInfluence:
        m_pSobInfluence.SetSobParent(None)
        m_pSobInfluence.Destroy()

        NTL_DELETE( m_pSobInfluence )

    if m_pFSMLayer:
        m_pFSMLayer.Destroy()

        NTL_DELETE( m_pFSMLayer )

    CNtlSob.Destroy()

def Update(self, fElapsed) -> None:
    if m_pFSMLayer:
        m_pFSMLayer.Update(fElapsed)

    if m_pSobInfluence:
        m_pSobInfluence.Update(fElapsed)

    if m_hFinialHurtSerialId != INVALID_SERIAL_ID:
        m_fHurtOverTime += fElapsed
        if m_fHurtOverTime >= 5.0:
            m_hFinialHurtSerialId = INVALID_SERIAL_ID

    CNtlSob.Update(fElapsed)

def HandleEvents(self, pMsg) -> None:
    it = m_mapEventFunc.find( pMsg.Id )
    if it != m_mapEventFunc.end():
        (self.*(*it).second)( pMsg )

    pVehicleObj = GetNtlSobManager().GetSobObject( GetVehicleID() )

    if None == pVehicleObj or not GetEventHook():
        if pMsg.Id != g_EventShareTargetSelect and pMsg.Id != g_EventShareTargetRelease:
            if m_pFSMLayer:
                m_pFSMLayer.HandleEvents( pMsg )
    else:
        pVehicleObj.HandleEvents( pMsg )

def Dump(self, dump) -> None:
    CNtlSob.Dump(dump)

def AddSob(self, pSobObj) -> None:
    CNtlSob.AddSob(pSobObj)

    if m_pSobInfluence:
        m_pSobInfluence.AddSob(pSobObj)

def RemoveSob(self, pSobObj) -> None:
    CNtlSob.RemoveSob(pSobObj)

    if m_pSobInfluence:
        m_pSobInfluence.RemoveSob(pSobObj)

def CanMove(self) -> "RwBool":
    if m_pFSMLayer:
        pStateBase = m_pFSMLayer.GetCurrentState()
        return FSMUtil_CanMoveState(pStateBase)
    else:
        return False

def CanAttack(self) -> "RwBool":
    if m_pFSMLayer:
        pStateBase = m_pFSMLayer.GetCurrentState()
        return FSMUtil_CanAttackState(pStateBase)
    else:
        return False

def CanHurted(self) -> "RwBool":
    if m_pFSMLayer:
        if m_pFSMLayer.GetFSMAgent().IsAttackDisallow():
            return False

        pStateBase = m_pFSMLayer.GetCurrentState()
        return FSMUtil_CanHurtState(pStateBase)

    return False

def CanClick(self) -> "RwBool":
    if m_pFSMLayer:
        if m_pFSMLayer.GetFSMAgent().IsClickDisable():
            return False

    if not Logic_CanTargetted(self):
        return False

    return True

def IsAirMode(self) -> "RwBool":
    if m_pFSMLayer:
        return m_pFSMLayer.GetFSMAgent().IsAirMode()

    return False

def IsFightingMode(self) -> "RwBool":
    if m_pFSMLayer:
        return m_pFSMLayer.GetFSMAgent().IsFightingMode()

    return False

def IsClickDisable(self) -> "RwBool":
    if m_pFSMLayer:
        return m_pFSMLayer.GetFSMAgent().IsClickDisable()

    return False

def IsClientUIDisable(self) -> "RwBool":
    if m_pFSMLayer:
        return m_pFSMLayer.GetFSMAgent().IsClientUIDisable()

    return False

def IsDie(self) -> "RwBool":
    if m_pFSMLayer:
        return m_pFSMLayer.GetFSMAgent().IsDie()

    return False


def NotifyStateEnter(self, uiStateId) -> None:
    if GetSobProxy():
        GetSobProxy().NotifyStateEnter(uiStateId)

def NotifyStateExit(self, uiOldState, uiNewState) -> None:
    if GetSobProxy():
        GetSobProxy().NotifyStateExit(uiOldState, uiNewState)

def GetCurrentState(self) -> "CNtlFSMStateBase":
    if not m_pFSMLayer:
        return None
    return m_pFSMLayer.GetCurrentState()


#/////////////////////////////////////////////////////
# event handler
#/////////////////////////////////////////////////////

def SobTargetSelectEventHandler(self, pMsg) -> None:
    pSobProxy = GetSobProxy()
    if pSobProxy == None:
        return

    pSobProxy.HandleEvents(pMsg)

    if GetFlags() & SLFLAG_TARGET_SELECT_GUI_UPDATE:
        pSobTargetSelect = SNtlEventSobTargetSelect( pMsg.pData )
        if GetSerialID() == pSobTargetSelect.hSerialId:
            CNtlSLEventGenerator.SobTargetUpdate(GetSerialID(), True)


def SobAttackSelectEventHandler(self, pMsg) -> None:
    pSobProxy = GetSobProxy()
    if pSobProxy == None:
        return

    pSobProxy.HandleEvents(pMsg)

    if GetFlags() & SLFLAG_TARGET_SELECT_GUI_UPDATE:
        pSobAttackSelect = SNtlEventSobAttackSelect( pMsg.pData )
        if GetSerialID() == pSobAttackSelect.hSerialId:
            CNtlSLEventGenerator.SobTargetUpdate(GetSerialID(), True)


def SobTargetSelectReleaseEventHandler(self, pMsg) -> None:
    pSobProxy = GetSobProxy()
    if pSobProxy == None:
        return

    pSobProxy.HandleEvents(pMsg)

    if GetFlags() & SLFLAG_TARGET_SELECT_GUI_UPDATE:
        CNtlSLEventGenerator.SobTargetUpdate(GetSerialID(), False)

def SetFinialHurtSerialId(self, hAttackSerialId) -> None:
    m_hFinialHurtSerialId = hAttackSerialId
    m_fHurtOverTime = 0.0

def SobProxyEventHandler(self, pMsg) -> None:
    if GetSobProxy():
        GetSobProxy().HandleEvents(pMsg)
