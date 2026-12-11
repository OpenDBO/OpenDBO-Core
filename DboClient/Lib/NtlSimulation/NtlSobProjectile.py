# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobProjectile.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobProjectile.cpp` (461 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobProjectile import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobActorCtrlData import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlBehaviorBase import *  # noqa: F403 (it is fine)
from NtlBehaviorProj import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSlLuaGlue import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobElapsedController import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetFlags(SLFLAG_ADD_UPDATE | SLFLAG_LUA_INTERLOCKING | SLFLAG_LUA_TRANSFORM_ENABLE)

        m_fSpeed = 10.0
        m_bLeftHand = True
        m_fTargetLocHeight = 0.7
        CNtlMath.MathRwV3dAssign(m_vDest, 0.0, 0.0, 0.0)

        m_bDamageProc = False
        m_bFinish = False

def __del__(self):
    m_bFinish = False

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobProjectile::Create")

    # proxy 설정
    m_pSobProxy = NTL_NEW CNtlSobProxy
    m_pSobProxy.Create(0)
    m_pSobProxy.SetSobObj(self)

    if not CNtlSobActor.Create():
        NTL_RETURN(False)

    # class name 설정.
    SetClassName(SLCLASS_NAME_PROJECTILE)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSobProjectile::Destroy")

    # actor destroy

    CNtlSobActor.Destroy()

    NTL_RETURNVOID()

def CreateFSM(self) -> "CNtlFSMLayer":
    return None

def CreateSobInfluence(self) -> "CNtlSobInfluence":
    return None

def Update(self, fElapsed) -> None:
    CNtlSobActor.Update(fElapsed)
    bFinish = UpdateBehavior(fElapsed)

    if bFinish:
        m_bFinish = True
        DamageProc()
        return

    UpdateVisual()

def IsFinish(self) -> "RwBool":
    return m_bFinish

def HandleEvents(self, pMsg) -> None:
    #Fsm Handler로 Event도 보내준다.
    CNtlSobActor.HandleEvents(pMsg)

    if pMsg.Id == g_EventSobCreate:
        CreateEventHandler(pMsg)

def UpdateBehavior(self, fElapsed) -> "RwBool":
    if m_listBehavior.size() == 0:
        return True

    list.iterator it = m_listBehavior.begin()
    pBehavior = (*it)
    pBehavior.Update(fElapsed)

    pProjBehavior = pBehavior
    if pProjBehavior.IsExplosion():
        DamageProc()

    if pBehavior.IsFinish():
        pBehavior.Exit()

        NTL_DELETE( pBehavior )

        m_listBehavior.erase(it)

        if m_listBehavior.size() <= 0:
            return True
        else:
            it = m_listBehavior.begin()
            pBehavior = (*it)
            pBehavior.Enter()

    return False

def UpdateVisual(self) -> None:
    CNtlMath.MathRwMatrixAssign(m_matTrans, m_vPos, m_vDirection)
    GetSobProxy().TransformPLChildEntity(m_matTrans)

