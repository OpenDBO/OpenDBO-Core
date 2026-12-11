# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorProj.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorProj.cpp` (1077 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlBehaviorProj import *  # noqa: F403 (it is fine)

#core
from NtlMath import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobProjectile import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobElapsedController import *  # noqa: F403 (it is fine)
from NtlSlLogic import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

# hisshidan
HISSHIDAN_INC_SPEED = 13.0
HISSHIDAN_DEFAULT_SPEED = 50.0

# hellzone
HELLZONE_INC_SPEED = 13.0
HELLZONE_DEFAULT_SPEED = 50.0

# drain
STEAL_INC_SPEED = 2.0
STEAL_DEFAULT_SPEED = 0.5

# Magare
MAGARE_RADIUS = 3.0
MAGARE_SPEED = 4.0

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetBehaviorId(NTL_BEID_PROJ_BALL)
        SetBehaviorName(NTL_BENAME_PROJ_BALL)

        m_fTargetHeight = 1.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    uiTargetSerialId = m_pActor.GetTargetID()
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if pTargetActor:
        pSobProxy = pTargetActor.GetSobProxy()
        m_fTargetHeight = pSobProxy.GetPLEntityHeight()

def Update(self, fElapsed) -> None:
    pSobProj = CNtlSobProjectile(m_pActor)
    uiTargetSerialId = pSobProj.GetTargetID()

    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if pTargetActor == None:
        Finish()
        return

    vPos = pSobProj.GetPosition()
    fSpeed = pSobProj.GetSpeed()

    vDestPos = pTargetActor.GetPosition()
    fTargetHeightRate = pSobProj.GetHitTargetHeight()
    vDestPos.y += m_fTargetHeight * fTargetHeightRate

    vDir = vDestPos - vPos
    RwV3dNormalize(vDir, vDir)

    vCurrDir = pSobProj.GetDirection() + vDir * fElapsed
    RwV3dNormalize(vCurrDir, vCurrDir)

    # 현재 남은 거리를 구한다.
    vDelta = vCurrDir * fSpeed * fElapsed
    vNextPos = vPos + vDelta
    fDist = CNtlMath.GetLength(vPos, vDestPos)

    plane: "CNtlPlane" = None
    vDir = vCurrDir
    RwV3dNormalize(vDir, vDir)
    plane.PlaneFromPointNormal(vDestPos, vDir)
    fDot = plane.DotProduct(vNextPos)

    # delta time 동안 이동 거리를 구한다.
    if fDot >= 0.0:
        pSobProj.SetPosition(vDestPos)
        Finish()
        return

    pSobProj.SetPosition(vNextPos)
    pSobProj.SetDirection(vCurrDir)

