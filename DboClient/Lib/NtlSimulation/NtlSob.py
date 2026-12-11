# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSob.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSob.cpp` (280 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEntity import *  # noqa: F403 (it is fine)

# simulation
from NtlSobAttr import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobAttrFactory import *  # noqa: F403 (it is fine)
from NtlSobElapsedController import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

# CNtlSLFactory* CNtlSLFactory::m_pFactory[MAX_SLCLASS] = {NULL, };

def __init__(self):
    m_uiClassID = INVALID_SLCLASS_ID
    m_uiFlags = 0
    m_strName[0] = 0

    m_hSerialID = INVALID_SERIAL_ID
    m_hOwnerID = INVALID_SERIAL_ID
    m_hTargetID = INVALID_SERIAL_ID
    m_hVehicleID = INVALID_SERIAL_ID
    m_hLastAttackerID = INVALID_SERIAL_ID
    m_uiVisualLuaID = 0

    m_pSobParent = None
    m_pSobAttr = None
    m_pSobProxy = None

    m_fWeightElapsedTime = 1.0

    m_bEventHook = True

    CNtlMath.MathRwV3dAssign(m_vPos, 0.0, 0.0, 0.0)
    CNtlMath.MathRwV3dAssign(m_vDirection, 0.0, 0.0, 0.0)

def __del__(self):
    if m_pSobParent:
        m_pSobParent.RemoveSob(self)
        m_pSobParent = None
#
#
# CNtlSob* CNtlSob::CreateSobFactory(RwUInt32 uiClassId)
# {
# NTL_FUNCTION("CNtlSob::CreateSobFactory");
#
# CNtlSLFactory *pFactory = CNtlSLFactory::m_pFactory[uiClassId];
#
# if(pFactory)
# {
# NTL_RETURN(pFactory->CreateFactory());
# }
#
# NTL_RETURN(NULL);
# }
#
# void CNtlSob::DeleteSobFactory(CNtlSob *pSobObj)
# {
# NTL_FUNCTION("CNtlSob::DeleteSobFactory");
#
# if(pSobObj)
# {
# delete pSobObj;
# }
#
# NTL_RETURNVOID();
# }

def Create(self) -> "RwBool":
    m_pSobAttr = CNtlSobAttrFactory.CreateSobAttrFactory(m_uiClassID)
    if m_pSobAttr:
        m_pSobAttr.SetClassID(m_uiClassID)

    return True

def PostCreate(self) -> None:
    if GetFlags() & SLFLAG_LUA_INTERLOCKING:
        LuaExec_SobCreate(self)

def Destroy(self) -> None:
    if GetFlags() & SLFLAG_LUA_INTERLOCKING:
        LuaExec_SobDestroy(self)

    if INVALID_SERIAL_ID != m_hVehicleID:
        if GetNtlSobManager().GetSobObject( m_hVehicleID ):
            CNtlSLEventGenerator.SobDelete( m_hVehicleID )
        m_hVehicleID = INVALID_SERIAL_ID

    if m_pSobAttr:
        CNtlSobAttrFactory.DeleteSobAttrFactory(m_pSobAttr)
        m_pSobAttr = None

    if m_pSobProxy:
        m_pSobProxy.Destroy()

        NTL_DELETE( m_pSobProxy )

def ServerChangeOut(self) -> None:
    m_hOwnerID = INVALID_SERIAL_ID
    m_hTargetID = INVALID_SERIAL_ID

def ServerChangeIn(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    if m_pSobProxy:
        m_pSobProxy.Update(fElapsed)

def SetPosition(self, pPos) -> None:
    RwV3dAssignMacro(m_vPos, pPos)

    if m_pSobProxy:
        m_pSobProxy.SetPosition(pPos)

def SetDirection(self, pDir) -> None:
    if fabs(pDir.x) <= 0.01 and fabs(pDir.y) <= 0.01 and fabs(pDir.z) <= 0.01:
        return

    RwV3dNormalize(m_vDirection, pDir)

    if m_pSobProxy:
        m_pSobProxy.SetDirection(m_vDirection)

def SetAngleY(self, fAngle) -> None:
    if m_pSobProxy:
        m_pSobProxy.SetAngleY(fAngle)

def SetDeltaAngleY(self, fAngle) -> None:
    if m_pSobProxy:
        m_pSobProxy.SetDeltaAngleY(fAngle)

def SetAngleX(self, fAngle) -> None:
    if m_pSobProxy:
        m_pSobProxy.SetAngleX(fAngle)

def SetDeltaAngleX(self, fAngle) -> None:
    if m_pSobProxy:
        m_pSobProxy.SetDeltaAngleX(fAngle)

def SetWeightElapsedTime(self, fWeightValue) -> None:
    m_fWeightElapsedTime = fWeightValue

def SetEventHook(self, bEventHook) -> None:
    m_bEventHook = bEventHook

def EnableInput(self, bEnable) -> None:
    if bEnable:
        m_uiFlags = m_uiFlags & ~SLFLAG_NOT_INPUT
    else:
        m_uiFlags = m_uiFlags | SLFLAG_NOT_INPUT

def EnableVisible(self, bEnable) -> None:
    if IsVisible():
        if not bEnable:
            CNtlSLEventGenerator.SobShowNfy(GetSerialID(), False)
    else:
        if bEnable:
            CNtlSLEventGenerator.SobShowNfy(GetSerialID(), True)


    if bEnable:
        m_uiFlags = m_uiFlags & ~SLFLAG_NOT_VISIBLE
    else:
        m_uiFlags = m_uiFlags | SLFLAG_NOT_VISIBLE

    if m_pSobProxy:
        m_pSobProxy.EnableVisible(bEnable)

def EnableWeightElapsedTime(self, bEnable) -> None:
    if bEnable:
        m_uiFlags = m_uiFlags | SLFLAG_WEIGHT_ELAPSED_TIME
    else:
        m_uiFlags = m_uiFlags & ~SLFLAG_WEIGHT_ELAPSED_TIME


def IsInput(self) -> "RwBool":
    if m_uiFlags & SLFLAG_NOT_INPUT:
        return False

    return True

def IsVisible(self) -> "RwBool":
    if m_uiFlags & SLFLAG_NOT_VISIBLE:
        return False

    return True

def IsWeightElapsedTime(self) -> "RwBool":
    if m_uiFlags & SLFLAG_WEIGHT_ELAPSED_TIME:
        return True

    return False

def Dump(self, dump) -> None:
    dump << "simulation class id : " << m_uiClassID << "\n"
    dump.Dump()
    if strlen(m_strName) > 0:
        dump << "simulation class name : " << m_strName << "\n"
        dump.Dump()
    dump << "simulation serial id : " << m_hSerialID << "\n"
    dump.Dump()