def CreateEventHandler(self, pMsg) -> None:
    pSobCreate = SNtlEventSobProjectileCreate(pMsg.pData)

    # When firing toward yourself.
    if pSobCreate.hOwnerSerialId == pSobCreate.hTargetSerialId:
        return

    #-----------------------------------------
    # attribute 설정.

    SetOwnerID(pSobCreate.hOwnerSerialId)
    SetTargetID(pSobCreate.hTargetSerialId)
    SetSpeed(pSobCreate.fSpeed)
    SetLeftHand(pSobCreate.bLeftHand)

    #-----------------------------------------
    # position setting

    pOwnerSobObj = GetNtlSobManager().GetSobObject(pSobCreate.hOwnerSerialId)
    pTarSobObj = GetNtlSobManager().GetSobObject(pSobCreate.hTargetSerialId)

    if pOwnerSobObj == None or pTarSobObj == None:
        return

    # visible Determination of presence or absence.
    if not pOwnerSobObj.IsVisible():  # maybe this makes the effect invisible for other people TO DO BY DANEOS
        EnableVisible(False)

    vPos = pOwnerSobObj.GetPosition()
    vTarPos = pTarSobObj.GetPosition()

    pSobProxy = pOwnerSobObj.GetSobProxy()
    pSobTarProxy = pTarSobObj.GetSobProxy()

    fTargetOffset = pSobTarProxy.GetPLEntityHeight() * pSobCreate.fTargetHeight
    vTarPos.y += fTargetOffset

    # If you're wearing a weapon.
    # In case of staff, the projectile is fired from the staff.

    if pSobCreate.byShotType == BONE_WEAPON:
        pItemTblData = Logic_GetEquipedWeaponItemTableData(pOwnerSobObj)
        if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
            vPos = pSobProxy.GetWeaponBonePosition(pSobCreate.chBoneName)
    elif pSobCreate.byShotType == BONE_SUB_WEAPON:
        vPos = pSobProxy.GetSubWeaponBonePosition(pSobCreate.chBoneName)
    else:
        if pSobCreate.chBoneName and strlen(pSobCreate.chBoneName) > 0:
            vPos = pSobProxy.GetBonePosition(pSobCreate.chBoneName)

    SetPosition(vPos)

    #-----------------------------------------
    # direction setting

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, vTarPos, vPos)

    if pTarSobObj and pSobCreate.uiBehavior == NTL_BEID_PROJ_BEAM:
        # beam 형태의 발사체는 거리가 가까이 있을 때 target 중심을 향할 경우 beam이 꺽여서
        # 이상하게 보일 수 있다. 이것에 대한 보정.
        RwV3dSubMacro(vDir, vTarPos, vPos)
        vDir.y = 0.0
        fLen = RwV3dLength(vDir)

        fSubHeight = fabs(vTarPos.y - vPos.y)

        if fLen < 2.0 and fSubHeight < 2.0:
            vDir = pOwnerSobObj.GetDirection()
            vTarPos.y = vPos.y
        else:
            vDir.y = vTarPos.y - vPos.y

        RwV3dAssignMacro(m_vDest, vTarPos)

    RwV3dNormalize(vDir, vDir)
    SetDirection(vDir)

    #-----------------------------------------
    # behavior setting

    if pTarSobObj:
        if pSobCreate.uiBehavior == NTL_BEID_PROJ_BALL:
            pProjBall = NTL_NEW CNtlBehaviorProjBall
            pProjBall.SetActor(self)
            AddBehavior(pProjBall)
            pProjBall.Enter()
        elif pSobCreate.uiBehavior == NTL_BEID_PROJ_MAGARE:
            pProjMagare = NTL_NEW CNtlBehaviorProjMagare()
            pProjMagare.SetActor(self)
            AddBehavior(pProjMagare)
            pProjMagare.Enter()
        elif pSobCreate.uiBehavior == NTL_BEID_PROJ_BEAM:
            pProjBeam = NTL_NEW CNtlBehaviorProjBeam
            pProjBeam.SetActor(self)
            AddBehavior(pProjBeam)
            pProjBeam.Enter()
        elif pSobCreate.uiBehavior == NTL_BEID_PROJ_HISSHIDAN:
            pProjHisshidan = NTL_NEW CNtlBehaviorProjHisshidan
            pProjHisshidan.SetActor(self)
            pExtData = pSobCreate.pProjExtData
            if pExtData.hissidanData.bApplyAngle:
                pProjHisshidan.SetAngle(pExtData.hissidanData.v2dAngle.x, pExtData.hissidanData.v2dAngle.y)

            AddBehavior(pProjHisshidan)
            pProjHisshidan.Enter()
        elif pSobCreate.uiBehavior == NTL_BEID_PROJ_HELLZONE_GRENADE:
            pProjHelljone = NTL_NEW CNtlBehaviorProjHelljone
            pProjHelljone.SetActor(self)
            AddBehavior(pProjHelljone)

            pExtData = pSobCreate.pProjExtData
            pProjHelljone.SetCreateTargetOffset(pExtData.hellZoneData.vTargetEffectOffset)
            pProjHelljone.SetDelayTime(pExtData.hellZoneData.fTargetEffectStartWaitTime)

            pProjHelljone.Enter()
        elif pSobCreate.uiBehavior == NTL_BEID_PROJ_MULTI_HISSHIDAN:
            pHisshidan = NTL_NEW CNtlBehaviorProjMultiHisshidan
            pHisshidan.SetActor(self)
            AddBehavior(pHisshidan)

            sStuff: "SHisshidanPieceSutff" = None
            listPieceStuff: "list" = None

            pExtData = pSobCreate.pProjExtData

            pMultiHissidanData = &pExtData.multiHissidanData
            for i in range(0, pMultiHissidanData.nCount):
                sStuff.fAngleX = pMultiHissidanData.pArrayAngle[i].x
                sStuff.fAngleY = pMultiHissidanData.pArrayAngle[i].y

                if pSobCreate.bCreateHitStuffEffect:
                    sStuff.pEffName = pSobCreate.chEffName
                else:
                    sStuff.pEffName = None

                listPieceStuff.push_back(sStuff)

            pHisshidan.SetPieceStuff(listPieceStuff)
            pHisshidan.Enter()
        elif pSobCreate.uiBehavior == NTL_BEID_PROJ_STEAL:
            pProjSteal = NTL_NEW CNtlBehaviorProjSteal
            pProjSteal.SetActor(self)
            AddBehavior(pProjSteal)
            pProjSteal.Enter()

    #-----------------------------------------
    # effect 설정.

    if pSobCreate.fWeightElapsedValue < 0.95 or pSobCreate.fWeightElapsedValue > 1.05:
        GetNtlSobElapsedControlManager().CreateController(self, 100.0, pSobCreate.fWeightElapsedValue)

    if pSobCreate.bCreateHitStuffEffect and pSobCreate.uiBehavior != NTL_BEID_PROJ_MULTI_HISSHIDAN:
        GetSobProxy().CreatePLChildEffect(pSobCreate.chEffName)

    #-----------------------------------------
    # elapsed controller setting
    GetNtlSobElapsedControlManager().CreateController(self, pOwnerSobObj)

