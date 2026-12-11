# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMCharActEventProc.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMCharActEventProc.cpp` (1866 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMCharActEventProc import *  # noqa: F403 (it is fine)

# shared
from NtlBattle import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlAnimEventData import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlBehaviorDef import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlSobProjectile import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)



def FillAttackStuff(pAttStuff, hAttackerSerialId, hDefenderSerialId, byAttResult, bChainAtt, byAttSeq, byBlocking, sDamage, vPushDir, byLogicType, bAnimSpeedApply, uiLogicTblId, uiSyncEventId, vFinalLoc) -> None:

    pAttStuff.Reset()

    bAnimSync = True
    bSkillConsider = True

    if byAttResult == BATTLE_ATTACK_RESULT_HIT:
        pAttStuff.uiType.bitResult = NTL_ATTACK_RESULT_SUCCESS
    elif byAttResult == BATTLE_ATTACK_RESULT_CRITICAL_HIT:
        pAttStuff.uiType.bitResult = NTL_ATTACK_RESULT_SUCCESS
        pAttStuff.uiType.bitCritical = NTL_ATTACK_ATTR_CRITICAL
    elif byAttResult == BATTLE_ATTACK_RESULT_DODGE:
        pAttStuff.uiType.bitResult = NTL_ATTACK_RESULT_DODGE
        bAnimSync = False
    elif byAttResult == BATTLE_ATTACK_RESULT_BLOCK:
        pAttStuff.uiType.bitResult = NTL_ATTACK_RESULT_BLOCK
    elif byAttResult == BATTLE_ATTACK_RESULT_KNOCKDOWN:
        pAttStuff.uiType.bitResult = NTL_ATTACK_RESULT_KNOCKDOWN
        bSkillConsider = False
    elif byAttResult == BATTLE_ATTACK_RESULT_SLIDING:
        pAttStuff.uiType.bitResult = NTL_ATTACK_RESULT_SLIDING
        bSkillConsider = False
    elif byAttResult == BATTLE_ATTACK_RESULT_RESISTED:
        pAttStuff.uiType.bitResult = NTL_ATTACK_RESULT_RESIST
        bSkillConsider = False
    elif byAttResult == BATTLE_ATTACK_RESULT_IMMUNE:
        pAttStuff.uiType.bitResult = NTL_ATTACK_RESULT_IMMUNE
        bAnimSync = False
        bSkillConsider = False

    # skill 占쏙옙占쏙옙 DH or HOT or DB or BB or DC or CB
    if bSkillConsider and byLogicType == NTL_ATTACK_LOGIC_SKILL:
        pSkillTbl = API_GetTableContainer().GetSkillTable()
        pSystemEffTbl = API_GetTableContainer().GetSystemEffectTable()
        pSkillTblData = sSKILL_TBLDAT( pSkillTbl.FindData(uiLogicTblId) )
        pSystemEffTblData = sSYSTEM_EFFECT_TBLDAT( pSystemEffTbl.FindData(pSkillTblData.skill_Effect[0]) )
        if pSystemEffTblData:
            byEffectType = pSystemEffTblData.byActive_Effect_Type
            if byEffectType == SKILL_ACTIVE_TYPE_DH or byEffectType == SKILL_ACTIVE_TYPE_HOT:
                pAttStuff.uiType.bitResult = NTL_ATTACK_RESULT_HEALING
            elif byEffectType == SKILL_ACTIVE_TYPE_DB or byEffectType == SKILL_ACTIVE_TYPE_BB or byEffectType == SKILL_ACTIVE_TYPE_DC or byEffectType == SKILL_ACTIVE_TYPE_CB:
                pAttStuff.uiType.bitResult = NTL_ATTACK_RESULT_BUFF
                bAnimSync = False

    pAttStuff.uiType.bitChainAttack = bChainAtt
    pAttStuff.uiType.bitLogic = byLogicType
    pAttStuff.uiType.bitBlocking = byBlocking
    pAttStuff.uiAttrLogicTblId = uiLogicTblId

    pAttStuff.hAttackerSerialId = hAttackerSerialId
    pAttStuff.hDefenderSerialId = hDefenderSerialId
    pAttStuff.sDamage = sDamage
    pAttStuff.byAttSeq = byAttSeq
    RwV3dAssignMacro(pAttStuff.vPushDir, vPushDir)
    RwV3dAssignMacro(pAttStuff.vFinalLoc, vFinalLoc)
    pAttStuff.bAnimSpeedApply = bAnimSpeedApply

    if bAnimSync:
        pAttStuff.uiSyncEventId = uiSyncEventId

def JumpKeyMapping(byCurrKey, byNextKey) -> "RwUInt8":
    byRetKey = byNextKey
    #DBO_WARNING_MESSAGE("byCurrKey=  " << (int)byCurrKey << " byNextKey= " << (int)byNextKey);

    match byCurrKey:
        case NTL_MOVE_NONE:
            case NTL_MOVE_TURN_L:
                case NTL_MOVE_TURN_R:
                    if byNextKey == NTL_MOVE_TURN_L or byNextKey == NTL_MOVE_F_TURN_L or byNextKey == NTL_MOVE_F_TURN_L_JUMP:
                        byRetKey = NTL_MOVE_TURN_L
                    elif byNextKey == NTL_MOVE_TURN_R or byNextKey == NTL_MOVE_F_TURN_R or byNextKey == NTL_MOVE_F_TURN_R_JUMP:
                        byRetKey = NTL_MOVE_TURN_R
                    elif byNextKey == NTL_MOVE_B_TURN_L or byNextKey == NTL_MOVE_B_TURN_L_JUMP:
                        byRetKey = NTL_MOVE_TURN_L
                    elif byNextKey == NTL_MOVE_B_TURN_R or byNextKey == NTL_MOVE_B_TURN_R_JUMP:
                        byRetKey = NTL_MOVE_TURN_R
                    elif byNextKey == NTL_MOVE_L_TURN_L or byNextKey == NTL_MOVE_L_TURN_L_JUMP:
                        byRetKey = NTL_MOVE_TURN_L
                    elif byNextKey == NTL_MOVE_L_TURN_R or byNextKey == NTL_MOVE_L_TURN_R_JUMP:
                        byRetKey = NTL_MOVE_TURN_R
                    elif byNextKey == NTL_MOVE_R_TURN_L or byNextKey == NTL_MOVE_R_TURN_L_JUMP:
                        byRetKey = NTL_MOVE_TURN_L
                    elif byNextKey == NTL_MOVE_R_TURN_R or byNextKey == NTL_MOVE_R_TURN_R_JUMP:
                        byRetKey = NTL_MOVE_TURN_R
                    else:
                        byRetKey = NTL_MOVE_NONE
        break
        case NTL_MOVE_F:
            case NTL_MOVE_F_TURN_L_JUMP:
                case NTL_MOVE_F_TURN_R_JUMP:
                    if byNextKey == NTL_MOVE_TURN_L or byNextKey == NTL_MOVE_F_TURN_L or byNextKey == NTL_MOVE_F_TURN_L_JUMP:
                        byRetKey = NTL_MOVE_F_TURN_L_JUMP
                    elif byNextKey == NTL_MOVE_TURN_R or byNextKey == NTL_MOVE_F_TURN_R or byNextKey == NTL_MOVE_F_TURN_R_JUMP:
                        byRetKey = NTL_MOVE_F_TURN_R_JUMP
                    else:
                        byRetKey = NTL_MOVE_F
        break
        case NTL_MOVE_B:
            case NTL_MOVE_B_TURN_L_JUMP:
                case NTL_MOVE_B_TURN_R_JUMP:
                    if byNextKey == NTL_MOVE_TURN_L or byNextKey == NTL_MOVE_B_TURN_L or byNextKey == NTL_MOVE_B_TURN_L_JUMP:
                        byRetKey = NTL_MOVE_B_TURN_L_JUMP
                    elif byNextKey == NTL_MOVE_TURN_R or byNextKey == NTL_MOVE_B_TURN_R or byNextKey == NTL_MOVE_B_TURN_R_JUMP:
                        byRetKey = NTL_MOVE_B_TURN_R_JUMP
                    else:
                        byRetKey = NTL_MOVE_B
        break
        case NTL_MOVE_L:
            case NTL_MOVE_L_TURN_L_JUMP:
                case NTL_MOVE_L_TURN_R_JUMP:
                    if byNextKey == NTL_MOVE_TURN_L or byNextKey == NTL_MOVE_L_TURN_L or byNextKey == NTL_MOVE_L_TURN_L_JUMP:
                        byRetKey = NTL_MOVE_L_TURN_L_JUMP
                    elif byNextKey == NTL_MOVE_TURN_R or byNextKey == NTL_MOVE_L_TURN_R or byNextKey == NTL_MOVE_L_TURN_R_JUMP:
                        byRetKey = NTL_MOVE_L_TURN_R_JUMP
                    else:
                        byRetKey = NTL_MOVE_L
        break
        case NTL_MOVE_R:
            case NTL_MOVE_R_TURN_L_JUMP:
                case NTL_MOVE_R_TURN_R_JUMP:
                    if byNextKey == NTL_MOVE_TURN_L or byNextKey == NTL_MOVE_R_TURN_L or byNextKey == NTL_MOVE_R_TURN_L_JUMP:
                        byRetKey = NTL_MOVE_R_TURN_L_JUMP
                    elif byNextKey == NTL_MOVE_TURN_R or byNextKey == NTL_MOVE_R_TURN_R or byNextKey == NTL_MOVE_R_TURN_R_JUMP:
                        byRetKey = NTL_MOVE_R_TURN_R_JUMP
                    else:
                        byRetKey = NTL_MOVE_R
        break

        case _:
            DBO_WARNING_MESSAGE("Unknown byCurrKey: " << byCurrKey)
            break

    return byRetKey

