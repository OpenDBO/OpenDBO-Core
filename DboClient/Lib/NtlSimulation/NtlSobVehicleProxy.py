# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobVehicleProxy.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobVehicleProxy.cpp` (274 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobVehicleProxy import *  # noqa: F403 (it is fine)

# shared
from TableContainer import *  # noqa: F403 (it is fine)
from VehicleTable import *  # noqa: F403 (it is fine)

# presentation
from NtlDefaultItemData import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        m_pPLVehicle = None

def __del__(self):
    DeleteVehicleEntity( m_pPLVehicle )

def Create(self, uiCompType) -> "RwBool":
    CNtlSobProxy.Create( uiCompType )

    return True

def Destroy(self) -> None:
    CNtlSobProxy.Destroy()

def Update(self, fElapsed) -> None:
    CNtlSobProxy.Update( fElapsed )

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pSobCreate = SNtlEventSobVehicleCreate(pMsg.pData)

        m_pPLVehicle = CreateVehicleEntity( pSobCreate.vLoc, pSobCreate.vDir, pSobCreate.uiVehicleTblIdx, pSobCreate.bForChild )

def SetPosition(self, pPos) -> None:
    if m_pPLVehicle:
        m_pPLVehicle.SetPosition( pPos )

def SetDirection(self, pDir) -> None:
    if m_pPLVehicle:
        RwReal fXAngle, fYAngle
        CNtlMath.LineToAngleXY( pDir, fXAngle, fYAngle )
        m_pPLVehicle.SetAngleX( fXAngle )
        m_pPLVehicle.SetAngleY( fYAngle )

def GetDirection(self) -> "RwV3d":
    if m_pPLVehicle:
        return m_pPLVehicle.GetDirection()
    else:
        return CNtlSobProxy.GetDirection()

def SetAngleY(self, fAngle) -> None:
    if m_pPLVehicle:
        m_pPLVehicle.SetRotate( 0.0, fAngle, 0.0 )

def SetBaseAnimation(self, uiAnimKey, bLoop=True*/, fStartTime=0.0*/) -> None:
    if m_pPLVehicle:
        m_pPLVehicle.SetBaseAnimation( uiAnimKey, fStartTime, bLoop )

def IsExistBaseAnimation(self, uiAnimKey) -> "RwBool":
    if None == m_pPLVehicle:
        return False

    return m_pPLVehicle.IsExistAnim(uiAnimKey)

def GetBaseAnimationKey(self) -> "RwUInt32":
    if None == m_pPLVehicle:
        return False

    return m_pPLVehicle.GetCurBaseAnimKey()

def IsBaseAnimationEnd(self) -> "RwBool":
    if None == m_pPLVehicle:
        return False

    return m_pPLVehicle.GetBaseCurrentAnimEnd()

def SetAnimSpeed(self, fAniSpeed) -> None:
    if None == m_pPLVehicle:
        return

    m_pPLVehicle.SetAnimSpeed( fAniSpeed )

def GetAnimSpeed(self) -> "RwReal":
    if None == m_pPLVehicle:
        return 1.

    return m_pPLVehicle.GetAnimSpeed()

def GetPLEntityHeight(self) -> "RwReal":
    return m_pPLVehicle.GetHeight()

def GetPLEntityWidth(self) -> "RwReal":
    return m_pPLVehicle.GetWidth()

def GetPLEntityDepth(self) -> "RwReal":
    return m_pPLVehicle.GetDepth()

def GetPLEntityBaseScale(self) -> "RwReal":
    return m_pPLVehicle.GetBaseScale()

def GetScale(self) -> "RwReal":
    return m_pPLVehicle.GetScale()

def EnableVisible(self, bEnable) -> None:
    if m_pPLVehicle:
        m_pPLVehicle.SetVisible( bEnable )

def CreateVehicleEntity(self, vLoc, vDir, uiVehicleTblIdx, bForChild) -> "CNtlPLCharacter":
    pPLVehicle = None

    pVehicleTbl = API_GetTableContainer().GetVehicleTable().FindData( uiVehicleTblIdx )
    if None == pVehicleTbl:
        return pPLVehicle

    bPcFlag = False
    byRace = RACE_HUMAN
    byClass = PC_CLASS_HUMAN_FIGHTER
    byGender = GENDER_MALE
    byHair = DEF_ITEM_START
    byFace = DEF_ITEM_START
    byHairColor = DEF_ITEM_START
    bySkinColor = DEF_ITEM_START

    sParam: "SPLCharacterCreateParam" = None

    sParam.pPos = vLoc
    sParam.uiSerialId = m_pSobObj.GetSerialID()

    sParam.bPcFlag = bPcFlag
    sParam.uiRace = byRace
    sParam.uiClass = byClass
    sParam.uiGender = byGender
    sParam.uiHeadType = byHair
    sParam.uiFaceType = byFace
    sParam.uiHeadColorType = byHairColor
    sParam.uiSkinColorType = bySkinColor
    sParam.bNotShadingFlag = False

    szVehicleModelName = [None] * 1024  # was char[1024]

    if pVehicleTbl.bySRPType:
        if bForChild:
            sprintf_s(szVehicleModelName, 1024, "%s_CH_SRP%d", pVehicleTbl.szModelName, pVehicleTbl.bySRPType)
        else:
            sprintf_s(szVehicleModelName, 1024, "%s_SRP%d", pVehicleTbl.szModelName, pVehicleTbl.bySRPType)
    else:
        sprintf_s(szVehicleModelName, 1024, "%s", pVehicleTbl.szModelName)

    # lleo52 추후 수정 필요
    nStrLen = strlen( szVehicleModelName )
    for i in range(0, nStrLen):
        if .isalpha( szVehicleModelName[i] ) and .islower( szVehicleModelName[i] ):
            szVehicleModelName[i] = (char).toupper( szVehicleModelName[i] )

    pPLVehicle = (GetSceneManager().CreateEntity( PLENTITY_CHARACTER, szVehicleModelName, sParam ))

    NTL_ASSERT( pPLVehicle, "Creating the PLEntity of a vehicle is failed  : " << pVehicleTbl.szModelName )

    pPLVehicle.SetSerialID( m_pSobObj.GetSerialID() )

    pPLVehicle.SetDirection( vDir )

    pPLVehicle.SetWeightElapsedTime( 0. )

    pPLVehicle.SetFlags( NTL_PLEFLAG_WEIGHT_ELAPSED_TIME )

    return pPLVehicle

def DeleteVehicleEntity(self, pPLVehicle) -> None:
    if pPLVehicle:
        GetSceneManager().DeleteEntity( pPLVehicle )
        pPLVehicle = None
