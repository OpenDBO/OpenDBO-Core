# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMLookAtManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMLookAtManager.cpp` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMLookAtManager import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlFSMCharAct import *  # noqa: F403 (it is fine)
from NtlFSMVehicleAct import *  # noqa: F403 (it is fine)


CNtlFSMLookAtManager *CNtlFSMLookAtManager.m_pInstance = None

def GetInstance(self) -> "CNtlFSMLookAtManager":
    return m_pInstance


def __init__(self):
    m_pInstance = self
    m_pFSMCharAct = None
    m_pFSMVehicleAct = None

def __del__(self):
    m_pInstance = None


def Create(self) -> "RwBool":
    m_pFSMCharAct = NTL_NEW CNtlFSMCharAct
    m_pFSMCharAct.Create()

    m_pFSMVehicleAct = NTL_NEW CNtlFSMVehicleAct
    m_pFSMVehicleAct.Create()

    return True

def Destroy(self) -> None:
    if m_pFSMCharAct:
        m_pFSMCharAct.Destroy()
        NTL_DELETE(m_pFSMCharAct)
        m_pFSMCharAct = None

    if m_pFSMVehicleAct:
        m_pFSMVehicleAct.Destroy()
        NTL_DELETE(m_pFSMVehicleAct)
        m_pFSMVehicleAct = None
