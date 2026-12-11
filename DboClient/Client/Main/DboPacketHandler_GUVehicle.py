# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_GUVehicle.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_GUVehicle.cpp` (130 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_GUVehicle.cpp
# Author		: Hong sungbock
# Copyright		: (주)NTL
# Date			: 2009. 1. 6
# Abstract		: Vechicle 관련 패킷
#
# Desc         :

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)


# The vehicle sob has its own FSM/state independent from the driver's, so the driver-targeted
# SobVehicleEngine event never reaches it. Write the engine flag on the vehicle sob directly,
# otherwise CNtlSobVehicle::UpdateRideOnHeight() and the vehicle's own FSM states keep reading
# a stale engine state and the ride height never lowers when the engine is turned off.
def NotifyVehicleSobEngineState(hDriverHandle, byMessage) -> None:
    pDriver = GetNtlSobManager().GetSobObject(hDriverHandle)
    if not pDriver or pDriver.GetVehicleID() == INVALID_SERIAL_ID:
        return

    pVehicleSob = CNtlSobActor(GetNtlSobManager().GetSobObject(pDriver.GetVehicleID()))
    if not pVehicleSob:
        return

    bEngineOn = (VEHICLE_ENGINE_START == byMessage)

    pVehicleState = pVehicleSob.GetServerFullState()
    if pVehicleState:
        pVehicleState.sCharStateBase.aspectState.sAspectStateDetail.sVehicle.bIsEngineOn = bEngineOn

    pVehicleBeData = CNtlBeCharData(pVehicleSob.GetBehaviorData())
    if pVehicleBeData:
        pVehicleBeData.GetCtrlStuff().sVehicle.bEngineOn = bEngineOn

def PacketHandler_GUVehicleStartNfy(pPacket) -> None:
    # The riding on the riding starts or rides while riding appears
    pResult = pPacket


    CNtlSLEventGenerator.SobVehicleStart(pResult.hDriverHandle, pResult.hVehicleItem, pResult.idVehicleItemTblidx)

def PacketHandler_GUVehicleEndRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_VEHICLE_END_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_VEHICLE_END_RES"), True)
        return

def PacketHandler_GUVehicleEngineStartRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_VEHICLE_ENGINE_START_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_VEHICLE_ENGINE_START_RES"), True)
        return

    CNtlSLEventGenerator.SobVehicleEngine(Logic_GetAvatarHandle(), VEHICLE_ENGINE_START)

def PacketHandler_GUVehicleEngineStartNfy(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.SobVehicleEngine(pResult.hDriverHandle, VEHICLE_ENGINE_START)
    NotifyVehicleSobEngineState(pResult.hDriverHandle, VEHICLE_ENGINE_START)

def PacketHandler_GUVehicleEngineStopRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_VEHICLE_ENGINE_STOP_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SobVehicleEngine(Logic_GetAvatarHandle(), VEHICLE_ENGINE_FAIL_REQUEST_STOP)
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_VEHICLE_ENGINE_STOP_RES"), True)
        return

def PacketHandler_GUVehicleEngineStopNfy(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.SobVehicleEngine(pResult.hDriverHandle, VEHICLE_ENGINE_STOP)
    NotifyVehicleSobEngineState(pResult.hDriverHandle, VEHICLE_ENGINE_STOP)

def PacketHandler_GUVehicleStuntNfy(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.SobVehicleStunt( pResult.hDriverHandle )

def PacketHandler_GUVehicleFuelInsertRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_VEHICLE_FUEL_INSERT_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_VEHICLE_FUEL_INSERT_RES"), True)
        return

    CNtlSLEventGenerator.SobVehicleEngine(Logic_GetAvatarHandle(), VEHICLE_ENGINE_REG_FUEL, pResult.hItem)