#////////////////////////////////////////////////////////////////////////
def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetBehaviorId(NTL_BEID_PROJ_MAGARE)
        SetBehaviorName(NTL_BENAME_PROJ_MAGARE)

        m_eStatus = MAGARE_GO
        m_fTotalAngle = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Enter(self) -> None:
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> None:
    pSobProj = CNtlSobProjectile(m_pActor)
    uiTargetSerialId = pSobProj.GetTargetID()

    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if pTargetActor == None:
        Finish()
        return

    vPos = pSobProj.GetPosition()
    fSpeed = pSobProj.GetSpeed()

    vDestPos = pTargetActor.GetPosition()
    fTargetHeight = pTargetActor.GetSobProxy().GetPLEntityHeight()
    fTargetHeightRate = pSobProj.GetHitTargetHeight()
    vDestPos.y += fTargetHeight * fTargetHeightRate

    vDir = vDestPos - vPos
    RwV3dNormalize(vDir, vDir)

    vCurrDir = pSobProj.GetDirection() + vDir * fElapsed
    RwV3dNormalize(vCurrDir, vCurrDir)

    # 현재 남은 거리를 구한다.
    vDelta = vCurrDir * fSpeed * fElapsed
    vNextPos = vPos + vDelta
    fDist = CNtlMath.GetLength(vPos, vDestPos)

    # 뒤로 돌아가는 테스트용
    if m_eStatus == MAGARE_GO:
        if fDist <= fTargetHeight * MAGARE_RADIUS:
            m_eStatus = MAGARE_MAGARE
    elif m_eStatus == MAGARE_MAGARE:
        fAngle = 180.0 * fElapsed * MAGARE_SPEED
        fAngle = min(fAngle, 180.0)
        m_fTotalAngle += fAngle
        matProj: "RwMatrix" = None
        RwMatrixSetIdentity(matProj)
        vInvDir = -vDir
        vInvDir.y = 0.0
        RwV3dNormalize(vInvDir, vInvDir)
        CNtlMath.MathRwMatrixAssign(matProj, ZeroAxis, vInvDir)
        RwMatrixRotate(matProj, YAxis, fAngle, rwCOMBINEPOSTCONCAT)
        vTansform: "RwV3d" = None
        RwV3dTransformVector(vTansform, ZAxis, matProj)
        vNextPos = vDestPos + (vTansform * fDist)
        vNextPos.y += (vDestPos.y - vPos.y) * fElapsed * MAGARE_SPEED

        if m_fTotalAngle >= 180.0:
            pSobProj.SetPosition(vNextPos)
            Finish()
            return

    pSobProj.SetPosition(vNextPos)
    pSobProj.SetDirection(vCurrDir)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetBehaviorId(NTL_BEID_PROJ_BEAM)
        SetBehaviorName(NTL_BENAME_PROJ_BEAM)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    pSobProj = CNtlSobProjectile(m_pActor)
    vPos = pSobProj.GetPosition()
    vDestPos = pSobProj.GetDestPosition()
    fSpeed = pSobProj.GetSpeed()

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, vDestPos, vPos)

    # 현재 남은 거리를 구한다.
    fCurrSqaredLen = CNtlMath.MathRwV3dSquaredLength(vDir)

    vDelta: "RwV3d" = None
    RwV3dNormalize(vDir, vDir)
    CNtlMath.MathRwV3dAssign(vDelta, vDir.x*fElapsed*fSpeed, vDir.y*fElapsed*fSpeed, vDir.z*fElapsed*fSpeed)

    # delta time 동안 이동 거리를 구한다.
    if fCurrSqaredLen < CNtlMath.MathRwV3dSquaredLength(vDelta):
        m_pActor.SetPosition(vDestPos)
        Finish()

        # Lua를 연동한다.
        return

    RwV3dAdd(vPos, vPos, vDelta)
    m_pActor.SetPosition(vPos)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetBehaviorId(NTL_BEID_PROJ_HISSHIDAN)
        SetBehaviorName(NTL_BENAME_PROJ_HISSHIDAN)

        m_fTargetHeight = 0.0
        m_bAngleUse = False
        m_fAngleX = 0.0
        m_fAngleY = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def SetAngle(self, fAngleX, fAngleY) -> None:
    m_bAngleUse = True
    m_fAngleX = fAngleX
    m_fAngleY = fAngleY

def Enter(self) -> None:
    uiTargetSerialId = m_pActor.GetTargetID()
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if pTargetActor:
        pSobProxy = pTargetActor.GetSobProxy()
        m_fTargetHeight = pSobProxy.GetPLEntityHeight()

    # hissidan projectile 방향 노이즈.
    pSobProj = CNtlSobProjectile(m_pActor)

    if not m_bAngleUse:
        bLeftHand = pSobProj.GetLeftHand()
        vDir = pSobProj.GetDirection()

        RwV3d vRight, vUp
        RwV3dCrossProduct(vRight, vDir, CNtlPLGlobal.m_vYAxisV3)
        RwV3dNormalize(vRight, vRight)
        RwV3dCrossProduct(vUp, vDir, vRight)
        RwV3dNormalize(vUp, vUp)
        RwV3dScale(vUp, vUp, -1.0)

        fRandValue = NtlRandomNumber(0.3, 0.7)

        # 오른쪽, 왼쪽 보정.
        if bLeftHand:
            vDir.x -= vRight.x*fRandValue
            vDir.y -= vRight.y*fRandValue
            vDir.z -= vRight.z*fRandValue
        else:
            vDir.x += vRight.x*fRandValue
            vDir.y += vRight.y*fRandValue
            vDir.z += vRight.z*fRandValue

        fRandValue = NtlRandomNumber(-0.2, 0.5)

        vDir.x += vUp.x*fRandValue
        vDir.y += vUp.y*fRandValue
        vDir.z += vUp.z*fRandValue

        #vDir = pSobProj->GetDirection();

        RwV3dNormalize(vDir, vDir)
        pSobProj.SetDirection(vDir)
    else:
        vDir = m_pActor.GetDirection()

        RwReal fAxisAngleX, fAxisAngleY, fAngleX, fAngleY
        CNtlMath.LineToAngleXY(vDir, fAxisAngleX, fAxisAngleY)

        fAngleX = fAxisAngleX + m_fAngleX
        fAngleY = fAxisAngleY + m_fAngleY

        matRot: "RwMatrix" = None
        RwMatrixRotate(matRot, CNtlPLGlobal.m_vXAxisV3, fAngleX, rwCOMBINEREPLACE)
        RwMatrixRotate(matRot, CNtlPLGlobal.m_vYAxisV3, fAngleY, rwCOMBINEPOSTCONCAT)

        pSobProj.SetDirection(matRot.at)