def JumpKeyStopMapping(byCurrKey) -> "RwUInt8":
    byRetKey: "RwUInt8" = None

    if byCurrKey == NTL_MOVE_F or byCurrKey == NTL_MOVE_F_TURN_L_JUMP or byCurrKey == NTL_MOVE_F_TURN_R_JUMP:
        byRetKey = NTL_MOVE_F
    elif byCurrKey == NTL_MOVE_B or byCurrKey == NTL_MOVE_B_TURN_L_JUMP or byCurrKey == NTL_MOVE_B_TURN_R_JUMP:
        byRetKey = NTL_MOVE_B
    elif byCurrKey == NTL_MOVE_L or byCurrKey == NTL_MOVE_L_TURN_L_JUMP or byCurrKey == NTL_MOVE_L_TURN_R_JUMP:
        byRetKey = NTL_MOVE_L
    elif byCurrKey == NTL_MOVE_R or byCurrKey == NTL_MOVE_R_TURN_L_JUMP or byCurrKey == NTL_MOVE_R_TURN_R_JUMP:
        byRetKey = NTL_MOVE_R
    else:
        byRetKey = NTL_MOVE_NONE

    return byRetKey


def HitTargetEffectDirect(pActor, pHitStuff) -> None:
    # Guard Block占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙...
    byBlocking = pHitStuff.uiAttr.bitBlocking
    byTargetEffectDir = pHitStuff.byTargetEffectDir

    if byBlocking != DBO_GUARD_TYPE_INVALID and byTargetEffectDir == TARGET_EFFECT_TYPE_NONE:
        return

    #-------------------------------------------------
    # effect�� ����Ѵ�.
    pSobProxy = pActor.GetSobProxy()
    vPos = pActor.GetPosition()

    # 占썩본 attack effect
    vTargetEffPos: "RwV3d" = None
    pPLTarEntity = None
    if pHitStuff.bCreateHitStuffEffect and strlen(pHitStuff.chTargetEffName) > 0:
        vTargetEffPos = vPos
        # physic 占쏙옙占쏙옙(miss 占싹띰옙占쏙옙 타占쏙옙 占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙.)
        if pHitStuff.uiAttr.bitPhysic == NTL_ATTACK_PHYSIC_MELEE:
            if pHitStuff.uiAttr.bitResult != NTL_ATTACK_RESULT_DODGE:
                pMatrix = RwCameraGetViewMatrix(CNtlPLGlobal.m_RwCamera)

                vTargetEffPos.x += (-pMatrix.at.x)*pSobProxy.GetPLEntityWidth()/2.0
                vTargetEffPos.z += (-pMatrix.at.z)*pSobProxy.GetPLEntityWidth()/2.0
                vTargetEffPos.y += pSobProxy.GetPLEntityHeight() * 0.7

                if pHitStuff.uiAttr.bitResult == NTL_ATTACK_RESULT_BLOCK:
                    pPLTarEntity = pSobProxy.CreatePLEffect(NTL_VID_TARGET_BLOCK, vTargetEffPos)
                else:
                    if pHitStuff.byTargetAttach:
                        vOffset: "RwV3d" = None
                        CNtlMath.MathRwV3dAssign(vOffset, 0.0, pSobProxy.GetPLEntityHeight() * pHitStuff.fTargetLocHeight, 0.0)
                        pPLTarEntity = pSobProxy.CreatePLChildEffect(pHitStuff.chTargetEffName, vOffset)
                    else:
                        pPLTarEntity = pSobProxy.CreatePLEffect(pHitStuff.chTargetEffName, vTargetEffPos)

        # energy attack.(healing, buff 占쏙옙占쏙옙 占쏙옙占쏙옙)
        else:

            if pHitStuff.byTargetAttach:
                vOffset: "RwV3d" = None
                CNtlMath.MathRwV3dAssign(vOffset, 0.0, pSobProxy.GetPLEntityHeight() * pHitStuff.fTargetLocHeight, 0.0)
                pPLTarEntity = pSobProxy.CreatePLChildEffect(pHitStuff.chTargetEffName, vOffset)
            else:
                vTargetEffPos.y += pSobProxy.GetPLEntityHeight() * pHitStuff.fTargetLocHeight
                pPLTarEntity = pSobProxy.CreatePLEffect(pHitStuff.chTargetEffName, vTargetEffPos)

    # target effect 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙.)
    if pPLTarEntity:
        if byTargetEffectDir != TARGET_EFFECT_TYPE_NONE:
            pAttSobObj = GetNtlSobManager().GetSobObject(pHitStuff.hAttackerSerialId)
            if pAttSobObj:
                vAttPos = pAttSobObj.GetPosition()
                vTarPos = pActor.GetPosition()
                vEffPos = pPLTarEntity.GetPosition()

                vDir: "RwV3d" = None
                RwV3dSubMacro(vDir, vTarPos, vAttPos)
                vDir.y = 0.0
                RwV3dNormalize(vDir, vDir)

                if byTargetEffectDir == TARGET_EFFECT_TYPE_SIDE:
                    mat: "RwMatrix" = None
                    CNtlMath.MathRwMatrixAssign(mat, vEffPos, vDir)
                    pPLTarEntity.SetMatrix(mat)
                elif byTargetEffectDir == TARGET_EFFECT_TYPE_FRONT:
                    mat: "RwMatrix" = None
                    CNtlMath.MathRwMatrixAssign(mat, vEffPos, vDir)
                    pPLTarEntity.SetMatrix(mat)


