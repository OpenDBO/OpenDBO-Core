# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTLSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTLSystem.cpp` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DboTLSystem import *  # noqa: F403 (it is fine)
from DboTLLoader import *  # noqa: F403 (it is fine)
from DboTLController import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)


def __init__(self):
    m_bActive = False

    m_pTLLoader = None
    m_pTLController = None


def __del__(self):
    Delete()


def SetActive(self, bActive) -> None:
    m_bActive = bActive


def Create(self) -> "RwBool":
    m_pTLLoader = NTL_NEW CDboTLLoader

    if m_pTLLoader.Load():
        m_pTLController = NTL_NEW CDboTLController

        pTLSyncGroupList = m_pTLLoader.GetTLSyncGroupList()
        it = pTLSyncGroupList.begin()
        while True:  # was: for(; it != pTLSyncGroupList->end(); ++it)  TODO(snake): figure out what this loop does
            m_pTLController.PushTLSyncGroup( *it )

        return True
    else:
        NTL_DELETE( m_pTLLoader )

        return False


def Update(self, fElapsed) -> None:
    if not m_bActive:
        return

    if m_pTLController:
        m_pTLController.Update( fElapsed )


def Delete(self) -> None:
    NTL_DELETE( m_pTLController )
    NTL_DELETE( m_pTLLoader )


def Skip(self) -> None:
    m_pTLController.Skip()


def IsSkipping(self) -> "RwBool":
    return m_pTLController.IsSkipping()


def HandleEvents(self, pMsg) -> None:
    if m_pTLController:
        m_pTLController.HandleEvents( pMsg )