def Update(self, fElapsed) -> None:
    pSobProj = CNtlSobProjectile(m_pActor)
    uiTargetSerialId = pSobProj.GetTargetID()
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if pTargetActor == None:
        Finish()
        return

    vPos = m_pActor.GetPosition()
    fSpeed = pSobProj.GetSpeed()

    vDestPos = pTargetActor.GetPosition()
    fTargetHeightRate = pSobProj.GetHitTargetHeight()
    vDestPos.y += m_fTargetHeight * fTargetHeightRate

    vDir = vDestPos - vPos
    RwV3dNormalize(vDir, vDir)


    vCurrDir = m_pActor.GetDirection()
    fIncSpeed = HISSHIDAN_INC_SPEED * fSpeed / HISSHIDAN_DEFAULT_SPEED
    vCurrDir += vDir * fElapsed * fIncSpeed
    RwV3dNormalize(vCurrDir, vCurrDir)

    # 현재 남은 거리를 구한다.
    vNextPos = vPos + (vCurrDir * fElapsed * fSpeed)

    plane: "CNtlPlane" = None
    RwV3dAssignMacro(vDir, vCurrDir)
    RwV3dNormalize(vDir, vDir)
    plane.PlaneFromPointNormal(vDestPos, vDir)
    fDot = plane.DotProduct(vNextPos)

    # delta time 동안 이동 거리를 구한다.
    if fDot >= 0.0:
        vDestPos.y += NtlRandomNumber(-1.0, 1.0)
        m_pActor.SetPosition(vDestPos)
        Finish()
        return

    fSpeed += fSpeed*fElapsed
    pSobProj.SetSpeed(fSpeed)
    m_pActor.SetPosition(vNextPos)
    m_pActor.SetDirection(vCurrDir)

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_pActor = None
    m_fTargetHeight = 1.0
    m_pEffect = None
    m_fIncSpeed = HISSHIDAN_INC_SPEED
    m_bExplosion = False
    m_bFinish = False

def __del__(self):
    if m_pEffect:
        GetSceneManager().DeleteEntity(m_pEffect)
        m_pEffect = None

def Enter(self, pActor, vPos, vCurrDir, pEffName, bExplosion) -> None:
    m_pActor = pActor

    pSobProj = CNtlSobProjectile(m_pActor)
    m_fSpeed = pSobProj.GetSpeed()

    uiTargetSerialId = m_pActor.GetTargetID()
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if not pTargetActor:
        return

    pSobProxy = pTargetActor.GetSobProxy()
    m_fTargetHeight = pSobProxy.GetPLEntityHeight()

    vSub: "RwV3d" = None
    vDestPos = pTargetActor.GetPosition()
    RwV3dSubMacro(vSub, vDestPos, vPos)
    fDist = RwV3dLength(vSub)
    fWeightValue = fDist / 20.0
    if fWeightValue > 1.0:
        fWeightValue = 1.0
    else:
        fWeightValue = 1.0 + (1.0 - fWeightValue)

    m_fIncSpeed = m_fIncSpeed * fWeightValue

    RwV3dAssignMacro(m_vPos, vPos)
    RwV3dAssignMacro(m_vCurrDir, vCurrDir)

    m_pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pEffName)
    if m_pEffect == None:
        return

    mat: "RwMatrix" = None
    CNtlMath.MathRwMatrixAssign(mat, m_vPos, m_vCurrDir)
    m_pEffect.SetMatrix(mat)

    if m_pEffect.IsAutoDelete():
        m_pEffect = None
        return

    m_pEffect.SetSerialID(m_pActor.GetSerialID())
    fLifeTime: "RwReal" = None
    if GetNtlSobElapsedControlManager().GetControlFactor(CNtlSob( m_pActor ), fLifeTime, fWeightValue):
        m_pEffect.CreateWeightElapsedController(fLifeTime, fWeightValue)

