# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobFeelingActor.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobFeelingActor.cpp` (231 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobFeelingActor import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlBuffContainer import *  # noqa: F403 (it is fine)
from NtlSobInfluence import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pBuffContainer = None
    m_pPetBuffer = None


def __del__(self):
    pass  # TODO(snake): port the rest of this

def ServerChangeOut(self) -> None:
    if m_pBuffContainer:
        m_pBuffContainer.Destroy()
        NTL_DELETE(m_pBuffContainer)

    if m_pPetBuffer:
        m_pPetBuffer.Destroy()
        NTL_DELETE(m_pPetBuffer)

    CNtlSobActor.ServerChangeOut()


def ServerChangeIn(self) -> None:
    m_pBuffContainer = NTL_NEW CNtlBuffContainer
    m_pBuffContainer.SetObj(self)
    m_pBuffContainer.Create()

    m_pPetBuffer = NTL_NEW CNtlPetBuffer
    m_pPetBuffer.Create()

    CNtlSobActor.ServerChangeIn()

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobFeelingActor::Create")

    m_pBuffContainer = NTL_NEW CNtlBuffContainer
    m_pBuffContainer.SetObj(self)
    if not m_pBuffContainer.Create():
        NTL_RETURN(False)

    m_pPetBuffer = NTL_NEW CNtlPetBuffer
    if not m_pPetBuffer.Create():
        NTL_RETURN(False)

    NTL_RETURN(CNtlSobActor.Create())

def Destroy(self) -> None:
    if m_pBuffContainer:
        m_pBuffContainer.Destroy()
        NTL_DELETE(m_pBuffContainer)

    if m_pPetBuffer:
        m_pPetBuffer.Destroy()
        NTL_DELETE(m_pPetBuffer)

    CNtlSobActor.Destroy()



def Update(self, fElapsed) -> None:
    CNtlSobActor.Update(fElapsed)

def CreateSobInfluence(self) -> "CNtlSobInfluence":
    pSobInfluence = NTL_NEW CNtlSobInfluence
    pSobInfluence.Create()
    pSobInfluence.PostCreate()
    return pSobInfluence

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSobFeelingActor::HandleEvents")

    if pMsg.Id == g_EventSobBuffAdd:
        m_pBuffContainer.HandleEvents(pMsg)
        NTL_RETURNVOID()
    elif pMsg.Id == g_EventSobBuffDrop:
        m_pBuffContainer.HandleEvents(pMsg)
        NTL_RETURNVOID()
    elif pMsg.Id == g_EventSobBuffRefreshAll:
        m_pBuffContainer.HandleEvents(pMsg)
        NTL_RETURNVOID()
    elif pMsg.Id == g_EventSobBuffActivate:
        m_pBuffContainer.HandleEvents(pMsg)
        NTL_RETURNVOID()
    elif pMsg.Id == g_EventSobBuffAutoRecover:
        m_pBuffContainer.HandleEvents(pMsg)
        NTL_RETURNVOID()
    elif pMsg.Id == g_EventSobFainting:
        SobFaintingEventHandler(pMsg)
    elif pMsg.Id == g_EventSobEquipChange:
        SobEquipChangeEventHandler(pMsg)
    elif pMsg.Id == g_EventSubWeaponActive:
        SobSubWeaponActiveEventHandler(pMsg)
    elif pMsg.Id == g_EventSubWeaponDeActive:
        SobSubWeaponDeActiveEventHandler(pMsg)
    elif pMsg.Id == g_EventAnimPostEffect:
        SobPostEffectEventHandler(pMsg)
    elif pMsg.Id == g_EventAnimColorChange:
        pSobProxy = GetSobProxy()
        if pSobProxy:
            pSobProxy.HandleEvents(pMsg)

    CNtlSobActor.HandleEvents(pMsg)

    NTL_RETURNVOID()


def SetPosition(self, pPos) -> None:
    vPos: "RwV3d" = None
    RwV3dAssignMacro(vPos, pPos)
    pSobMoveableAttr = CNtlSobMoveableAttr(GetSobAttr())
    vPos.y += pSobMoveableAttr.GetFlyHeight()

    CNtlSob.SetPosition(vPos)


def SobFaintingEventHandler(self, pMsg) -> None:
    pSobProxy = GetSobProxy()
    if pSobProxy == None:
        return

    pSobProxy.HandleEvents(pMsg)


def SobEquipChangeEventHandler(self, pMsg) -> None:
    pSobProxy = GetSobProxy()
    if pSobProxy == None:
        return

    pSobProxy.HandleEvents(pMsg)

def SobSubWeaponActiveEventHandler(self, pMsg) -> None:
    pSobProxy = GetSobProxy()
    if pSobProxy == None:
        return

    pSobProxy.HandleEvents(pMsg)

def SobSubWeaponDeActiveEventHandler(self, pMsg) -> None:
    pSobProxy = GetSobProxy()
    if pSobProxy == None:
        return

    pSobProxy.HandleEvents(pMsg)

def SobPostEffectEventHandler(self, pMsg) -> None:
    # 실제 구현은 프록시에서 한다.
    pSobProxy = GetSobProxy()
    if not pSobProxy:
        return

    pSobProxy.HandleEvents(pMsg)
