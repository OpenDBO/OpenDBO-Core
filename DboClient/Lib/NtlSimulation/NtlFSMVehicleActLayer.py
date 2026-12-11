# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMVehicleActLayer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMVehicleActLayer.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMVehicleActLayer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlFSMLookAtManager import *  # noqa: F403 (it is fine)
from NtlFSMVehicleActAgent import *  # noqa: F403 (it is fine)
from NtlFSMVehicleAct import *  # noqa: F403 (it is fine)
from NtlFSMVehicleController import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def Create(self, uiController) -> "RwBool":
    m_pFSM = GetNtlFSMLookAtManager().GetFSMVehicleAct()

    m_pAgent = NTL_NEW CNtlFSMVehicleActAgent

    if not m_pAgent.Create():
        return False

    m_pAgent.SetActor( m_pActor )

    CreateController( uiController )

    return True

def Destroy(self) -> None:
    CNtlFSMLayer.Destroy()

def Update(self, fElapsed) -> None:
    CNtlFSMLayer.Update( fElapsed )

def HandleEvents(self, pMsg) -> "RwUInt32":
    return CNtlFSMLayer.HandleEvents( pMsg )

def CreateController(self, uiController) -> None:
    if uiController == SLCONTROLLER_VEHICLE:
        pController = NTL_NEW CNtlFSMVehicleController
        m_pAgent.SetController( pController )
        pController.SetAgent( m_pAgent )
        pController.SetActor( m_pActor )
    elif uiController == SLCONTROLLER_VEHICLE_SYNC:
        pController = NTL_NEW CNtlFSMVehicleSyncController
        m_pAgent.SetController( pController )
        pController.SetAgent( m_pAgent )
        pController.SetActor( m_pActor )