def HitResultDirect(pActor, pHitStuff) -> None:
    pSobProxy = pActor.GetSobProxy()
    vPos = pActor.GetPosition()
    vTargetEffPos: "RwV3d" = None

    # heal or buff skill占쏙옙 占싣니몌옙?
    byResult = pHitStuff.uiAttr.bitResult
    byBlocking = pHitStuff.uiAttr.bitBlocking

    if not (byResult == NTL_ATTACK_RESULT_HEALING or byResult == NTL_ATTACK_RESULT_BUFF or byResult == NTL_ATTACK_RESULT_STEAL):
        if byBlocking == DBO_GUARD_TYPE_INVALID:
            # critical effect
            if pHitStuff.uiAttr.bitCritical == NTL_ATTACK_ATTR_CRITICAL and pHitStuff.uiAttr.bitHitSeq == 0:
                RwV3dAssignMacro(vTargetEffPos, vPos)
                vTargetEffPos.y += pSobProxy.GetPLEntityHeight()
                pSobProxy.CreatePLEffect(NTL_VID_TEXT_CRITICAL, vTargetEffPos)

            # block effect
            elif byResult == NTL_ATTACK_RESULT_BLOCK and pHitStuff.uiAttr.bitHitSeq == 0:
                RwV3dAssignMacro(vTargetEffPos, vPos)
                vTargetEffPos.y += pSobProxy.GetPLEntityHeight()
                pSobProxy.CreatePLEffect(NTL_VID_TEXT_BLOCK, vTargetEffPos)

            # dodge effect
            elif byResult == NTL_ATTACK_RESULT_DODGE and pHitStuff.uiAttr.bitHitSeq == 0:
                RwV3dAssignMacro(vTargetEffPos, vPos)
                vTargetEffPos.y += pSobProxy.GetPLEntityHeight()
                pSobProxy.CreatePLEffect(NTL_VID_TEXT_DODGE, vTargetEffPos)

            # immune effect
            elif byResult == NTL_ATTACK_RESULT_IMMUNE:
                RwV3dAssignMacro(vTargetEffPos, vPos)
                vTargetEffPos.y += pSobProxy.GetPLEntityHeight()
                pSobProxy.CreatePLEffect(NTL_VID_TEXT_IMMUNITY, vTargetEffPos)

            # resist effect
            elif byResult == NTL_ATTACK_RESULT_RESIST:
                RwV3dAssignMacro(vTargetEffPos, vPos)
                vTargetEffPos.y += pSobProxy.GetPLEntityHeight()
                pSobProxy.CreatePLEffect(NTL_VID_TEXT_RESISTANCE, vTargetEffPos)

            # knock down effect
            if pHitStuff.uiAttr.bitBehavior == NTL_ATTACK_KNOCKDOWN:
                RwV3dAssignMacro(vTargetEffPos, vPos)
                vTargetEffPos.y += pSobProxy.GetPLEntityHeight()
                pSobProxy.CreatePLEffect(NTL_VID_TEXT_KNOCKDOWN, vTargetEffPos)



            # Default attack word effect (miss does not fire) / by daneos: dont play if immune
            if byResult != NTL_ATTACK_RESULT_DODGE and byResult != NTL_ATTACK_RESULT_IMMUNE:
                RwV3dAssignMacro(vTargetEffPos, vPos)
                vTargetEffPos.y += pSobProxy.GetPLEntityHeight()
                if pHitStuff.bCreateHitStuffEffect and pHitStuff.chWordEffName[0]:
                    pSobProxy.CreatePLEffect(pHitStuff.chWordEffName, vTargetEffPos)

                # Damage is output.
                pSobProxy.CreatePLDamageBox(vPos, pHitStuff.sDamageStuff.iDamage)

            #-------------------------------------------------
            # hit sound output (do not play if it is dodge) / by daneos: dont play if immune
            if pActor.IsVisible() and byResult != NTL_ATTACK_RESULT_DODGE and byResult != NTL_ATTACK_RESULT_IMMUNE:
                hSound = None

                if pHitStuff.uiAttr.bitPowerEffect:
                    tSoundParam: "sNtlSoundPlayParameta" = None
                    tSoundParam.iChannelGroup = CHANNEL_GROUP_AVATAR_EFFECT_SOUND
                    tSoundParam.pcFileName = SOUND_HIT_POWER
                    tSoundParam.fXPos = vPos.x
                    tSoundParam.fYPos = vPos.y
                    tSoundParam.fZPos = vPos.z

                    GetSoundManager().Play(tSoundParam)

                    hSound = tSoundParam.hHandle
                else:
                    if rand()%2:
                        tSoundParam: "sNtlSoundPlayParameta" = None
                        tSoundParam.iChannelGroup = CHANNEL_GROUP_AVATAR_EFFECT_SOUND
                        tSoundParam.pcFileName = SOUND_HIT1
                        tSoundParam.fXPos = vPos.x
                        tSoundParam.fYPos = vPos.y
                        tSoundParam.fZPos = vPos.z
                        tSoundParam.fMinDistance = 2.0
                        tSoundParam.fMaxDistance = 35.0

                        GetSoundManager().Play(tSoundParam)

                        hSound = tSoundParam.hHandle
                    else:
                        tSoundParam: "sNtlSoundPlayParameta" = None
                        tSoundParam.iChannelGroup = CHANNEL_GROUP_AVATAR_EFFECT_SOUND
                        tSoundParam.pcFileName = SOUND_HIT2
                        tSoundParam.fXPos = vPos.x
                        tSoundParam.fYPos = vPos.y
                        tSoundParam.fZPos = vPos.z
                        tSoundParam.fMinDistance = 2.0
                        tSoundParam.fMaxDistance = 35.0

                        GetSoundManager().Play(tSoundParam)

                        hSound = tSoundParam.hHandle

                # Hit Sound Echo
                if pHitStuff.bHitSoundEcho:
                    GetSoundManager().SetChannelEffect(hSound, FMOD_DSP_TYPE_ECHO)

        #---------------------------------------------------
        #

        pActor.SetFinialHurtSerialId(pHitStuff.hAttackerSerialId)
    else:
        if byResult == NTL_ATTACK_RESULT_STEAL:
            if pHitStuff.uiAttr.bitLogic == NTL_ATTACK_LOGIC_SKILL:
                if pHitStuff.sDamageStuff.LP_EP_STEAL_fLpGained > 0:
                    pSobProxy.CreatePLDamageBox(vPos, pHitStuff.sDamageStuff.LP_EP_STEAL_fLpGained, True)

                if pHitStuff.sDamageStuff.LP_EP_STEAL_fEpGained > 0:
                    pSobProxy.CreatePLDamageBox(vPos, pHitStuff.sDamageStuff.LP_EP_STEAL_fEpGained, True)
        elif byResult == NTL_ATTACK_RESULT_HEALING:
            # damage를 출력한다.
            pSobProxy.CreatePLDamageBox(vPos, pHitStuff.sDamageStuff.iDamage, True)

    #---------------------------------------------------
    # blocking effect 출력.

    if byBlocking != DBO_GUARD_TYPE_INVALID:
        # effect 占쏙옙占쏙옙.

        fPLEntityHalfWidth = pSobProxy.GetPLEntityWidth()/2.0
        fPLEntityHeight = pSobProxy.GetPLEntityHeight()

        RwV3dAssignMacro(vTargetEffPos, vPos)
        pMatrix = RwCameraGetViewMatrixMacro(CNtlPLGlobal.m_RwCamera)
        vTargetEffPos.x += (-pMatrix.at.x)*fPLEntityHalfWidth
        vTargetEffPos.z += (-pMatrix.at.z)*fPLEntityHalfWidth
        vTargetEffPos.y += fPLEntityHeight * 0.7
        pSobProxy.CreatePLEffect(NTL_VID_TARGET_BLOCK, vTargetEffPos)

        if pHitStuff.uiAttr.bitHitSeq == 0:
            RwV3dAssignMacro(vTargetEffPos, vPos)
            vTargetEffPos.y += fPLEntityHeight

            bBlockingSuccess = False

            if byBlocking == DBO_GUARD_TYPE_DEFENCE:
                pSobProxy.CreatePLEffect(NTL_VID_BLOCKING_DEFENCE, vTargetEffPos)
                bBlockingSuccess = True
            elif byBlocking == DBO_GUARD_TYPE_DAMAGE_SKILL:
                pSobProxy.CreatePLEffect(NTL_VID_BLOCKING_DAMAGE, vTargetEffPos)
                bBlockingSuccess = True
            elif byBlocking == DBO_GUARD_TYPE_CURSE_SKILL:
                pSobProxy.CreatePLEffect(NTL_VID_BLOCKING_CURSE, vTargetEffPos)
                bBlockingSuccess = True
            elif byBlocking == DBO_GUARD_TYPE_KNOCKDOWN:
                pSobProxy.CreatePLEffect(NTL_VID_BLOCKING_KNOCKDOWN, vTargetEffPos)
                bBlockingSuccess = True
            elif byBlocking == DBO_GUARD_TYPE_HTB:
                pSobProxy.CreatePLEffect(NTL_VID_BLOCKING_HTB, vTargetEffPos)
                bBlockingSuccess = True

            if bBlockingSuccess:
                pass  # TODO(snake): port the rest of this
                #pSobProxy->CreatePLEffect(NTL_VID_GUARD_SUCCESS, &vPos);
                #	pSobProxy->CreatePLChildEffect(NTL_VID_GUARD_SUCCESS, ZeroAxis, FALSE, TRUE);              // disabled by daneos

