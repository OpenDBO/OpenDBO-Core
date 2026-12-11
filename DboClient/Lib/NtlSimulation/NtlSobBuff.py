# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobBuff.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobBuff.cpp` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobBuff import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobBuffAttr import *  # noqa: F403 (it is fine)
from NtlSobBuffIcon import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        m_pIcon = NTL_NEW CNtlSobBuffIcon
        m_pIcon.SetSobObj(self)

        m_iVisualId = NTL_INVALID_VALUE

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    def NTL_FUNCTION(Create):

        if not CNtlSob.Create():
            NTL_RETURN(False)

    # class name 설정.
    SetClassName(SLCLASS_NAME_BUFF)

    # icon 생성.
    m_pIcon.Create()
    m_pIcon.PostCreate()

    NTL_RETURN(True)

def Destroy(self) -> None:
    def NTL_FUNCTION(Destroy):

        # icon destroy
        if m_pIcon:
            m_pIcon.Destroy()

            NTL_DELETE( m_pIcon )

    list.iterator it
    for it in range(m_listPLEntity.begin(), m_listPLEntity.end()):
        pPLEntity = (*it)
        GetSceneManager().DeleteEntity(pPLEntity)

    m_listPLEntity.clear()

    CNtlSob.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    if m_pIcon:
        m_pIcon.Update( fElapsed )

def HandleEvents(self, pMsg) -> None:
    def NTL_FUNCTION(HandleEvents):

        if pMsg.Id == g_EventSobCreate:
            # buff attribute events.
            GetSobAttr().HandleEvents(pMsg)

            # buff icon events.
            m_pIcon.HandleEvents(pMsg)
    elif pMsg.Id == g_EventSobBuffActivate:
        # buff icon events.
        m_pIcon.HandleEvents(pMsg)
    elif pMsg.Id == g_EventSobBuffAutoRecover:
        # buff icon events.
        m_pIcon.HandleEvents(pMsg)

    NTL_RETURNVOID()

def GetIcon(self) -> "CNtlSobIcon":
    return m_pIcon

def AddPLEntity(self, pPLEntity) -> None:
    if pPLEntity.GetClassType() == PLENTITY_EFFECT:
        pPLEffect = CNtlInstanceEffect(pPLEntity)
        if not pPLEffect.IsAutoDelete():
            m_listPLEntity.push_back(pPLEntity)
    else:
        m_listPLEntity.push_back(pPLEntity)
