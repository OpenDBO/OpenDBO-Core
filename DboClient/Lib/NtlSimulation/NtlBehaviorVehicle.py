# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorVehicle.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorVehicle.cpp` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "precomp_ntlsimulation.h"
from NtlBehaviorVehicle import *  # noqa: F403 (it is fine)

from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobVehicle import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        m_pSobDriver = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetData(self, pSobDriver) -> None:
    m_pSobDriver = pSobDriver

def Enter(self) -> None:
    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    pCtrlStuff = pBeData.GetCtrlStuff()

    if pCtrlStuff.sVehicle.bCreateUpdate:
        CNtlBHVehicleEntityMng.AttachEntity( NTL_NEW CNtlBHVehicleAOIRideOn( m_pSobDriver, m_pActor ) )
    else:
        # Vehicle item을 투척한다
        CNtlBHVehicleEntityMng.AttachEntity( NTL_NEW CNtlBHVehicleCharThrowVehicleItem( m_pSobDriver, m_pActor ) )

        # Vehicle 탑승
        CNtlBHVehicleEntityMng.AttachEntity( NTL_NEW CNtlBHVehicleNoDirRideOn( m_pSobDriver, m_pActor ) )

def Exit(self) -> None:
    # Avatar인 경우 UI를 출력 한다

    if m_pSobDriver.GetClassID() == SLCLASS_AVATAR:
        m_pSobDriver.SetEventHook( False )

        pBeData = CNtlBeCharData( m_pSobDriver.GetBehaviorData() )
        if pBeData:
            pCtrlStuff = pBeData.GetCtrlStuff()

            CNtlSLEventGenerator.SobVehicleEngine(m_pSobDriver.GetSerialID(), VEHICLE_READY, pCtrlStuff.sVehicle.hVehicleItem)

            m_pSobDriver.SetEventHook(True)

    CNtlSLEventGenerator.SobServerUpdateStatePostMsg( m_pActor.GetSerialID(), m_pActor.GetServerFullState())

def Update(self, fElapsed) -> None:
    if not CNtlBHVehicleEntityMng.Update( fElapsed ):
        Finish()

def HandleEvents(self, pMsg) -> "RwUInt32":
    CNtlBHVehicleEntityMng.HandleEvents( pMsg )

    return 0

def UpdateData(self) -> None:
    pass  # TODO(snake): port the rest of this


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        m_pSobDriver = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetData(self, pSobDriver) -> None:
    m_pSobDriver = pSobDriver

def Enter(self) -> None:
    # Effect when getting off
    m_pActor.GetSobProxy().CreatePLEffect( NTL_VID_VEHICLE_RIDEOFF, m_pActor.GetPosition() )

    m_pSobDriver.SetEventHook( False )

    # Driver의 상태를 복구 시킨다

    pState = m_pActor.GetServerFullState()
    CNtlSLEventGenerator.SobServerUpdateAspect( m_pSobDriver.GetSerialID(), pState.sCharStateBase.aspectState )
    CNtlSLEventGenerator.SobServerUpdateState( m_pSobDriver.GetSerialID(), pState )

    # Avatar인 경우 UI를 제거 한다

    if m_pSobDriver.GetClassID() == SLCLASS_AVATAR:
        CNtlSLEventGenerator.SobVehicleEngine( m_pSobDriver.GetSerialID(), VEHICLE_ENGINE_END )

    m_pSobDriver.SetEventHook( True )

    Finish()

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> "RwUInt32":
    return 0

def UpdateData(self) -> None:
    pass  # TODO(snake): port the rest of this


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