def HitStatusStealSkillDirect(pActor, pHitStuff) -> None:
    if pHitStuff.uiAttr.bitResult == NTL_ATTACK_RESULT_STEAL or pHitStuff.uiAttr.bitResult == NTL_ATTACK_RESULT_BLOCK or pHitStuff.uiAttr.bitReserved == NTL_ATTACK_RESULT_DODGE:
        return

    if pHitStuff.uiAttr.bitLogic == NTL_ATTACK_LOGIC_SKILL:
        pSkillTable = API_GetTableContainer().GetSkillTable()
        pSysEffTable = API_GetTableContainer().GetSystemEffectTable()

        pSkillTblData = sSKILL_TBLDAT( pSkillTable.FindData(pHitStuff.uiAttrLogicTblId) )

        if pSkillTblData == None:
            return

        sHit: "SHitStuff" = None

        for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
            if pSkillTblData.skill_Effect[i] == INVALID_TBLIDX:
                continue
            pSysEffTblData = sSYSTEM_EFFECT_TBLDAT( pSysEffTable.FindData(pSkillTblData.skill_Effect[i]) )

            if not (pSysEffTblData.effectCode == ACTIVE_LP_STEAL or pSysEffTblData.effectCode == ACTIVE_EP_STEAL):
                continue

            pSobObj = CNtlSLEventGenerator.SobProjectileCreate(SLCLASS_PROJECTILE, pActor.GetSerialID(), pHitStuff.hAttackerSerialId, NTL_BEID_PROJ_STEAL, BONE_CHARACTER, 20.0, True, pHitStuff.bCreateHitStuffEffect, None, pSysEffTblData.szSuccess_Effect_Name, 0.5, None)
            if pSobObj:
                pSobProj = CNtlSobProjectile(pSobObj)
                DBO_WARNING_MESSAGE("C")
                pSobProj.SetTargetID(pHitStuff.hAttackerSerialId)

                sHit.Reset()

                sHit.uiAttr = pHitStuff.uiAttr
                sHit.uiAttr.bitResult = NTL_ATTACK_RESULT_STEAL
                sHit.hAttackerSerialId = pHitStuff.hDefenderSerialId
                sHit.hDefenderSerialId = pHitStuff.hAttackerSerialId
                sHit.sDamageStuff = pHitStuff.sDamageStuff
                sHit.sDamageStuff.iDamage = pHitStuff.sDamageStuff.iDamage * pSkillTblData.aSkill_Effect_Value[i] / 100
                sHit.uiAttrLogicTblId = pHitStuff.uiAttrLogicTblId
                sHit.uiProjectileBehaviorId = NTL_BEID_PROJ_STEAL
                sHit.byShotType = BONE_CHARACTER
                sHit.bySubWeaponShotFlag = BONE_CHARACTER
                sHit.fSpeed = 20.0
                sHit.bLeftHand = False

                if strlen(pSysEffTblData.szSuccess_End_Effect_Name) > 0:
                    strcpy_s(sHit.chTargetEffName, pSysEffTblData.szSuccess_End_Effect_Name)

                sHit.byTargetAttach = False
                sHit.fTargetLocHeight = (pSysEffTblData.byEnd_Effect_Position / (RwReal)100)
                sHit.bCameraShake = False

                pSobProj.AddHit(sHit)

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# event 처占쏙옙 占쌉쇽옙.

def FSMEvent_CharActActionMapJump(pActor, pJump, pStateBase) -> None:
    NTL_FUNCTION("FSMEvent_CharActActionMapJump")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pJumpStuff = pBeData.GetJumpStuff()

    pMoveStuff.Reset()
    pJumpStuff.Reset()

    pMoveStuff.byType = NTL_MOVETARGET_DIR
    pMoveStuff.byForm = NTL_MOVEFORM_GROUND
    pMoveStuff.byFormFlag = NTL_MOVE_FLAG_JUMP

    if pJump.uiMoveFlags == NTL_MOVE_NONE:
        if not (pStateBase.GetFlags() & NTL_FSMSF_NOT_RUNJUMP):
            pMoveStuff.byMoveFlags = NTL_MOVE_F
    else:
        if pJump.uiMoveFlags == NTL_MOVE_F_TURN_L:
            pMoveStuff.byMoveFlags = NTL_MOVE_F_TURN_L_JUMP
        elif pJump.uiMoveFlags == NTL_MOVE_F_TURN_R:
            pMoveStuff.byMoveFlags = NTL_MOVE_F_TURN_R_JUMP
        elif pJump.uiMoveFlags == NTL_MOVE_B_TURN_L:
            pMoveStuff.byMoveFlags = NTL_MOVE_B_TURN_L_JUMP
        elif pJump.uiMoveFlags == NTL_MOVE_B_TURN_R:
            pMoveStuff.byMoveFlags = NTL_MOVE_B_TURN_R_JUMP
        elif pJump.uiMoveFlags == NTL_MOVE_L_TURN_L:
            pMoveStuff.byMoveFlags = NTL_MOVE_L_TURN_L_JUMP
        elif pJump.uiMoveFlags == NTL_MOVE_L_TURN_R:
            pMoveStuff.byMoveFlags = NTL_MOVE_L_TURN_R_JUMP
        elif pJump.uiMoveFlags == NTL_MOVE_R_TURN_L:
            pMoveStuff.byMoveFlags = NTL_MOVE_R_TURN_L_JUMP
        elif pJump.uiMoveFlags == NTL_MOVE_R_TURN_R:
            pMoveStuff.byMoveFlags = NTL_MOVE_R_TURN_R_JUMP
        else:
            pMoveStuff.byMoveFlags = pJump.uiMoveFlags

    pJumpStuff.vJumpDir = pActor.GetDirection()

    NTL_RETURNVOID()

def FSMEvent_CharActActionMapAirJump(pActor, pJump, pStateBase) -> None:
    NTL_FUNCTION("FSMEvent_CharActActionMapAirJump")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pJumpStuff = pBeData.GetJumpStuff()

    pMoveStuff.Reset()
    pJumpStuff.Reset()

    pMoveStuff.byType = NTL_MOVETARGET_AIR_DASH
    pMoveStuff.byForm = NTL_MOVEFORM_FLY
    pMoveStuff.byFormFlag = NTL_MOVE_FLAG_FLY_DASH

    pMoveStuff.byMoveFlags = pJump.uiMoveFlags

    NTL_RETURNVOID()

def FSMEvent_CharActActionMapSkillUse(pActor, pSkillUse) -> None:
    NTL_FUNCTION("FSMEvent_CharActActionMapSkillUse")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    if pSkillUse.hSerialId != pSkillUse.hTargetSerialId:
        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.Reset()
        pMoveStuff.byType = NTL_MOVETARGET_ACTOR
        pMoveStuff.byForm = NTL_MOVEFORM_GROUND
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN
        pMoveStuff.hFollowSerialId = pSkillUse.hTargetSerialId
        pMoveStuff.fFollowRange = pSkillUse.fFollowRange

    pSkillStuff = pBeData.GetSkillStuff()
    pSkillStuff.Reset()
    pSkillStuff.hTargetSerialId = pSkillUse.hTargetSerialId
    pSkillStuff.hSkillSerialId = pSkillUse.hSkillSerialId
    pSkillStuff.bySlotIdx = pSkillUse.bySkillSlotIdx
    pSkillStuff.byRpBonusType = pSkillUse.byRpBonusType
    pSkillStuff.uiSkillTblId = pSkillUse.skillTblidx

    if pSkillUse.hSerialId != pSkillUse.hTargetSerialId:
        pCtrlStuff = pBeData.GetCtrlStuff()
        pCtrlStuff.fFollowRange = pSkillUse.fFollowRange
        pCtrlStuff.hTargetSerialId = pSkillUse.hTargetSerialId

    NTL_RETURNVOID()

def FSMEvent_CharActActionMapSocialUse(pActor, pSocialUse) -> None:
    NTL_FUNCTION("FSMEvent_CharActActionMapSocialUse")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    pSkillStuff = pBeData.GetSkillStuff()
    pSkillStuff.Reset()
    pSkillStuff.uiSkillTblId = pSocialUse.uiTblId

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.Reset()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActActionMapHTBUse(pActor, pHTBUse) -> None:
    NTL_FUNCTION("FSMEvent_CharActActionMapHTBUse")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()
    pMoveStuff.byType = NTL_MOVETARGET_ACTOR
    pMoveStuff.byForm = NTL_MOVEFORM_GROUND
    pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN
    pMoveStuff.hFollowSerialId = pHTBUse.hTargetSerialId
    pMoveStuff.fFollowRange = pHTBUse.fFollowRange

    pHTBStuff = pBeData.GetHTBStuff()
    pHTBStuff.Reset()
    pHTBStuff.hAttackSerialId = pActor.GetSerialID()
    pHTBStuff.hTargetSerialId = pHTBUse.hTargetSerialId
    pHTBStuff.bySlotIdx = pHTBUse.bySkillSlotIdx

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.fFollowRange = pHTBUse.fFollowRange
    pCtrlStuff.hTargetSerialId = pHTBUse.hTargetSerialId

    NTL_RETURNVOID()

def FSMEvent_CharActActionMapAutoFollow(pActor, pAutoFollow) -> None:
    NTL_FUNCTION("FSMEvent_CharActActionMapAutoFollow")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()
    pMoveStuff.byType = NTL_MOVETARGET_ACTOR
    pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN
    pMoveStuff.hFollowSerialId = pAutoFollow.hTargetSerialId

    # 占쏙옙占쏙옙 占쏙옙치占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占식억옙占싼댐옙.
    hStuff: "SWorldHeightStuff" = None
    if Logic_IsSwimmingActor(pActor, pActor.GetPosition(), hStuff):
        pMoveStuff.byForm = NTL_MOVEFORM_SWIMMING
    elif pActor.IsAirMode():
        pMoveStuff.byForm = NTL_MOVEFORM_FLY
    else:
        pMoveStuff.byForm = NTL_MOVEFORM_GROUND

    pSobTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pAutoFollow.hTargetSerialId) )
    pMoveStuff.fFollowRange = Logic_GetCommunityRange(pSobTarActor)
    pMoveStuff.vCurrLoc = pActor.GetDirection()

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.fFollowRange = pMoveStuff.fFollowRange
    pCtrlStuff.hTargetSerialId = pAutoFollow.hTargetSerialId

    NTL_RETURNVOID()