def Exit(self) -> None:
    if m_bFinish:
        return

    m_bFinish = True

    pSobProj = CNtlSobProjectile(m_pActor)
    uiTargetSerialId = pSobProj.GetTargetID()
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if pTargetActor == None:
        return

    vDestPos = pTargetActor.GetPosition()
    fTargetHeightRate = pSobProj.GetHitTargetHeight()
    vDestPos.y += m_fTargetHeight * fTargetHeightRate

    vDestPos.y += NtlRandomNumber(-1.0, 1.0)
    RwV3dAssignMacro(m_vPos, vDestPos)

    UpdateVisual()

def UpdateVisual(self) -> None:
    if m_pEffect:
        CNtlMath.MathRwMatrixAssign(m_matTrans, m_vPos, m_vCurrDir)
        m_pEffect.SetMatrix(m_matTrans)

def Update(self, fElapsed) -> None:
    if m_bFinish:
        return

    pSobProj = CNtlSobProjectile(m_pActor)
    uiTargetSerialId = pSobProj.GetTargetID()
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if pTargetActor == None:
        m_bFinish = True
        return

    fSpeed = m_fSpeed

    vDestPos = pTargetActor.GetPosition()
    fTargetHeightRate = pSobProj.GetHitTargetHeight()
    vDestPos.y += m_fTargetHeight * fTargetHeightRate

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, vDestPos, m_vPos)

    # 현재 남은 거리를 구한다.
    RwV3dNormalize(vDir, vDir)

    fIncSpeed = m_fIncSpeed*fSpeed/HISSHIDAN_DEFAULT_SPEED

    m_vCurrDir.x += vDir.x*fElapsed*fIncSpeed
    m_vCurrDir.y += vDir.y*fElapsed*fIncSpeed
    m_vCurrDir.z += vDir.z*fElapsed*fIncSpeed

    RwV3dNormalize(m_vCurrDir, m_vCurrDir)

    # 현재 남은 거리를 구한다.
    vDelta: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vDelta, m_vCurrDir.x*fElapsed*fSpeed, m_vCurrDir.y*fElapsed*fSpeed, m_vCurrDir.z*fElapsed*fSpeed)

    vNextPos: "RwV3d" = None
    RwV3dAdd(vNextPos, m_vPos, vDelta)

    plane: "CNtlPlane" = None
    RwV3dAssignMacro(vDir, m_vCurrDir)
    RwV3dNormalize(vDir, vDir)
    plane.PlaneFromPointNormal(vDestPos, vDir)
    fDot = plane.DotProduct(vNextPos)

    # delta time 동안 이동 거리를 구한다.
    if fDot >= 0.0:
        vDestPos.y += NtlRandomNumber(-1.0, 1.0)
        RwV3dAssignMacro(m_vPos, vDestPos)
        UpdateVisual()
        m_bFinish = True
        return

    m_fSpeed += m_fSpeed*fElapsed
    RwV3dAssignMacro(m_vPos, vNextPos)

    UpdateVisual()


def IsFinish(self) -> "RwBool":
    return m_bFinish




def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_bExplosion = False

def __del__(self):
    pPiece: "CHisshidanPiece" = None

    it: "ListPiece.iterator" = None

    for it in range(m_listPiece.begin(), m_listPiece.end()):
        pPiece = (*it)
        NTL_DELETE(pPiece)

    m_listPiece.clear()

def SetPieceStuff(self, listPieceStuff) -> None:
    it: "list.iterator" = None
    for it in range(listPieceStuff.begin(), listPieceStuff.end()):
        m_listPieceStuff.push_back( (*it) )


