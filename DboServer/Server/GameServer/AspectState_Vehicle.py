# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AspectState_Vehicle.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AspectState_Vehicle.cpp` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AspectState_Vehicle import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CAspectState(ASPECTSTATE_VEHICLE, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def CopyAspectTo(self, pStateDetail) -> "int":
    pPlayer = m_pParent

    pStateDetail.sVehicle.idVehicleItemHandle = pPlayer.GetVehicleItemHandle()
    pStateDetail.sVehicle.idVehicleTblidx = pPlayer.GetVehicleTblidx()
    pStateDetail.sVehicle.bIsEngineOn = pPlayer.GetVehicleEngine()

    return len(sASPECTSTATE_VEHICLE)

def CopyAspectFrom(self, pStateDetail) -> None:
    pass  # TODO(snake): port the rest of this