def FSMEvent_CharActTerrainClick(pActor, pTerrainClick) -> None:
    NTL_FUNCTION("FSMEvent_CharActTerrainClick")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()
    pMoveStuff.byType = NTL_MOVETARGET_LOC

    pMoveStuff.hFollowSerialId = INVALID_SERIAL_ID
    RwV3dAssignMacro(pMoveStuff.vDest, pTerrainClick.vPickPos)

    if pActor.IsAirMode():
        pMoveStuff.byForm = NTL_MOVEFORM_FLY
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_FLY
        pMoveStuff.byMoveFlags = NTL_MOVE_F

        vDir = pTerrainClick.vPickPos - pActor.GetPosition()
        RwV3dNormalize(vDir, vDir)

        RwReal fAxisAngleX, fAxisAngleY
        CNtlMath.LineToAngleXY(vDir, fAxisAngleX, fAxisAngleY)

        pActor.SetAngleX(fAxisAngleX)
        pActor.SetAngleY(fAxisAngleY)

        RwV3dAssignMacro(pMoveStuff.vDir, vDir)
    else:
        pMoveStuff.byForm = NTL_MOVEFORM_GROUND
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActKeyboardMove(pActor, pKeyboardMove) -> None:
    NTL_FUNCTION("FSMEvent_CharKeyboardMove")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()

    pMoveStuff.byType = NTL_MOVETARGET_DIR

    if pActor.IsAirMode():
        pMoveStuff.byForm = NTL_MOVEFORM_FLY
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_FLY
    else:
        pMoveStuff.byForm = NTL_MOVEFORM_GROUND
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN

    pMoveStuff.byMoveFlags = pKeyboardMove.byMoveFlags
    pMoveStuff.vDir = pActor.GetDirection()

    if pKeyboardMove.bAvatarAngleChange:
        pActor.SetAngleY(pKeyboardMove.fAvatarAngleY)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActKeyboardMoveStop(pActor) -> None:
    NTL_FUNCTION("FSMEvent_CharKeyboardMoveStop")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActMouseDashMove(pActor, pMouseDashMove) -> None:
    NTL_FUNCTION("FSMEvent_CharActMouseDashMove")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()

    pMoveStuff.byType = NTL_MOVETARGET_DASH

    pMoveStuff.byForm = NTL_MOVEFORM_GROUND
    pMoveStuff.byFormFlag = NTL_MOVE_FLAG_DASH
    pMoveStuff.byMoveFlags = NTL_MOVE_F

    RwV3d vDir, vDest
    RwV3dAssignMacro(vDest, pMouseDashMove.vPickPos)
    vPos = pActor.GetPosition()
    RwV3dSubMacro(vDir, vDest, vPos)

    fLen = RwV3dLength(vDir)
    RwV3dNormalize(vDir, vDir)

    fMaxDistance = Logic_GetMaxDashDistanceForward(pActor)
    if fLen > fMaxDistance:
        vDest.x = vPos.x + vDir.x * fMaxDistance
        vDest.y = vPos.y + vDir.y * fMaxDistance
        vDest.z = vPos.z + vDir.z * fMaxDistance

    RwV3dAssignMacro(pMoveStuff.vDir, vDir)
    RwV3dAssignMacro(pMoveStuff.vDest, vDest)

    pActor.SetDirection(vDir)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()


def FSMEvent_CharActKeyboardDashMove(pActor, pKeyboardDashMove) -> None:
    NTL_FUNCTION("FSMEvent_CharActKeyboardDashMove")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()

    pMoveStuff.byType = NTL_MOVETARGET_DASH
    pMoveStuff.byForm = NTL_MOVEFORM_GROUND
    pMoveStuff.byFormFlag = NTL_MOVE_FLAG_DASH

    pMoveStuff.byMoveFlags = pKeyboardDashMove.uiMoveFlags

    vDest: "RwV3d" = None
    vPos = pActor.GetPosition()
    vDir = pActor.GetDirection()
    uiMoveFlags = pKeyboardDashMove.uiMoveFlags

    RwReal fDashDist, fDashHeightOffset, fDahsHeightWeight = 0.5

    if uiMoveFlags == NTL_MOVE_F:
        fDashDist = Logic_GetMaxDashDistanceForward(pActor)
        fDashHeightOffset = fDashDist * fDahsHeightWeight
    elif uiMoveFlags == NTL_MOVE_B:
        RwV3dScale(vDir, vDir, -1.0)
        fDashDist = Logic_GetMaxDashDistanceBackLeftRight(pActor)
        fDashHeightOffset = fDashDist * fDahsHeightWeight
    elif uiMoveFlags == NTL_MOVE_L:
        vMoveDir: "RwV3d" = None
        RwV3dCrossProduct(vMoveDir, vDir, CNtlPLGlobal.m_vYAxisV3)
        RwV3dAssignMacro(vDir, vMoveDir)
        vDir.x = -vDir.x
        vDir.z = -vDir.z
        fDashDist = Logic_GetMaxDashDistanceBackLeftRight(pActor)
        fDashHeightOffset = fDashDist * fDahsHeightWeight
    else:
        vMoveDir: "RwV3d" = None
        RwV3dCrossProduct(vMoveDir, vDir, CNtlPLGlobal.m_vYAxisV3)
        RwV3dAssignMacro(vDir, vMoveDir)
        fDashDist = Logic_GetMaxDashDistanceBackLeftRight(pActor)
        fDashHeightOffset = fDashDist * fDahsHeightWeight

    vDest.x = vPos.x + vDir.x*fDashDist
    vDest.y = vPos.y + vDir.y*fDashDist + fDashHeightOffset
    vDest.z = vPos.z + vDir.z*fDashDist

    RwV3dAssignMacro(pMoveStuff.vDir, vDir)
    RwV3dAssignMacro(pMoveStuff.vDest, vDest)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActAirDashMove(pActor, pAirDashMove) -> "RwBool":
    NTL_FUNCTION("FSMEvent_CharActAirDashMove")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    if pAirDashMove.bUpdateMove:
        pMoveStuff.Reset()

        pMoveStuff.byForm = NTL_MOVEFORM_FLY
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_FLY_DASH

    pMoveStuff.byType = (pAirDashMove.bMouse == True) ? NTL_MOVETARGET_LOC : NTL_MOVETARGET_DIR
    pMoveStuff.byMoveFlags = pAirDashMove.uiMoveFlags

    if pAirDashMove.bMouse:
        vDir: "RwV3d" = None
        vPos = pActor.GetPosition()
        RwV3dSubMacro(vDir, pAirDashMove.vPickPos, vPos)

        RwV3dNormalize(vDir, vDir)

        RwV3dAssignMacro(pMoveStuff.vDir, vDir)

        RwReal fAxisAngleX, fAxisAngleY
        CNtlMath.LineToAngleXY(vDir, fAxisAngleX, fAxisAngleY)

        pActor.SetAngleX(fAxisAngleX)
        pActor.SetAngleY(fAxisAngleY)
    else:
        vDir = pActor.GetDirection()

        RwV3dAssignMacro(pMoveStuff.vDir, vDir)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    return pAirDashMove.bUpdateMove

def FSMEvent_CharActAirAccelMove(pActor, pAirMove) -> "RwBool":
    NTL_FUNCTION("FSMEvent_CharActAirAccelMove")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    if pAirMove.bUpdateMove:
        pMoveStuff.Reset()

        pMoveStuff.byForm = NTL_MOVEFORM_FLY
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_FLY_ACCEL

    pMoveStuff.byType = NTL_MOVETARGET_DIR
    pMoveStuff.byMoveFlags = pAirMove.byMoveDirection

    vDir = pActor.GetDirection()
    RwV3dAssignMacro(pMoveStuff.vDir, vDir)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    return pAirMove.bUpdateMove