def Enter(self) -> None:
    if m_listPieceStuff.size() == 0:
        return

    iExplosionIdx = m_listPieceStuff.size() / 2

    vDir = m_pActor.GetDirection()

    RwReal fAxisAngleX, fAxisAngleY, fAngleX, fAngleY
    CNtlMath.LineToAngleXY(vDir, fAxisAngleX, fAxisAngleY)

    iIdx = 0
    bExplosion: "RwBool" = None
    vCurrDir: "RwV3d" = None
    matRot: "RwMatrix" = None

    it: "ListPieceStuff.iterator" = None

    for it in range(m_listPieceStuff.begin(), m_listPieceStuff.end()):
        pPiece = NTL_NEW CHisshidanPiece
        RwV3dAssignMacro(vCurrDir, vDir)

        fAngleX = fAxisAngleX + (*it).fAngleX
        fAngleY = fAxisAngleY + (*it).fAngleY

        RwMatrixRotate(matRot, CNtlPLGlobal.m_vXAxisV3, fAngleX, rwCOMBINEREPLACE)
        RwMatrixRotate(matRot, CNtlPLGlobal.m_vYAxisV3, fAngleY, rwCOMBINEPOSTCONCAT)

        if iIdx == iExplosionIdx:
            bExplosion = True
        else:
            bExplosion = False

        iIdx += 1

        pPiece.Enter(m_pActor, m_pActor.GetPosition(), matRot.at, (*it).pEffName, bExplosion)

        m_listPiece.push_back(pPiece)

def Update(self, fElapsed) -> None:
    if m_listPiece.size() == 0:
        Finish()
        return

    pPiece: "CHisshidanPiece" = None
    it: "ListPiece.iterator" = None

    while True:  # was: for(it = m_listPiece.begin(); it != m_listPiece.end();)  TODO(snake): figure out what this loop does
        pPiece = (*it)
        pPiece.Update(fElapsed)

        if pPiece.IsFinish():
            if pPiece.m_bExplosion:
                m_bExplosion = True

            NTL_DELETE(pPiece)

            it = m_listPiece.erase(it)
        else:
            it += 1

    if m_listPiece.size() == 0:
        Finish()


def IsExplosion(self) -> "RwBool":
    return m_bExplosion

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetBehaviorId(NTL_BEID_PROJ_HELLZONE_GRENADE)
        SetBehaviorName(NTL_BENAME_PROJ_HELLZONE_GRENADE)

        m_fTargetHeight = 1.0
        m_fDelayTime = 1.0
        m_fCurrTime = 0.0
        m_fSeqTime = 0.0
        CNtlMath.MathRwV3dAssign(m_vCreateOffset, 0.0, 0.0, 0.0)
        m_byHelljoneState = PROJ_HELLJONE_WAIT
        m_pSeq = None

def __del__(self):
    pTempSeq: "CNtlTimeSequence" = None
    pSeq = m_pSeq
    while pSeq:
        pTempSeq = pSeq.GetNext()

        NTL_DELETE( pSeq )

        pSeq = pTempSeq

def Enter(self) -> None:
    uiTargetSerialId = m_pActor.GetTargetID()
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if pTargetActor == None:
        Finish()
        return

    pSobProxy = pTargetActor.GetSobProxy()
    m_fTargetHeight = pSobProxy.GetPLEntityHeight()

    # hellzone init position setting
    pSobProj = CNtlSobProjectile(m_pActor)

    vTarPos = pTargetActor.GetPosition()
    RwV3dAdd(m_fBasePos, vTarPos, m_vCreateOffset)
    pSobProj.SetPosition(m_fBasePos)

    vDir: "RwV3d" = None
    fTargetHeightRate = pSobProj.GetHitTargetHeight()
    vTarPos.y += m_fTargetHeight * fTargetHeightRate
    RwV3dSubMacro(vDir, vTarPos, m_fBasePos)
    RwV3dNormalize(vDir, vDir)
    pSobProj.SetDirection(vDir)

    KNOCKDOWN_FALLUP_SEQ_CNT = 12

    arrTime = [ 0.083, 0.168, 0.25, 0.333, 0.417, 0.5, 0.583, 0.667, 0.75, 0.833, 0.917, 1.0 ]
    arrDistX = [ 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 ]
    arrDistY = [ 0.150, 0.250, 0.300, 0.250, 0.150, 0.000, -0.15, -0.25, -0.30, -0.25, -0.15, 0.000 ]

    pSeq = None
    pTempSeq = None

    for i in range(0, KNOCKDOWN_FALLUP_SEQ_CNT):
        pTempSeq = NTL_NEW CNtl2DTimeSequence
        pTempSeq.SetTime(arrTime[i])
        pTempSeq.SetDistance(arrDistX[i], arrDistY[i])

        if i == 0:
            m_pSeq = pTempSeq
            pSeq = pTempSeq
        else:
            pSeq.Add(pTempSeq)
            pSeq = pTempSeq