def DamageProc(self) -> None:
    if m_bDamageProc:
        return

    hAvatarSerialId = Logic_GetAvatarHandle()

    iIdx = 0

    # by daneos: Disabled the knockdown cinematic
    #RwBool bMatrixDirect = FALSE;

    it: "list.iterator" = None
    for it in range(m_listHitStuff.begin(), m_listHitStuff.end()):
        sHit = (*it)

        #// matrix 연출.
        #if(iIdx == 0)
        #{
        #	CNtlSob *pOwnerSobObj = GetNtlSobManager()->GetSobObject(GetOwnerID());
        #	if(pOwnerSobObj && pOwnerSobObj->GetClassID() == SLCLASS_AVATAR &&
        #		sHit.uiAttr.bitBehavior == NTL_ATTACK_KNOCKDOWN)
        #	{
        #		bMatrixDirect = Logic_ProcKnockdownMatrixDirection(pOwnerSobObj, sHit.hDefenderSerialId, &sHit);
        #	}
        #}

        #// avatar가 공격 했을 경우.
        #if(bMatrixDirect)
        #{
        #	CNtlSob *pSobTarObj = GetNtlSobManager()->GetSobObject(sHit.hDefenderSerialId);
        #	if(pSobTarObj)
        #	{
        #		GetNtlSobElapsedControlManager()->CreateController(pSobTarObj, g_fMatrixTime, g_fMatrixValue, g_fMatrixDelayTime);
        #	}
        #}

        #// avatar가 맞았을 경우.
        #if(sHit.hDefenderSerialId == hAvatarSerialId && sHit.uiAttr.bitBehavior == NTL_ATTACK_KNOCKDOWN &&
        #         sHit.uiAttr.bitResult != NTL_ATTACK_RESULT_STEAL)
        #{
        #	Logic_ProcKnockdownMatrixDirection(Logic_GetAvatarActor(), hAvatarSerialId, &sHit);
        #}

        # 카메라 흔들기.
        pSobObj = GetNtlSobManager().GetSobObject(sHit.hAttackerSerialId)
        if pSobObj and sHit.uiAttr.bitResult != NTL_ATTACK_RESULT_DODGE:
            if sHit.bCameraShake and pSobObj.GetFlags() & SLFLAG_CAMERASHAKE_ENABLE:
                CNtlCameraShakeController.SetShakeFactor(sHit.fShakeFactor, sHit.fShakeMaxHeight)
                CNtlSLEventGenerator.CameraShake(pSobObj.GetSerialID(), True)

        CNtlSLEventGenerator.SobHit(sHit.hDefenderSerialId, sHit)
        LuaExec_Attack(sHit.hAttackerSerialId, sHit.hDefenderSerialId, sHit)

        iIdx += 1

    m_bDamageProc = True

def AddHit(self, sHit) -> None:
    if m_listHitStuff.size() == 0:
        m_fTargetLocHeight = sHit.fTargetLocHeight

    m_listHitStuff.push_back(sHit)

def GetHitCount(self) -> "RwInt32":
    return m_listHitStuff.size()

def GetHitTargetHeight(self) -> "RwReal":
    return m_fTargetLocHeight

def AddBehavior(self, pBehavior) -> None:
    m_listBehavior.push_back(pBehavior)


def GetBehaviorCount(self) -> "RwInt32":
    return m_listBehavior.size()