def FSMEvent_CharActInputChangeHeading(pActor, pChangeHeading) -> None:
    NTL_FUNCTION("FSMEvent_CharActInputChangeHeading")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.uExtra.sRotate.fDeltaAngleY = pChangeHeading.fDeltaAngleY


    pCtrlStuff.uExtra.sRotate.bSetAngleX = pChangeHeading.bSetAngleX
    pCtrlStuff.uExtra.sRotate.fDeltaAngleX = pChangeHeading.fDeltaAngleX

    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActSobMove(pActor, pMove) -> None:
    NTL_FUNCTION("FSMEvent_CharActMouseMove")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()
    pMoveStuff.vCurrLoc = pMove.vCurrLoc

    if pMove.bMouseMove:
        pMoveStuff.byType = NTL_MOVETARGET_LOC
        pMoveStuff.vDest = pMove.vLoc
    else:
        pMoveStuff.byType = NTL_MOVETARGET_DIR
        pMoveStuff.byMoveFlags = pMove.byMoveFlags
        pMoveStuff.vDir = pMove.vDir
        pActor.SetDirection(pMove.vDir)

    pMoveStuff.byFormFlag = pMove.byFormFlag

    if pMoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY:
        pMoveStuff.byForm = NTL_MOVEFORM_FLY
    else:
        pMoveStuff.byForm = NTL_MOVEFORM_GROUND

    if pMove.byPathNodeNum:
        pMoveStuff.byPathNodeNum = pMove.byPathNodeNum
        if pMoveStuff.byPathNodeNum > DBO_MAX_NEXT_DEST_LOC_COUNT:
            pMoveStuff.byPathNodeNum = DBO_MAX_NEXT_DEST_LOC_COUNT

        memcpy(pMoveStuff.arrPathNode, pMove.pPathNode, len(RwV3d)*pMoveStuff.byPathNodeNum)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActSobSecondDestMove(pActor, pMove) -> None:
    NTL_FUNCTION("FSMEvent_CharActSobSecondDestMove")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()

    RwV3dAssignMacro(pMoveStuff.vCurrLoc, pMove.vCurrLoc)
    RwV3dAssignMacro(pMoveStuff.vDest, pMove.vLoc)
    RwV3dAssignMacro(pMoveStuff.vSendDest, pMove.vSecondDest)

    if Logic_IsBus(pActor):
        pMoveStuff.byForm = NTL_MOVEFORM_BUS
    else:
        pMoveStuff.byForm = NTL_MOVEFORM_GROUND

    pMoveStuff.byFormFlag = pMove.byFormFlag

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActSobSplineMove(pActor, pSplineMove) -> None:
    NTL_FUNCTION("FSMEvent_CharActSobSplineMove")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()

    pMoveStuff.byForm = NTL_MOVEFORM_SPLINE
    pMoveStuff.bSplineGroundCheck = pSplineMove.bGroundCheck
    pMoveStuff.bSplineRunMove = pSplineMove.bRunMove
    strcpy_s(pMoveStuff.chSpline, NTL_MAX_SPLINE_NAME, pSplineMove.pSplineName)
    RwV3dAssignMacro(pMoveStuff.vCurrLoc, pSplineMove.vStartPos)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActSobDash(pActor, pDash) -> None:
    NTL_FUNCTION("FSMEvent_CharActSobDash")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()

    pMoveStuff.byType = NTL_MOVETARGET_DASH
    pMoveStuff.byForm = NTL_MOVEFORM_GROUND
    pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN

    pMoveStuff.byMoveFlags = pDash.byMoveFlags

    vPos = pActor.GetPosition()

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, pDash.vDest, vPos)
    vDir.y = 0.0
    RwV3dNormalize(vDir, vDir)

    RwV3dAssignMacro(pMoveStuff.vDir, vDir)
    RwV3dAssignMacro(pMoveStuff.vDest, pDash.vDest)

    uiMoveFlags = pDash.byMoveFlags

    if uiMoveFlags == NTL_MOVE_F:
        pass  # TODO(snake): port the rest of this
    elif uiMoveFlags == NTL_MOVE_B:
        RwV3dScale(vDir, vDir, -1.0)
    elif uiMoveFlags == NTL_MOVE_L:
        vHeading: "RwV3d" = None
        RwV3dCrossProduct(vHeading, vDir, CNtlPLGlobal.m_vYAxisV3)
        RwV3dAssignMacro(vDir, vHeading)
    else:
        vHeading: "RwV3d" = None
        RwV3dCrossProduct(vHeading, vDir, CNtlPLGlobal.m_vYAxisV3)
        RwV3dAssignMacro(vDir, vHeading)
        RwV3dScale(vDir, vDir, -1.0)

    pActor.SetDirection(vDir)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActSobSkillFollowMove(pActor, pFollowMove) -> None:
    NTL_FUNCTION("FSMEvent_CharActActionMapSkillUse")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()
    pMoveStuff.byType = NTL_MOVETARGET_ACTOR
    pMoveStuff.byForm = NTL_MOVEFORM_GROUND
    pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN
    pMoveStuff.hFollowSerialId = pFollowMove.hTargetSerialId
    pMoveStuff.fFollowRange = pFollowMove.fFollowRange
    pMoveStuff.vCurrLoc = pFollowMove.vCurrLoc

    pSkillStuff = pBeData.GetSkillStuff()
    pSkillStuff.Reset()
    pSkillStuff.hTargetSerialId = pFollowMove.hTargetSerialId
    pSkillStuff.bySlotIdx = 0

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.fFollowRange = pFollowMove.fFollowRange
    pCtrlStuff.hTargetSerialId = pFollowMove.hTargetSerialId

    NTL_RETURNVOID()


def FSMEvent_CharActSobFollowMove(pActor, pFollowMove) -> None:
    NTL_FUNCTION("FSMEvent_CharActSobFollowMove")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()
    pMoveStuff.byType = NTL_MOVETARGET_ACTOR

    if pActor.IsAirMode():
        pMoveStuff.byForm = NTL_MOVEFORM_FLY
    else:
        pMoveStuff.byForm = NTL_MOVEFORM_GROUND

    pMoveStuff.byFormFlag = pFollowMove.byFormFlag
    pMoveStuff.hFollowSerialId = pFollowMove.hTargetSerialId
    pMoveStuff.fFollowRange = pFollowMove.fFollowRange
    pMoveStuff.vCurrLoc = pFollowMove.vCurrLoc

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.fFollowRange = pFollowMove.fFollowRange
    pCtrlStuff.hTargetSerialId = pFollowMove.hTargetSerialId

    NTL_RETURNVOID()

def FSMEvent_CharActSobFightingFollowMove(pActor, pFollowMove) -> None:
    NTL_FUNCTION("FSMEvent_CharActSobFightingFollowMove")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()
    pMoveStuff.byType = NTL_MOVETARGET_ACTOR
    pMoveStuff.byForm = NTL_MOVEFORM_GROUND
    pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN
    pMoveStuff.hFollowSerialId = pFollowMove.hTargetSerialId
    pMoveStuff.fFollowRange = pFollowMove.fFollowRange
    pMoveStuff.vCurrLoc = pFollowMove.vCurrLoc

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.fFollowRange = pFollowMove.fFollowRange
    pCtrlStuff.hTargetSerialId = pFollowMove.hTargetSerialId

    NTL_RETURNVOID()

def FSMEvent_CharActSobMoveStop(pActor, pMoveStop) -> None:
    NTL_FUNCTION("FSMEvent_CharActMouseMoveStop")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.byType = NTL_MOVETARGET_NONE
    pMoveStuff.vDest = pMoveStop.vLoc
    pMoveStuff.vDir = pMoveStop.vDir
    pMoveStuff.byPathNodeNum = 0

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    pBeData.GetMoveSyncStuff().Clear()

    NTL_RETURNVOID()

def FSMEvent_CharActSobDirectionFloat(pActor, pFloat) -> None:
    NTL_FUNCTION("FSMEvent_CharActSobDirectionFloat")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.byMoveFlags = pFloat.byMoveFlags

    NTL_RETURNVOID()

def FSMEvent_CharActSobTargetSelect(pActor, pSobTargetSelect) -> None:
    NTL_FUNCTION("FSMEvent_CharActSobTargetSelect")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pSobTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pSobTargetSelect.hSerialId) )

    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()
    pMoveStuff.byType = NTL_MOVETARGET_ACTOR
    pMoveStuff.byForm = NTL_MOVEFORM_GROUND

    if pActor.IsAirMode():
        pMoveStuff.byForm = NTL_MOVEFORM_FLY
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_FLY
    else:
        pMoveStuff.byForm = NTL_MOVEFORM_GROUND
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN

    pMoveStuff.hFollowSerialId = pSobTargetSelect.hSerialId

    if Logic_IsCommunityActor(pSobTarActor):
        pMoveStuff.fFollowRange = Logic_GetCommunityRange(pSobTarActor)
    else:
        pMoveStuff.fFollowRange = Logic_GetAttackRange(pActor, pSobTargetSelect.hSerialId)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.fFollowRange = pMoveStuff.fFollowRange
    pCtrlStuff.hTargetSerialId = pSobTargetSelect.hSerialId

    NTL_RETURNVOID()