def UpdateWait(self, fElapsed) -> None:
    pSobProj = CNtlSobProjectile(m_pActor)
    uiTargetSerialId = pSobProj.GetTargetID()
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if pTargetActor == None:
        Finish()
        return

    m_fCurrTime += fElapsed
    m_fSeqTime += fElapsed*0.35

    if m_fCurrTime >= m_fDelayTime:
        m_byHelljoneState = PROJ_HELLJONE_LOOP
        return

    while 1:
        if m_fSeqTime >= 1.0:
            m_fSeqTime -= 1.0
        else:
            break

    if m_pSeq:
        s2DDist = *(CNtl2DTimeSequence.S2DDist(m_pSeq.GetData(m_fSeqTime)))

        vPos: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vPos, m_fBasePos.x, m_fBasePos.y + s2DDist.fY, m_fBasePos.z)

        pSobProj.SetPosition(vPos)

def UpdateLoop(self, fElapsed) -> None:
    pSobProj = CNtlSobProjectile(m_pActor)
    uiTargetSerialId = pSobProj.GetTargetID()
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if pTargetActor == None:
        Finish()
        return

    vPos = m_pActor.GetPosition()
    fSpeed = pSobProj.GetSpeed()

    vDestPos = pTargetActor.GetPosition()
    fTargetHeightRate = pSobProj.GetHitTargetHeight()
    vDestPos.y += m_fTargetHeight * fTargetHeightRate

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, vDestPos, vPos)

    # 현재 남은 거리를 구한다.
    RwV3dNormalize(vDir, vDir)

    vCurrDir = m_pActor.GetDirection()

    fIncSpeed = HELLZONE_INC_SPEED*fSpeed/HELLZONE_DEFAULT_SPEED

    vCurrDir.x += vDir.x*fElapsed*fIncSpeed
    vCurrDir.y += vDir.y*fElapsed*fIncSpeed
    vCurrDir.z += vDir.z*fElapsed*fIncSpeed

    RwV3dNormalize(vCurrDir, vCurrDir)

    # 현재 남은 거리를 구한다.
    vDelta: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vDelta, vCurrDir.x*fElapsed*fSpeed, vCurrDir.y*fElapsed*fSpeed, vCurrDir.z*fElapsed*fSpeed)

    vNextPos: "RwV3d" = None
    RwV3dAdd(vNextPos, vPos, vDelta)

    plane: "CNtlPlane" = None
    RwV3dAssignMacro(vDir, vCurrDir)
    RwV3dNormalize(vDir, vDir)
    plane.PlaneFromPointNormal(vDestPos, vDir)
    fDot = plane.DotProduct(vNextPos)

    # delta time 동안 이동 거리를 구한다.
    if fDot >= 0.0:
        vDestPos.y += NtlRandomNumber(-0.5, 0.5)
        m_pActor.SetPosition(vDestPos)
        Finish()
        return

    fSpeed += fSpeed*fElapsed
    pSobProj.SetSpeed(fSpeed)
    m_pActor.SetPosition(vNextPos)
    m_pActor.SetDirection(vCurrDir)

def Update(self, fElapsed) -> None:
    if m_byHelljoneState == PROJ_HELLJONE_WAIT:
        UpdateWait(fElapsed)
    else:
        UpdateLoop(fElapsed)


def SetCreateTargetOffset(self, vOffset) -> None:
    m_vCreateOffset = vOffset

def SetDelayTime(self, fDelayTime) -> None:
    m_fDelayTime = fDelayTime

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    RwReal CNtlBehaviorProjSteal.m_ffIncSpeed = STEAL_INC_SPEED
RwReal CNtlBehaviorProjSteal.m_fWaitCheckTime = 3.0


