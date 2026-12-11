# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobInfluence.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobInfluence.cpp` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobInfluence import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSobSyncStatus import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Destroy(self) -> None:
    pSyncStatus: "CNtlSobSyncStatus" = None
    it: "ListSyncStatus.iterator" = None
    for it in range(m_listSyncStatus.begin(), m_listSyncStatus.end()):
        pSyncStatus = (*it)
        pSyncStatus.Destroy()
        pSyncStatus.SetSobParent(None)

        NTL_DELETE( pSyncStatus )

    m_listSyncStatus.clear()

    CNtlSob.Destroy()


def Update(self, fElapsed) -> None:
    # sync simulation object update

    pSyncStatus: "CNtlSobSyncStatus" = None

    it: "ListSyncStatus.iterator" = None
    while True:  # was: for(it = m_listSyncStatus.begin(); it != m_listSyncStatus.end();)  TODO(snake): figure out what this loop does
        pSyncStatus = (*it)
        pSyncStatus.Update(fElapsed)
        if pSyncStatus.IsFinish():
            it = m_listSyncStatus.erase(it)
            pSyncStatus.EventGenerator()
            pSyncStatus.Destroy()
            pSyncStatus.SetSobParent(None)

            NTL_DELETE( pSyncStatus )
        else:
            it += 1

    if m_listSyncStatus.size() == 1:
        it = m_listSyncStatus.begin()
        (*it).Active()


def AddSyncStatus(self, pSobSyncStatus) -> None:
    pSobSyncStatus.SetSobParent(GetSobParent())
    m_listSyncStatus.push_back(pSobSyncStatus)

def RemoveSyncStatus(self, pSobSyncStatus) -> None:
    it: "ListSyncStatus.iterator" = None
    for it in range(m_listSyncStatus.begin(), m_listSyncStatus.end()):
        if (*it) == pSobSyncStatus:
            m_listSyncStatus.erase(it)
            break

def AddSob(self, pSobObj) -> None:
    match pSobObj.GetClassID():
        case SLCLASS_SYNC_STATUS:
            AddSyncStatus(CNtlSobSyncStatus( pSobObj ))
        break

    CNtlSob.AddSob(pSobObj)

def RemoveSob(self, pSobObj) -> None:
    match pSobObj.GetClassID():
        case SLCLASS_SYNC_STATUS:
            RemoveSyncStatus(CNtlSobSyncStatus( pSobObj ))
        break

    CNtlSob.RemoveSob(pSobObj)