def FSMEvent_CharActSobAttackSelect(pActor, pSobAttackSelect) -> None:
    NTL_FUNCTION("FSMEvent_CharActSobAttackSelect")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()
    pMoveStuff.byType = NTL_MOVETARGET_ACTOR
    pMoveStuff.byForm = NTL_MOVEFORM_GROUND
    pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN
    pMoveStuff.hFollowSerialId = pSobAttackSelect.hSerialId
    pMoveStuff.fFollowRange = Logic_GetAttackRange(pActor, pSobAttackSelect.hSerialId)

    pSobTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pSobAttackSelect.hSerialId) )
    if Logic_IsCommunityActor(pSobTarActor):
        pMoveStuff.fFollowRange = Logic_GetCommunityRange(pSobTarActor)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.fFollowRange = pMoveStuff.fFollowRange
    pCtrlStuff.hTargetSerialId = pSobAttackSelect.hSerialId

    NTL_RETURNVOID()

def FSMEvent_CharActAttack(pActor, pAttack) -> None:
    NTL_FUNCTION("FSMEvent_CharActAttack")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pAttData = pBeData.GetAttackData()
    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = pAttack.hDefenderSerialId

    pAttData.Reset()
    pAttData.SetAttackStuffCount(1)
    pAttStuff = pAttData.GetAttackStuff(0)

    sDamageStuff: "SAttackDamageStuff" = None
    sDamageStuff.iDamage = pAttack.uiDamage
    sDamageStuff.iAbsorbedDamage = pAttack.uiAbsorbedDamage
    sDamageStuff.iReflectedDamage = pAttack.uiReflectedDamage
    sDamageStuff.lpEpRecovered = pAttack.lpEpRecovered

    vFinalLoc = pActor.GetPosition()

    FillAttackStuff(pAttStuff, pAttack.hAttackerSerialId, pAttack.hDefenderSerialId, pAttack.byAttRes, pAttack.bChainAtt, pAttack.byAttSeq, pAttack.byBlocking, sDamageStuff, pAttack.vPushDir, NTL_ATTACK_LOGIC_NORMAL, True, 0, pAttack.uiSyncEventId, vFinalLoc)

    NTL_RETURNVOID()

def FSMEvent_CharActHit(pActor, pHit) -> None:
    NTL_FUNCTION("FSMEvent_CharActHit")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pHitStuff = pBeData.GetHitStuff()
    pHitStuff.Reset()

    memcpy(pHitStuff, pHit.sHitStuff, len(SHitStuff))

    HitTargetEffectDirect(pActor, pHitStuff)

    HitResultDirect(pActor, pHitStuff)

    HitStatusStealSkillDirect(pActor, pHitStuff)

    NTL_RETURNVOID()

def FSMEvent_CharActHit(pActor, byAttackResult, wAttackResultValue) -> None:
    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pHitStuff = pBeData.GetHitStuff()
    pHitStuff.Reset()

    pHitStuff.uiAttr.bitResult = byAttackResult
    pHitStuff.uiAttr.bitBlocking = DBO_GUARD_TYPE_INVALID
    pHitStuff.sDamageStuff.iDamage = wAttackResultValue

    HitResultDirect(pActor, pHitStuff)

def FSMEvent_CharActStanding(pActor, pStanding) -> None:
    NTL_FUNCTION("FSMEvent_CharActStanding")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()

    pMoveStuff.byType = NTL_MOVETARGET_LOC

    if pActor.IsAirMode():
        pMoveStuff.byForm = NTL_MOVEFORM_FLY
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_FLY
    else:
        pMoveStuff.byForm = NTL_MOVEFORM_GROUND
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN

    RwV3dAssignMacro(pMoveStuff.vDest, pStanding.vLoc)
    RwV3dAssignMacro(pMoveStuff.vDir, pStanding.vDir)

    NTL_RETURNVOID()

def FSMEvent_CharActJump(pActor, pJump) -> None:
    NTL_FUNCTION("FSMEvent_CharActJump")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pJumpStuff = pBeData.GetJumpStuff()

    pMoveStuff.Reset()
    pJumpStuff.Reset()

    pMoveStuff.byType = NTL_MOVETARGET_DIR
    pMoveStuff.byForm = NTL_MOVEFORM_GROUND
    pMoveStuff.byFormFlag = NTL_MOVE_FLAG_JUMP
    pMoveStuff.byMoveFlags = pJump.byMoveDirection
    RwV3dAssignMacro(pJumpStuff.vJumpDir, pJump.vJumpDir)

    pActor.SetDirection(pJump.vDir)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActAirJump(pActor, pJump) -> None:
    NTL_FUNCTION("FSMEvent_CharActAirJump")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pJumpStuff = pBeData.GetJumpStuff()

    pMoveStuff.Reset()
    pJumpStuff.Reset()

    pMoveStuff.byType = NTL_MOVETARGET_AIR_DASH
    pMoveStuff.byForm = NTL_MOVEFORM_FLY
    pMoveStuff.byFormFlag = NTL_MOVE_FLAG_FLY_DASH
    pMoveStuff.byMoveFlags = pJump.byMoveDirection

    pActor.SetDirection(pJump.vDir)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActAirAccel(pActor, pAccel) -> "RwBool":
    NTL_FUNCTION("FSMEvent_CharActAirAccel")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    bUpdateMove = False

    if pMoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY_DASH and pAccel.byMoveFlag == NTL_MOVE_FLAG_FLY_ACCEL:  # check if we go from dash to accel
        bUpdateMove = True
    elif pMoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY:  # if we go from fly to dash (required so players can see from flight to dash)
        bUpdateMove = True

    pMoveStuff.Reset()

    pMoveStuff.byType = NTL_MOVETARGET_DIR
    pMoveStuff.byForm = NTL_MOVEFORM_FLY
    pMoveStuff.byFormFlag = pAccel.byMoveFlag
    pMoveStuff.byMoveFlags = pAccel.byMoveDirection
    pMoveStuff.vDir = pAccel.vDir

    pActor.SetDirection(pAccel.vDir)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    return bUpdateMove

def FSMEvent_CharActSit(pActor, pSit) -> None:
    NTL_FUNCTION("FSMEvent_CharActSit")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActDirectPlay(pActor, pDirectPlay) -> None:
    NTL_FUNCTION("FSMEvent_CharActDirectPlay")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    pCtrlStuff.uExtra.sDirection.bAnimUse = False
    pCtrlStuff.uExtra.sDirection.byDirectType = pDirectPlay.byDirectType
    pCtrlStuff.uExtra.sDirection.uiTblId = pDirectPlay.uiTblId
    pCtrlStuff.uExtra.sDirection.bTimeLoop = pDirectPlay.bTimeLoop
    pCtrlStuff.uExtra.sDirection.fLoopTime = pDirectPlay.fLoopTime

    NTL_RETURNVOID()

def FSMEvent_CharActAnimPlay(pActor, pAnimPlay) -> None:
    NTL_FUNCTION("FSMEvent_CharActAnimPlay")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    pCtrlStuff.uExtra.sDirection.bAnimUse = True
    pCtrlStuff.uExtra.sDirection.uiAnimId = pAnimPlay.uiAnimId
    pCtrlStuff.uExtra.sDirection.bTimeLoop = pAnimPlay.bTimeLoop
    pCtrlStuff.uExtra.sDirection.fLoopTime = pAnimPlay.fLoopTime
    pCtrlStuff.uExtra.sDirection.byDirectType = INVALID_BYTE

    NTL_RETURNVOID()


def FSMEvent_CharActPrivateShop(pActor, pPrivateShop) -> None:
    NTL_FUNCTION("FSMEvent_CharActPrivateShop")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()
    pPrivateShopStuff = &pCtrlStuff.uExtra.sPrivateShop

    wcscpy_s(pPrivateShopStuff.wchShopName, NTL_MAX_PRIVATESHOP_NAME, pPrivateShop.wcShopName)
    pPrivateShopStuff.bShopOwnerEmpty = pPrivateShop.bIsOwnerEmpty
    pPrivateShopStuff.byShopState = pPrivateShop.byShopState

    NTL_RETURNVOID()

def FSMEvent_CharActPrivateShopState(pActor, pPrivateShopState) -> None:
    NTL_FUNCTION("FSMEvent_CharActPrivateShopState")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()
    pPrivateShopStuff = &pCtrlStuff.uExtra.sPrivateShop

    pPrivateShopStuff.byShopState = pPrivateShopState.uiPrivateShopState

    if pPrivateShopState.pPrivateShopData:
        wcscpy_s(pPrivateShopStuff.wchShopName, NTL_MAX_PRIVATESHOP_NAME, pPrivateShopState.pPrivateShopData.sSummaryPrivateShopData.wcPrivateShopName)
        pPrivateShopStuff.bShopOwnerEmpty = pPrivateShopState.pPrivateShopData.sSummaryPrivateShopData.bIsOwnerEmpty

    NTL_RETURNVOID()


