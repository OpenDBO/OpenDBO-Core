# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLLuaGlueStuff.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLLuaGlueStuff.cpp` (224 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLLuaGlueStuff import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEntity import *  # noqa: F403 (it is fine)

# simulation
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlBehaviorBase import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)


CNtlLuaGlueStack* CNtlLuaGlueStack.m_pInstance = None

g_LuaGlueStack: "CNtlLuaGlueStack" = None

def __init__(self):
    NTL_ASSERT(m_pInstance == None, "CNtlLuaGlueStack class created multiple instance")
    m_pInstance = self

    Reset()

def __del__(self):
    m_pInstance = None

def GetInstance(self) -> "CNtlLuaGlueStack":
    return m_pInstance


def ResetTransform(self) -> None:
    m_TM.byTransMask = 0
    CNtlMath.MathRwV3dAssign(m_TM.vPos, 0.0, 0.0, 0.0)
    CNtlMath.MathRwV3dAssign(m_TM.vDir, 1.0, 0.0, 0.0)
    CNtlMath.MathRwV3dAssign(m_TM.vAddAxisValue, 0.0, 0.0, 0.0)
    CNtlMath.MathRwV3dAssign(m_TM.vScale, 1.0, 1.0, 1.0)

def Reset(self) -> None:
    m_pActor = None
    m_pPLEntity = None
    m_eEditType = LUA_STACK_EDIT_ACTOR
    m_sActiveObj.eType = LUA_STACK_ACTIVEOBJ_NONE
    m_sActiveObj.uObj.pObj = None
    m_sHit.Reset()

    ResetTransform()

def BeginTransform(self) -> None:
    ResetTransform()

def EndTransform(self) -> None:
    # 방향 최종 결정.
    RwV3d vRight, vUp
    RwV3dCrossProduct(vRight, m_TM.vDir, CNtlPLGlobal.m_vYAxisV3)
    RwV3dCrossProduct(vUp, m_TM.vDir, vRight)

    vAddDir: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vAddDir, 0.0, 0.0, 0.0)
    CNtlMath.MathRwV3dAddMul(vAddDir, vRight, m_TM.vAddAxisValue.x)
    CNtlMath.MathRwV3dAddMul(vAddDir, vUp, m_TM.vAddAxisValue.y)
    CNtlMath.MathRwV3dAddMul(vAddDir, m_TM.vDir, m_TM.vAddAxisValue.z)
    RwV3dAdd(m_TM.vDir, m_TM.vDir, vAddDir)
    RwV3dNormalize(m_TM.vDir, m_TM.vDir)

    if m_eEditType == LUA_STACK_EDIT_ACTOR:
        if m_pActor == None:
            NtlLogFilePrint("edit actor not setting!!! used CNtlLuaGlueStack::EndTransform function")
            return

        if m_pActor.GetFlags() & SLFLAG_LUA_TRANSFORM_ENABLE:
            if m_TM.byTransMask & LUA_STACK_ACTIVETRANS_POS:
                m_pActor.SetPosition(m_TM.vPos)
            if m_TM.byTransMask & LUA_STACK_ACTIVETRANS_DIR:
                m_pActor.SetDirection(m_TM.vDir)
    else:
        if m_pPLEntity == None:
            NtlLogFilePrint("edit presentation object not setting!!! used CNtlLuaGlueStack::EndTransform function")
        else:
            mat: "RwMatrix" = None
            RwMatrixSetIdentity(mat)

            vPos = m_TM.vPos
            if not (m_TM.byTransMask & LUA_STACK_ACTIVETRANS_POS):
                if m_pActor:
                    vPos = m_pActor.GetPosition()

            vDir = m_TM.vDir
            if not (m_TM.byTransMask & LUA_STACK_ACTIVETRANS_DIR):
                if m_pActor:
                    vDir = m_pActor.GetDirection()

            RwV3dCrossProduct(vRight, vDir, CNtlPLGlobal.m_vYAxisV3)
            RwV3dCrossProduct(vUp, vDir, vRight)

            RwV3dAssignMacro(mat.up, vUp)
            RwV3dAssignMacro(mat.right, vRight)
            RwV3dAssignMacro(mat.at, vDir)

            if (m_TM.byTransMask & LUA_STACK_ACTIVETRANS_SCALE):
                RwMatrixScale(mat, m_TM.vScale, rwCOMBINEPOSTCONCAT)

            RwMatrixTranslate(mat, vPos, rwCOMBINEPOSTCONCAT)
            m_pPLEntity.SetMatrix(mat)

def SetPosition(self, fPosX, fPosY, fPosZ) -> None:
    m_TM.byTransMask |= LUA_STACK_ACTIVETRANS_POS
    CNtlMath.MathRwV3dAssign(m_TM.vPos, fPosX, fPosY, fPosZ)

def AddPosition(self, fPosX, fPosY, fPosZ) -> None:
    m_TM.byTransMask |= LUA_STACK_ACTIVETRANS_POS

    m_TM.vPos.x += fPosX
    m_TM.vPos.y += fPosY
    m_TM.vPos.z += fPosZ

def SetScale(self, fScaleX, fScaleY, fScaleZ) -> None:
    m_TM.byTransMask |= LUA_STACK_ACTIVETRANS_SCALE
    CNtlMath.MathRwV3dAssign(m_TM.vScale, fScaleX, fScaleY, fScaleZ)

def SetDirection(self, fDirX, fDirY, fDirZ) -> None:
    m_TM.byTransMask |= LUA_STACK_ACTIVETRANS_DIR
    CNtlMath.MathRwV3dAssign(m_TM.vDir, fDirX, fDirY, fDirZ)

def AddDirectionAxisX(self, fMinValue, fMaxValue) -> None:
    m_TM.byTransMask |= LUA_STACK_ACTIVETRANS_DIR
    m_TM.vAddAxisValue.x = NtlRandomNumber(fMinValue, fMaxValue)

def AddDirectionAxisY(self, fMinValue, fMaxValue) -> None:
    m_TM.byTransMask |= LUA_STACK_ACTIVETRANS_DIR
    m_TM.vAddAxisValue.y = NtlRandomNumber(fMinValue, fMaxValue)

def AddDirectionAxisZ(self, fMinValue, fMaxValue) -> None:
    m_TM.byTransMask |= LUA_STACK_ACTIVETRANS_DIR
    m_TM.vAddAxisValue.z = NtlRandomNumber(fMinValue, fMaxValue)

def SetActiveObj(self, eType, pObj) -> None:
    m_sActiveObj.eType = eType
    m_sActiveObj.uObj.pObj = void(pObj)

def AddActivePLEntity(self, pPLEntity) -> "RwBool":
    if m_sActiveObj.uObj.pObj == None:
        return False

    if m_sActiveObj.eType == LUA_STACK_ACTIVEOBJ_SOB:
        pSobProxy = m_sActiveObj.uObj.pSobObj.GetSobProxy()
        if pSobProxy:
            pSobProxy.AddPLChildEntity(CNtlPLEntity(pPLEntity))

        return True
    elif m_sActiveObj.eType == LUA_STACK_ACTIVEOBJ_STATE:
        m_sActiveObj.uObj.pState.AddPLEntity(CNtlPLEntity(pPLEntity))
        return True
    elif m_sActiveObj.eType == LUA_STACK_ACTIVEOBJ_BEHAVIOR:
        m_sActiveObj.uObj.pBehavior.AddPLEntity(CNtlPLEntity(pPLEntity))
        return True

    return False


def SetHit(self, pHit) -> None:
    memcpy(m_sHit, pHit, len(SHitStuff))
