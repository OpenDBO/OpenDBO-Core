# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobVehicle.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobVehicle.cpp` (243 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobVehicle import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLCharacter import *  # noqa: F403 (it is fine)

# simulation
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobVehicleAttr import *  # noqa: F403 (it is fine)
from NtlSobVehicleProxy import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlFSMVehicleActLayer import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobProxySystemEffect.h_.._for_delete import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetFlags( SLFLAG_ADD_UPDATE | SLFLAG_OBJECT_COLLISION | SLFLAG_CAN_SWIMMING | SLFLAG_FALLING_ENABLE )

        m_pBeData = None

        m_bAttachDriver = False

        # Centimeter 단위로 계산함
        m_fRideOnOffAccel = 200.
        m_fRideOnOffMaxSpeed = 200.
        m_fRideOnOffCurSpeed = 0.
        m_fTargetRideOnHeight = 0.
        m_fCurRideOnHeight = 0.

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    SetClassName( SLCLASS_NAME_VEHICLE )

    m_pSobProxy = NTL_NEW CNtlSobVehicleProxy
    m_pSobProxy.Create( 0 )
    m_pSobProxy.SetSobObj( self )

    m_pBeData = NTL_NEW CNtlBeCharData

    if not CNtlSobActor.Create():
        return False

    m_pSobProxySystemEffect = None

    return True

def Destroy(self) -> None:
    if m_pSobProxySystemEffect:
        pDriver = GetNtlSobManager().GetSobObject(GetOwnerID())
        if pDriver:
            pDriver.GetSobProxy().RemoveVisualSystemEffectAlpha(m_pSobProxySystemEffect)
        else:
            del m_pSobProxySystemEffect

    NTL_DELETE( m_pBeData )

    CNtlSobActor.Destroy()

def Update(self, fElapsed) -> None:
    CNtlSobActor.Update( fElapsed )

    UpdateRideOnHeight( fElapsed )

    UpdateAttachDriverAndVehicle( fElapsed )

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pSobCreate = SNtlEventSobVehicleCreate(pMsg.pData)

        SetPosition( pSobCreate.vLoc )
        SetDirection( pSobCreate.vDir )

        GetSobAttr().HandleEvents( pMsg )

        GetSobProxy().HandleEvents( pMsg )

        m_pFSMLayer = NTL_NEW CNtlFSMVehicleActLayer
        m_pFSMLayer.SetActor(self)

        if pSobCreate.bOwnerAvatar:
            m_pFSMLayer.Create( SLCONTROLLER_VEHICLE )

            SetFlags( GetFlags() | SLFLAG_SERVER_SENDER )
        else:
            m_pFSMLayer.Create( SLCONTROLLER_VEHICLE_SYNC )

            pPLBike = GetSobProxy().GetPLMainEntity()
            pPLBike.SetPicking(True)

        RwV3d vResultPos, vResultDir
        Logic_GetWorldSlop( self, pSobCreate.vLoc, pSobCreate.vDir, GetSobProxy().GetPLEntityDepth() / 2., vResultPos, vResultDir )

        SetPosition( vResultPos )
        SetDirection( vResultDir )

    CNtlSobActor.HandleEvents( pMsg )

def AttachDriver(self, bAttachDriver) -> None:
    m_bAttachDriver = bAttachDriver
    if bAttachDriver:
        if m_pSobProxySystemEffect:
            return

        # hide the driver
        pAttr = GetSobAttr()
        if pAttr.GetVehicleTable().bySRPType == 0:  # avatar/player not visible when srp type is 0
            pDriver = GetNtlSobManager().GetSobObject(GetOwnerID())
            m_pSobProxySystemEffect = pDriver.GetSobProxy().AddVisualSystemEffectAlphaBlend(0.0, 100000.0, False, True)

def GetMaxRideOnHeight(self) -> "RwReal":
    return (GetSobAttr()).GetVehicleTable().wRunHeight

def SetRideOnHeight(self, fRideOnHeight) -> None:
    m_fCurRideOnHeight = fRideOnHeight

def UpdateRideOnHeight(self, fElapsed) -> None:
    pState = GetServerFullState()

    if ASPECTSTATE_VEHICLE == pState.sCharStateBase.aspectState.sAspectStateBase.byAspectStateId:
        if pState.sCharStateBase.aspectState.sAspectStateDetail.sVehicle.bIsEngineOn:
            m_fTargetRideOnHeight = (GetSobAttr()).GetVehicleTable().wRunHeight
        else:
            m_fTargetRideOnHeight = 0.

        # 상승
        if m_fTargetRideOnHeight > m_fCurRideOnHeight:
            m_fRideOnOffCurSpeed += m_fRideOnOffAccel * fElapsed
            m_fRideOnOffCurSpeed = (m_fRideOnOffCurSpeed >= m_fRideOnOffMaxSpeed ? m_fRideOnOffMaxSpeed : m_fRideOnOffCurSpeed)

            m_fCurRideOnHeight += m_fRideOnOffCurSpeed * fElapsed
            m_fCurRideOnHeight = (m_fCurRideOnHeight >= m_fTargetRideOnHeight ? m_fTargetRideOnHeight : m_fCurRideOnHeight)
        # 하강
        elif m_fTargetRideOnHeight < m_fCurRideOnHeight:
            m_fRideOnOffCurSpeed += m_fRideOnOffAccel * fElapsed
            m_fRideOnOffCurSpeed = (m_fRideOnOffCurSpeed >= m_fRideOnOffMaxSpeed ? m_fRideOnOffMaxSpeed : m_fRideOnOffCurSpeed)

            m_fCurRideOnHeight -= m_fRideOnOffCurSpeed * fElapsed
            m_fCurRideOnHeight = (m_fCurRideOnHeight <= m_fTargetRideOnHeight ? m_fTargetRideOnHeight : m_fCurRideOnHeight)
        else:
            m_fRideOnOffCurSpeed = 0.
            m_fCurRideOnHeight = m_fTargetRideOnHeight
    else:
        m_fRideOnOffCurSpeed = 0.
        m_fTargetRideOnHeight = 0.
        m_fCurRideOnHeight = 0.

def UpdateAttachDriverAndVehicle(self, fElapsed) -> None:
    if not m_bAttachDriver:
        return

    pDriver = GetNtlSobManager().GetSobObject( GetOwnerID() )

    if None == pDriver:
        return

    pPLBike = GetSobProxy().GetPLMainEntity()
    if pPLBike:
        pPLBike.Update( fElapsed )

        pFrame = pPLBike.GetBoneByName( "Bike_Dummy" )

        if pFrame:
            pMat = RwFrameGetLTM( pFrame )

            pDriver.SetDirection( pMat.at )
            pDriver.SetPosition( pMat.pos )

            (pDriver.GetSobProxy()).GetDecorationProxy().UpdatePlayerNamePosition( pMat.pos, pDriver.GetSobProxy().GetPLEntityHeight())

            pDriver.GetSobProxy().GetPLMainEntity().SetMatrix( *pMat )