def FSMEvent_CharActSkillCasting(pActor, pSkillCasting) -> None:
    NTL_FUNCTION("FSMEvent_CharActSkillCasting")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pSkillStuff = pBeData.GetSkillStuff()
    pSkillStuff.Reset()
    pSkillStuff.hTargetSerialId = pSkillCasting.hTargetSerialId

    #pActor->SetTargetID(pSkillCasting->hTargetSerialId); // by daneos: disable this, so we dont have issue with selecting target when summon pet

    pSkillStuff.uiSkillTblId = pSkillCasting.uiSkillTblId
    pSkillStuff.fCurrCastingTime = pSkillCasting.fCurrCastingTime
    pSkillStuff.fMaxCastingTime = pSkillCasting.fMaxCastingTime

    if pSkillCasting.hSerialId != pSkillCasting.hTargetSerialId:
        pCtrlStuff = pBeData.GetCtrlStuff()
        pCtrlStuff.hTargetSerialId = pSkillCasting.hTargetSerialId

    NTL_RETURNVOID()

def FSMEvent_CharActSkillAction(pActor, pSkillAction) -> None:
    NTL_FUNCTION("FSMEvent_CharActSkillAction")

    # skill data setting
    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pSkillStuff = pBeData.GetSkillStuff()
    pSkillStuff.Reset()
    pSkillStuff.hTargetSerialId = pSkillAction.hTargetSerialId
    pSkillStuff.uiSkillTblId = pSkillAction.uiSkillTblId
    pSkillStuff.byRpBonusType = pSkillAction.byRpBonusType
    pSkillStuff.vFinalLoc = pSkillAction.vFinalLoc
    CNtlMath.MathRwV3dAssign(pSkillStuff.vFinalSubjectLoc, pSkillAction.pSkillAct[0].vFinalSubjectLoc.x, pSkillAction.pSkillAct[0].vFinalSubjectLoc.y, pSkillAction.pSkillAct[0].vFinalSubjectLoc.z)

    # attack data setting
    pAttData = pBeData.GetAttackData()
    pAttData.Reset()
    pAttData.SetAttackStuffCount(pSkillAction.byResultCount)
    pAttData.SetAttackStuffLogic(NTL_ATTACK_LOGIC_SKILL)

    for i in range(0, pSkillAction.byResultCount):
        pAttStuff = pAttData.GetAttackStuff(i)
        pActRes = &pSkillAction.pSkillAct[i]
        pActPush = &pActRes.vShift

        vPushDir: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vPushDir, pActPush.x, pActPush.y, pActPush.z)
        RwV3dNormalize(vPushDir, vPushDir)

        vFinalLoc: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vFinalLoc, pActRes.vFinalSubjectLoc.x, pActRes.vFinalSubjectLoc.y, pActRes.vFinalSubjectLoc.z)

        sDamageStuff: "SAttackDamageStuff" = None
        ZeroMemory(sDamageStuff, len(SAttackDamageStuff))

        for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
            pResult = (i == 0) ? pActRes.effectResult[0] : pActRes.effectResult[1]

            match pResult.eResultType:
                case DBO_SYSTEM_EFFECT_RESULT_TYPE_GENERAL:
                    sDamageStuff.iDamage += pResult.fResultValue
                sDamageStuff.iAbsorbedDamage = 0
                sDamageStuff.iReflectedDamage = 0
                break
                case DBO_SYSTEM_EFFECT_RESULT_TYPE_DH_HOT:
                    case DBO_SYSTEM_EFFECT_RESULT_TYPE_DD_DOT:
                        sDamageStuff.iDamage += pResult.DD_DOT_fDamage
                sDamageStuff.iAbsorbedDamage = ((pActRes.effectResult[0]).DD_DOT_fAbsorbedDamage) + ((pActRes.effectResult[1]).DD_DOT_fAbsorbedDamage)
                sDamageStuff.iReflectedDamage = ((pActRes.effectResult[0]).DD_DOT_fReflectedDamage) + ((pActRes.effectResult[1]).DD_DOT_fReflectedDamage)
                sDamageStuff.lpEpRecovered.dwTargetEpRecoveredWhenHit =pActRes.effectResult[0].DD_DOT_lpEpRecovered.dwTargetEpRecoveredWhenHit + pActRes.effectResult[1].DD_DOT_lpEpRecovered.targetLpRecoveredWhenHit
                sDamageStuff.lpEpRecovered.targetLpRecoveredWhenHit = pActRes.effectResult[0].DD_DOT_lpEpRecovered.dwTargetEpRecoveredWhenHit + pActRes.effectResult[1].DD_DOT_lpEpRecovered.targetLpRecoveredWhenHit

                if sDamageStuff.lpEpRecovered.dwTargetEpRecoveredWhenHit > 0:
                    sDamageStuff.lpEpRecovered.bIsEpRecoveredWhenHit = True
                if sDamageStuff.lpEpRecovered.targetLpRecoveredWhenHit > 0:
                    sDamageStuff.lpEpRecovered.bIsLpRecoveredWhenHit = True

                break
                case DBO_SYSTEM_EFFECT_RESULT_TYPE_LP_EP_STEAL:
                    sDamageStuff.iDamage = pResult.fResultValue
                sDamageStuff.LP_EP_STEAL_fLpDamage = pResult.LP_EP_STEAL_fLpDamage
                sDamageStuff.LP_EP_STEAL_fEpDamage = pResult.LP_EP_STEAL_fEpDamage
                sDamageStuff.LP_EP_STEAL_fLpGained = pResult.LP_EP_STEAL_fLpGained
                sDamageStuff.LP_EP_STEAL_fEpGained = pResult.LP_EP_STEAL_fEpGained
                sDamageStuff.LP_EP_STEAL_fAbsorbedDamage = pResult.DD_DOT_fAbsorbedDamage
                sDamageStuff.LP_EP_STEAL_fReflectedDamage = pResult.DD_DOT_fReflectedDamage
                break

        FillAttackStuff(pAttStuff, pActor.GetSerialID(), pActRes.hTarget, pActRes.byAttackResult, False, 0, pActRes.byBlockedAction, sDamageStuff, vPushDir, NTL_ATTACK_LOGIC_SKILL, True, pSkillAction.uiSkillTblId, pSkillAction.uiSyncEventId, vFinalLoc)

    if pSkillAction.hSerialId != pSkillAction.hTargetSerialId:
        pCtrlStuff = pBeData.GetCtrlStuff()
        pCtrlStuff.hTargetSerialId = pSkillAction.hTargetSerialId

    NTL_RETURNVOID()

def FSMEvent_CharActHTBSkillAction(pActor, pHTBSkillAction) -> None:
    NTL_FUNCTION("FSMEvent_CharActHTBSkillAction")

    pHTB = &pHTBSkillAction.pCharState.sCharStateDetail.sCharStateHTB

    # skill data setting
    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pHTBStuff = pBeData.GetHTBStuff()
    pHTBStuff.Reset()

    pHTBStuff.hAttackSerialId = pActor.GetSerialID()
    pHTBStuff.hTargetSerialId = pHTB.hTarget
    pHTBStuff.uiSkillTblId = pHTB.HTBId
    pHTBStuff.byCurrStep = pHTB.byCurStep
    pHTBStuff.byStepCount = pHTB.byStepCount
    pHTBStuff.byResultCount = pHTB.byResultCount
    memcpy(pHTBStuff.sResult, pHTB.aHTBSkillResult, len(sHTBSKILL_RESULT)*pHTB.byResultCount)

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = pHTB.hTarget

    NTL_RETURNVOID()

def FSMEvent_CharActSocialAction(pActor, pSocialAction) -> None:
    NTL_FUNCTION("FSMEvent_CharActSocialAction")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    pSkillStuff = pBeData.GetSkillStuff()
    pSkillStuff.Reset()
    pSkillStuff.uiSkillTblId = pSocialAction.uiTblIdx

    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.Reset()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def FSMEvent_CharActItemCasting(pActor, pItemCasting) -> None:
    NTL_FUNCTION("FSMEvent_CharActItemCasting")

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())

    pSkillStuff = pBeData.GetSkillStuff()
    pSkillStuff.Reset()
    pSkillStuff.hTargetSerialId = pItemCasting.hTargetSerialId
    pSkillStuff.uiSkillTblId = pItemCasting.uiItemTblId
    pSkillStuff.fCurrCastingTime = pItemCasting.fCurrCastingTime
    pSkillStuff.fMaxCastingTime = pItemCasting.fMaxCastingTime

    NTL_RETURNVOID()

def FSMEvent_CharActFainting(pActor, pFainting) -> None:
    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID
    pCtrlStuff.fTime = 0.0

def FSMEvent_CharActSobPushing(pActor, pPushingNfy) -> None:
    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.uExtra.sPushing.byAttackResult = pPushingNfy.byAttackResult
    pCtrlStuff.uExtra.sPushing.wAttackResultValue = pPushingNfy.wAttackResultValue
    pCtrlStuff.uExtra.sPushing.vDestPos = pPushingNfy.vDestPos
