# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobVehicleAttr.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobVehicleAttr.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobVehicleAttr import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from TableContainer import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        m_pVehicleTable = None


def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pSobVehicleCreate = pMsg.pData

        m_pVehicleTable = API_GetTableContainer().GetVehicleTable().FindData( pSobVehicleCreate.uiVehicleTblIdx )
