# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobActionSkill.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobActionSkill.cpp` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobActionSkill import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobActionSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobActionSkillIcon import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_bySlotIdx = 0
        m_pIcon = NTL_NEW CNtlSobActionSkillIcon
        m_pIcon.SetSobObj(self)

def __del__(self):
    # icon destroy
    if m_pIcon:
        m_pIcon.Destroy()

        NTL_DELETE( m_pIcon )

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobActionSkill::Create")

    if not CNtlSob.Create():
        NTL_RETURN(False)

    # class name 설정.
    SetClassName(SLCLASS_NAME_ACTIONSKILL)

    m_pIcon.Create()
    m_pIcon.PostCreate()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSobActionSkill::Destroy")

    # icon destroy
    if m_pIcon:
        m_pIcon.Destroy()

        NTL_DELETE( m_pIcon )

    CNtlSob.Destroy()

    NTL_RETURNVOID()


def Update(self, fElapsed) -> None:
    if m_pIcon:
        m_pIcon.Update(fElapsed)

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pActionSkillCreate = SNtlEventSobActionSkillCreate(pMsg.pData)

        # skill attribute events.
        GetSobAttr().HandleEvents(pMsg)

        # skill instance events.
        SetSlotIdx(pActionSkillCreate.bySlotIdx)

        # skill icon events.
        m_pIcon.HandleEvents(pMsg)

def GetIcon(self) -> "CNtlSobIcon":
    return m_pIcon
