# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlVehicleHelper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlVehicleHelper.h` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : NtlVehicleHelper.h
* Author : JeongHo, Rho
* Copyright : (주)NTL
* Date : 2008. 11. 6
* Abstract : Vehicle helper class
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
*
*****************************************************************************/

# #ifndef __NTL_VEHICLEHELPER_H__  (preprocessor? i barely know her)
__NTL_VEHICLEHELPER_H__ = True


from NtlSLDef import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSoundDefines import *  # noqa: F403 (it is fine)


CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CNtlSobPlayer = object  # forward declaration (python: "what is a forward declaration")
CNtlSobVehicle = object  # forward declaration (python: "what is a forward declaration")


sVEHICLE_TBLDAT = object  # forward declaration (python: "what is a forward declaration")


class AnonymousEnum1238(IntEnum):
    VEHICLE_SRP_X_ANIMATION_START = 0
    VEHICLE_SRP_X_IDLE = VEHICLE_SRP_X_ANIMATION_START
    VEHICLE_SRP_X_RUN = auto()
    VEHICLE_SRP_X_START = auto()
    VEHICLE_SRP_X_STOP = auto()
    VEHICLE_SRP_X_JUMP = auto()
    VEHICLE_SRP_X_TURN_LEFT = auto()
    VEHICLE_SRP_X_TURN_RIGHT = auto()
    VEHICLE_SRP_X_LANDING = auto()
    VEHICLE_SRP_X_ANIMATION_END = VEHICLE_SRP_X_LANDING

class eVehicleSoundLoop(IntEnum):
    VEHICLE_SOUND_LOOP_NONE = auto()
    VEHICLE_SOUND_LOOP_IDLE = auto()
    VEHICLE_SOUND_LOOP_RUN = auto()


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlVehicleHelper:
    # public:  (we are all consenting adults here)
    mapdef_VEHICLE_ANIM_MAPPER = dict

    # protected:  (we are all consenting adults here)
    self.m_defAminMapper: "mapdef_VEHICLE_ANIM_MAPPER" = None

    self.m_pPlayer: "CNtlSobPlayer" = None
    self.m_pVehicle: "CNtlSobVehicle" = None

    self.m_pVehicleTblData: "sVEHICLE_TBLDAT" = None

    self.m_bStrunAniPlay: "RwBool" = None

    self.m_hVehicleLoopSoundHandle: "SOUND_HANDLE" = None
    self.m_eVehicleSoundLoop: "eVehicleSoundLoop" = None
    self.m_acLastLoopFileName = [None] * 64  # was char[64]

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def AttachPlayer(self, hDriver, hVehicle) -> None: ...
    def DetachPlayer(self) -> None: ...

    def IsDriver(self) -> "RwBool": ...

    def Vehicle_EnableVisible(self, bVisible) -> None: ...

    def Vehicle_Anim_Idle(self, bBlend=True) -> None: ...
    def Vehicle_Anim_Run(self) -> None: ...
    def Vehicle_Anim_Start(self) -> None: ...
    def Vehicle_Anim_Stop(self) -> None: ...
    def Vehicle_Anim_Jump(self) -> None: ...
    def Vehicle_Anim_TurnLeft(self) -> None: ...
    def Vehicle_Anim_TurnRight(self) -> None: ...
    def Vehicle_Anim_Landing(self) -> None: ...

    def UpdateEvent(self, pMsg) -> None: ...

    def UpdateVehicleIdleSound(self) -> None: ...
    def UpdateVehicleLoopSoundPosition(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def GetVehicleAnimIdxFromSRPType(self, bySRPType, byRVAnimIdx) -> "RwUInt32": ...

    def Vehicle_SetLoopSound(self, eLoop, pcFileName) -> None: ...
    def Vehicle_PlayOneShotSound(self, pcFileName) -> None: ...
    def Vehicle_StopLoopSound(self) -> None: ...
    def Vehicle_IsLoopSoundAlive(self) -> "RwBool": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


# #endif