def __init__(self):
    SetBehaviorId(NTL_BEID_PROJ_STEAL)
    SetBehaviorName(NTL_BENAME_PROJ_STEAL)

    m_fTargetHeight = 1.0
    m_fWaitTime = 0.0
    m_byStealState = PROJ_STEAL_WAIT

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Enter(self) -> None:
    uiTargetSerialId = m_pActor.GetTargetID()
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if pTargetActor == None:
        Finish()
        return

    # hissidan projectile 방향 노이즈.
    pSobProj = CNtlSobProjectile(m_pActor)
    vDir = pSobProj.GetDirection()
    pSobProj.SetSpeed(STEAL_DEFAULT_SPEED)

    pOwnerActor = CNtlSobActor(GetNtlSobManager().GetSobObject(m_pActor.GetOwnerID()))
    if pOwnerActor == None:
        Finish()
        return

    pSobProxy = pOwnerActor.GetSobProxy()
    fOwerHeight = pSobProxy.GetPLEntityHeight()
    vPos = m_pActor.GetPosition()
    vPos.y += fOwerHeight * 0.9

    pSobProxy = pTargetActor.GetSobProxy()
    m_fTargetHeight = pSobProxy.GetPLEntityHeight()

    #
    # RwV3d vRight, vUp;
    # RwV3dCrossProduct(&vRight, &vDir, &CNtlPLGlobal::m_vYAxisV3);
    # RwV3dNormalize(&vRight, &vRight);
    # RwV3dCrossProduct(&vUp, &vDir, &vRight);
    # RwV3dNormalize(&vUp, &vUp);
    # RwV3dScale(&vUp, &vUp, -1.0f);

    CNtlMath.MathRwV3dAssign(vDir, 0.0, 1.0, 0.0)
    pSobProj.SetPosition(vPos)
    pSobProj.SetDirection(vDir)

def UpdateWait(self, fElapsed) -> None:
    pSobProj = CNtlSobProjectile(m_pActor)

    m_fWaitTime += fElapsed
    if m_fWaitTime >= m_fWaitCheckTime:
        m_byStealState = PROJ_STEAL_LOOP
        fSpeed = pSobProj.GetSpeed()
        pSobProj.SetSpeed(fSpeed/2.0)
        return

    vPos = m_pActor.GetPosition()
    fSpeed = pSobProj.GetSpeed()

    fSpeed += fSpeed*fElapsed*0.5
    vPos.y += fSpeed*fElapsed*0.5

    pSobProj.SetSpeed(fSpeed)
    m_pActor.SetPosition(vPos)

def UpdateLoop(self, fElapsed) -> None:
    pSobProj = CNtlSobProjectile(m_pActor)
    uiTargetSerialId = pSobProj.GetTargetID()
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSerialId))
    if pTargetActor == None:
        Finish()
        return

    vPos = m_pActor.GetPosition()
    fSpeed = pSobProj.GetSpeed()

    vDestPos = pTargetActor.GetPosition()
    vDestPos.y += m_fTargetHeight * 0.5

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, vDestPos, vPos)

    # 현재 남은 거리를 구한다.
    fCurrLen = RwV3dLength(vDir)
    RwV3dNormalize(vDir, vDir)

    vCurrDir = m_pActor.GetDirection()

    fIncSpeed = fSpeed*m_ffIncSpeed*fElapsed

    vCurrDir.x += vDir.x*fIncSpeed
    vCurrDir.y += vDir.y*fIncSpeed
    vCurrDir.z += vDir.z*fIncSpeed

    RwV3dNormalize(vCurrDir, vCurrDir)

    # 현재 남은 거리를 구한다.
    vDelta: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vDelta, vCurrDir.x*fElapsed*fSpeed, vCurrDir.y*fElapsed*fSpeed, vCurrDir.z*fElapsed*fSpeed)

    vNextPos: "RwV3d" = None
    RwV3dAdd(vNextPos, vPos, vDelta)

    plane: "CNtlPlane" = None
    RwV3dAssignMacro(vDir, vCurrDir)
    RwV3dNormalize(vDir, vDir)

    if vDir.y > 0.0:
        vDestPos.y = vNextPos.y + 0.01
    else:
        vDestPos.y = vNextPos.y - 0.01

    plane.PlaneFromPointNormal(vDestPos, vDir)
    fDot = plane.DotProduct(vNextPos)

    # delta time 동안 이동 거리를 구한다.
    if fDot >= 0.0:
        m_pActor.SetPosition(vDestPos)
        Finish()
        return

    fSpeed += fSpeed*fElapsed
    pSobProj.SetSpeed(fSpeed)
    m_pActor.SetPosition(vNextPos)
    m_pActor.SetDirection(vCurrDir)

def Update(self, fElapsed) -> None:
    if m_byStealState == PROJ_STEAL_WAIT:
        UpdateWait(fElapsed)
    else:
        UpdateLoop(fElapsed)
