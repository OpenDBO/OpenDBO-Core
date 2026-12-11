# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobCharProxyDecoration.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobCharProxyDecoration.cpp` (1690 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)
from NtlPLDecal import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLRenderGroup import *  # noqa: F403 (it is fine)
from NTLPLCameraRenderTexture import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlPLEmblemMaker import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from NtlSobPetAttr import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlInventory import *  # noqa: F403 (it is fine)
from ntlSobElapsedController import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from DBODirectorIndicate import *  # noqa: F403 (it is fine)
from NtlSobCharProxyTransform import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlShareTargetMark import *  # noqa: F403 (it is fine)

from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlDynamicShadows import *  # noqa: F403 (it is fine)

DECAL_RATIO = 0.2

RwBool CNtlSobCharDecorationProxy.m_bShadowCreate = True
RwBool CNtlSobCharDecorationProxy.m_bShadowRender = True

def __init__(self):
    # m_bNameVisible		= TRUE;
    m_pSobObj = None
    m_pPLCharacter = None
    m_bResLoaded = False
    m_bResLoadComplete = False
    m_pShadowDecal = None
    m_pPlayerName = None
    m_pTargetMark = None
    m_pTargetMark02 = None
    m_pAttackMark = None
    m_pAttackMark02 = None
    m_pQuestMark = None
    m_pDBODirectorIndicate = None
    m_nPrevSectorIdx = -1
    m_pProxyTransform = None
    m_pTenkaichiMark = None
    m_pTargetMarkingMark = None
    m_pShareTargetMark = None

    m_pEmblemFactor = NTL_NEW sEmblemFactor

    m_pTitleEffect = None
    m_pDBSMark = None
    m_byDBSMarkType = 0
    m_pGuardEffect = None
    m_pRpChargeEffect = None
    m_pRpChargeGroundEffect = None
    m_pRpGuardGroundEffect = None
    m_pRpChargePostGroundKey = None
    m_pRpGuardPostGroundKey = None

def __del__(self):
    NTL_DELETE(m_pEmblemFactor)

    DeletePLShadowDecal()
    DeletePLPlayerName()
    DeletePLAttackMark()
    DeletePLTargetMark()
    DeletePLQuestMark()
    DeleteDirectorIndicate()
    DetachRPBonusEffect()
    DeleteTenkaichiMark()
    DeleteTargetMarkingMark()
    DeletePLPlayerTitle()
    DeleteDBSMark()
    DeleteRpChargeEffect()  #FIX: RP Charge bug, player leave game.
    DeleteGuardEffect()

    NTL_DELETE(m_pShareTargetMark)
    NTL_DELETE(m_pProxyTransform)


def SetData(self, pSobObj, pPLCharacter) -> None:
    m_pSobObj = pSobObj

    # the mark is attached to the previous character resource, it is recreated by Update
    if m_pPLCharacter != pPLCharacter:
        DeleteDBSMark()

    m_pPLCharacter = pPLCharacter

    CreatePLShadowDecal()
    CreatePLPlayerName()

    if m_pDBODirectorIndicate:
        m_pDBODirectorIndicate.SetCharacter(pPLCharacter)

    if not m_pProxyTransform:
        if pSobObj.GetClassID() == SLCLASS_AVATAR or pSobObj.GetClassID() == SLCLASS_PLAYER or pSobObj.GetClassID() == SLCLASS_MONSTER:
            m_pProxyTransform = NTL_NEW CNtlSobCharProxyTransform(pSobObj, pPLCharacter)

def Update(self, fElapsed) -> None:
    if not m_pPLCharacter:
        return

    # check if player invisible
    if not m_pPLCharacter.IsVisible():
        if m_pShadowDecal:
            m_pShadowDecal.SetVisible(False)

        if m_pPlayerName and m_pPlayerName.IsVisible():
            m_pPlayerName.SetVisible(False)

        if m_pTitleEffect:
            m_pTitleEffect.SetVisible(False)

        if m_pDBSMark:
            m_pDBSMark.SetVisible(False)

        return
    else:
        # Dynamic sun shadows running: the blob would be a second shadow under the real one.
        if m_pShadowDecal:
            m_pShadowDecal.SetVisible(NtlDynamicShadowsActive() ? False : True)

        if m_pPlayerName and m_pPlayerName.IsEnablePlayerNameVisible() and not m_pPlayerName.IsVisible():
            m_pPlayerName.SetVisible(True)

        if m_pTitleEffect:
            m_pTitleEffect.SetVisible(True)

        if m_pDBSMark:
            m_pDBSMark.SetVisible(True)

    vPos = m_pSobObj.GetPosition()

    if m_pShadowDecal:
        vPosShadow = vPos
        sHeightStuff: "SWorldHeightStuff" = None
        Logic_GetWorldHeight(vPosShadow, sHeightStuff)
        vPosShadow.y = sHeightStuff.fFinialHeight
        m_pShadowDecal.SetPosition(vPosShadow)

        nSectorIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vPos)
        if nSectorIdx != m_nPrevSectorIdx and nSectorIdx != -1:
            ChangePLShadowDecal()
            m_nPrevSectorIdx = nSectorIdx

    UpdatePlayerNamePosition( vPos )

    if m_pDBODirectorIndicate:
        m_pDBODirectorIndicate.Update(fElapsed)

    if m_pProxyTransform:
        m_pProxyTransform.Update(fElapsed)

    if m_pPLCharacter.GetCharScheduleResInfo().bLoadComplete and bCreatePlayTitle:
        bCreatePlayTitle = False
        CreatePLPlayerTitle(pchEffect, pchBone)

    UpdateDBSMark()

class Anonymous:  # namespace (namespaces are just classes if you squint)
    class eDBS_MARK_TYPE(IntEnum):
        DBS_MARK_NONE = auto()
        DBS_MARK_ALLY = auto()  #/< avatar and party members
        DBS_MARK_ENEMY = auto()

def UpdateDBSMark(self) -> None:
    byType = DBS_MARK_NONE

    uiClassId = m_pSobObj.GetClassID()
    if (uiClassId == SLCLASS_AVATAR or uiClassId == SLCLASS_PLAYER) and m_pPLCharacter.GetCharScheduleResInfo().bLoadComplete:
        pPlayerAttr = CNtlSobPlayerAttr(m_pSobObj.GetSobAttr())
        if pPlayerAttr and pPlayerAttr.GetIsInDBSBattle():
            if uiClassId == SLCLASS_AVATAR or Logic_IsMyPartyMember(m_pSobObj.GetSerialID()):
                byType = DBS_MARK_ALLY
            else:
                byType = DBS_MARK_ENEMY

    if byType == m_byDBSMarkType:
        return

    DeleteDBSMark()

    if byType != DBS_MARK_NONE:
        m_pDBSMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, byType == DBS_MARK_ALLY ? "GME_Scramble_ourside_01" : "GME_Scramble_enemy_01")
        if m_pDBSMark:
            vOffset: "RwV3d" = None
            CNtlMath.MathRwV3dAssign(vOffset, 0.0, 0.0, 0.0)

            Helper_AttachWorldPos(m_pPLCharacter, m_pDBSMark, vOffset)
            m_pDBSMark.SetVisible(m_pPLCharacter.IsVisible())

    m_byDBSMarkType = byType

def DeleteDBSMark(self) -> None:
    if m_pDBSMark:
        Helper_DetachPLEntity(m_pPLCharacter, m_pDBSMark)
        GetSceneManager().DeleteEntity(m_pDBSMark)
        m_pDBSMark = None

    m_byDBSMarkType = DBS_MARK_NONE

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobFainting:
        SobFaintingEventHandler(pMsg)
    elif pMsg.Id == g_EventSobStateTransition:
        SobStateTanslation(pMsg)
    elif pMsg.Id == g_EventSobTargetSelect:
        SobTargetSelectEventHandler(pMsg)
    elif pMsg.Id == g_EventSobAttackSelect:
        SobAttackSelectEventHandler(pMsg)
    elif pMsg.Id == g_EventSobTargetSelectRelease:
        SobTargetSelectReleaseEventHandler(pMsg)
    elif pMsg.Id == g_EventSobAttackMarkRelease:
        SobAttackMarkReleaseEventHandler(pMsg)
    elif pMsg.Id == g_EventQuestMark:
        SobQuestMark(pMsg)
    elif pMsg.Id == g_EventDirectionNfy or pMsg.Id == g_EventTMQCleintState or pMsg.Id == g_EventWorldChange:
        SobDirectionNfy(pMsg)
    elif pMsg.Id == g_EventShareTargetSelect:
        SobShareTargetSelectHandler(pMsg)
    elif pMsg.Id == g_EventShareTargetRelease:
        SobShareTargetReleaseHandler(pMsg)
    elif pMsg.Id == g_EventTenkaichiMarking:
        SobTenkaichiMarkingHandler(pMsg)
    elif pMsg.Id == g_EventSobEventTitleEffect:
        SobTitleEffectHandler(pMsg)
    elif pMsg.Id == g_EventSobTargetMarkSelect:
        CreateTargetMarkingMark()
    elif pMsg.Id == g_EventSobTargetMarkRelease:
        DeleteTargetMarkingMark()
    elif pMsg.Id == g_EventTransform or pMsg.Id == g_EventMobTransform or pMsg.Id == g_EventSobSkillAction or pMsg.Id == g_EventAnimHit or pMsg.Id == g_EventTransformCandy or pMsg.Id == g_EventTransformRollingAttack or pMsg.Id == g_EventSobChangeAdult or pMsg.Id == g_EventCinematicScale:
        if not m_pProxyTransform:
            m_pProxyTransform = NTL_NEW CNtlSobCharProxyTransform(m_pSobObj, m_pPLCharacter)

        m_pProxyTransform.HandleEvents(pMsg)
    #	else if(pMsg.Id == g_EventSobWarMode)

def SobFaintingEventHandler(self, pMsg) -> None:
    DeletePLTargetMark()
    DeletePLAttackMark()

    # Remove the World Martial Arts Tournament championship mark
    if m_pTenkaichiMark:
        m_pTenkaichiMark.SetVisible(False)


def SobStateTanslation(self, pMsg) -> None:
    pData = pMsg.pData
    if pData.uiTransState == NTL_FSMSID_IDLE:
        # If he dies and comes back alive, he will reappear the first ball of the world.
        if m_pTenkaichiMark and not m_pTenkaichiMark.IsVisible():
            m_pTenkaichiMark.SetVisible(True)

def SobTargetSelectEventHandler(self, pMsg) -> None:
    pSobTargetSelect = SNtlEventSobTargetSelect( pMsg.pData )
    if m_pSobObj.GetSerialID() == pSobTargetSelect.hSerialId:
        CreatePLTargetMark()

def SobAttackSelectEventHandler(self, pMsg) -> None:
    pSobAttackSelect = SNtlEventSobAttackSelect( pMsg.pData )
    if m_pSobObj.GetSerialID() == pSobAttackSelect.hSerialId:
        CreatePLAttackMark()

def SobTargetSelectReleaseEventHandler(self, pMsg) -> None:
    DeletePLTargetMark()
    DeletePLAttackMark()

def SobAttackMarkReleaseEventHandler(self, pMsg) -> None:
    DeletePLAttackMark()

    if m_pTargetMark == None:
        CreatePLTargetMark()

def SobQuestMark(self, pMsg) -> None:
    pQuestMark = SNtlEventQuestMark( pMsg.pData )
    if pQuestMark.byMarkType == EQuestMarkNew:
        CreatePLQuestMark(NTL_VID_QUEST_MARK_NEW)
    elif pQuestMark.byMarkType == EQuestMarkProgress:
        CreatePLQuestMark(NTL_VID_QUEST_MARK_PROGRESS)
    elif pQuestMark.byMarkType == EQuestMarkReward:
        CreatePLQuestMark(NTL_VID_QUEST_MARK_REWARD)
    elif pQuestMark.byMarkType == EQuestMarkVisit:
        CreatePLQuestMark(NTL_VID_QUEST_MARK_VISIT)
    else:
        DeletePLQuestMark()


def CreatePLShadowDecal(self) -> None:
    if not m_bShadowRender or m_pShadowDecal:
        return

    fVariScale = 1.0
    pActor = CNtlSobActor( m_pSobObj )
    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr( pActor.GetSobAttr() )
        if pMoveableAttr:
            fVariScale = pMoveableAttr.GetScale()

    fModelWidth = m_pPLCharacter.GetWidth()
    fModelDepth = m_pPLCharacter.GetDepth()

    fShadowWeightScale: "RwReal" = None

    if fModelWidth > fModelDepth:
        fShadowWeightScale = fModelDepth / fModelWidth
    else:
        fShadowWeightScale = fModelWidth / fModelDepth

    fShadowWeightScale = 1.0 + 2.0*fShadowWeightScale

    m_fDefShadowScale = fVariScale * fShadowWeightScale*(fModelWidth + fModelDepth)/2.0

    # If it's too large, apply/enforce a limit.
    if m_fDefShadowScale > 10.0:
        m_fDefShadowScale = 10.0

    # shadow decal
    param: "SPLDecalCreateParam" = None
    param.fIntersectionRadius = 3.0
    param.fScale = m_fDefShadowScale
    param.fVisibleSquaredDist = 1600.0
    param.pTexName = "shadow.dds"
    param.pTexPath = ".\\texture\\effect\\"
    param.fYOffset = 0.01  # The terrain Decal is 0.1f. To render shadows above the terrain decal, we offset it (raise it) a bit more.
    param.eDecalType = DECAL_TERRAIN

    if m_bShadowCreate:
        m_pShadowDecal = CNtlPLDecal(GetSceneManager().CreateEntity(PLENTITY_DECAL, "NULL", param))
        NTL_ASSERT(m_pShadowDecal, "CNtlSobCharProxy::CreatePLShadowDecal")

        # Color settings
        clrShadow: "RwRGBA" = None
        GetSceneManager().GetWorldShadowColor(m_pPLCharacter.GetPosition(), clrShadow)
        clrShadow.red = (clrShadow.red * DECAL_RATIO)
        clrShadow.green = (clrShadow.green * DECAL_RATIO)
        clrShadow.blue = (clrShadow.blue * DECAL_RATIO)
        m_pShadowDecal.SetAlphaBlend(True, rwBLENDSRCALPHA, rwBLENDINVSRCALPHA)
        m_pShadowDecal.SetColor(clrShadow.red, clrShadow.green, clrShadow.blue)

def DeletePLShadowDecal(self) -> None:
    if m_pShadowDecal:
        m_pPLCharacter.Detach(m_pShadowDecal)
        GetSceneManager().DeleteEntity(m_pShadowDecal)
        m_pShadowDecal = None

def CreatePLPlayerName(self) -> None:
    pSobActor = CNtlSobActor( m_pSobObj )
    if not (pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE):
        return

    pSobAttr = m_pSobObj.GetSobAttr()
    pSobLifeAttr = CNtlSobLifeAttr( pSobAttr )
    if not pSobLifeAttr.IsNameCreate():
        return

    pName = pSobLifeAttr.GetName()
    color = pSobLifeAttr.GetNameColor()

    NTL_ASSERT(m_pPlayerName == None, "CNtlSobCharDecorationProxy::CreatePLPlayerName : player name is not null !!!")

    if pSobActor.GetClassID() == SLCLASS_AVATAR or pSobActor.GetClassID() == SLCLASS_PLAYER:
        pSobPlayer = CNtlSobPlayer( pSobActor )
        pSobPlayerAttr = CNtlSobPlayerAttr(pSobPlayer.GetSobAttr())

        m_pPlayerName = Helper_CreatePlayerName(None, color, pName, NTL_GUILD_NAME_COLOR, pSobPlayer.GetGuildName(), m_pEmblemFactor, NTL_TITLE_NAME_COLOR, pSobPlayerAttr.GetInvisibleTitleNameFlag() == True ? None : pSobPlayerAttr.GetTitleName())
    else:
        m_pPlayerName = Helper_CreatePlayerName(None, color, pName)

    m_fNameHeightOffset = m_pPLCharacter.GetHeight() + NTL_NAMEBOX_OFFSET
    m_pPlayerName.SetSerialID(m_pSobObj.GetSerialID())
    m_pPlayerName.SetVisible(False)

def DeletePLPlayerName(self) -> None:
    if m_pPlayerName:
        GetSceneManager().DeleteEntity(m_pPlayerName)
        m_pPlayerName = None

def CreatePLPlayerTitle(self, pEffectKey, pBoneKey) -> None:
    if m_pTitleEffect:
        DeletePLPlayerTitle()

    pSobActor = CNtlSobActor(m_pSobObj)
    pSobAttr = m_pSobObj.GetSobAttr()

    if pSobActor.GetClassID() == SLCLASS_AVATAR or pSobActor.GetClassID() == SLCLASS_PLAYER:
        if m_pPLCharacter.GetBoneByName(pBoneKey):
            m_pTitleEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pEffectKey)
            if m_pTitleEffect:
                pAvatarAttr = pSobAttr

                race = pAvatarAttr.GetRace()
                adult = pAvatarAttr.IsAdult()
                gender = pAvatarAttr.GetGender()

                str sRace, sAdult, sGender

                if race == RACE_HUMAN:
                    sRace = "HUMAN"
                elif race == RACE_NAMEK:
                    sRace = "NAMEK"
                else:
                    sRace = "MAJIN"
                if gender == GENDER_MALE:
                    sGender = "MALE"
                elif gender == GENDER_FEMALE:
                    sGender = "FEMALE"
                else:
                    sGender = "ONESEX"
                sAdult = adult ? "1" : "0"

                XMLDoc: "CNtlXMLDoc" = None

                if not XMLDoc.Create():
                    NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), !XMLDoc.Create()\n")
                    return

                if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_SCRIPT:
                    pPackBuffer = None
                    iPackSize = 0

                    GetNtlResourcePackManager().LoadScript(".\\script\\titleeffect.xml", (void**)&pPackBuffer, iPackSize)
                    if pPackBuffer:
                        pTempBuffer = NTL_NEW BYTE[iPackSize + 1]
                        memcpy(pTempBuffer, pPackBuffer, iPackSize)
                        pTempBuffer[iPackSize] = '\0'

                        if not XMLDoc.LoadXML(pTempBuffer):
                            XMLDoc.Destroy()
                            NTL_ARRAY_DELETE(pTempBuffer)
                            NTL_ARRAY_DELETE(pPackBuffer)
                            NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), !XMLDoc.Load(\".\\script\\titleeffect.xml\")\n")
                            return
                        NTL_ARRAY_DELETE(pTempBuffer)
                        NTL_ARRAY_DELETE(pPackBuffer)
                else:
                    if not XMLDoc.Load(".\\script\\titleeffect.xml"):
                        XMLDoc.Destroy()
                        NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), !XMLDoc.Load(\".\\script\\titleeffect.xml\")\n")
                        return

                pItemPropertyNodeList = XMLDoc.SelectNodeList((char*)"effectdataproperty")
                if pItemPropertyNodeList == None:
                    NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), pItemPropertyNodeList == NULL")
                    return
                szOffsetX = [ 0, ]
                szOffsetY = [ 0, ]
                szOffsetZ = [ 0, ]
                szScale = [ 0, ]
                szAttachType = [ 0, ]

                itemPropertyCount = 0
                pItemPropertyNodeList.get_length(itemPropertyCount)
                for i in range(0, itemPropertyCount):
                    pItemPropertyNode = None
                    pItemPropertyNodeList.get_item(i, pItemPropertyNode)
                    if pItemPropertyNode:
                        pLMPNodeList = None
                        pItemPropertyNode.selectNodes(L"titleeffect", pLMPNodeList)
                        if pLMPNodeList == None:
                            NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), pLMPNodeList == NULL")
                            return

                        if pLMPNodeList:
                            LMPTypeCount = 0
                            pLMPNodeList.get_length(LMPTypeCount)
                            for m in range(0, LMPTypeCount):
                                pLMPTypeNode = None
                                pLMPNodeList.get_item(m, pLMPTypeNode)
                                if pLMPTypeNode:
                                    sLMPName = [ 0, ]
                                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "name", sLMPName, len(sLMPName)):
                                        NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), !XMLDoc.GetTextWithAttributeName(pLMPTypeNode, ""name"", sLMPName, sizeof(sLMPName))")
                                        return

                                    if strcmp(sLMPName, m_pTitleEffect.GetName()) != 0:
                                        continue
                                    pTypeNode = None
                                    pTypeNodeList = None

                                    pLMPTypeNode.selectNodes(L"effect_element", pTypeNodeList)

                                    if pTypeNodeList:
                                        dataCount = 0
                                        pTypeNodeList.get_length(dataCount)
                                        for t in range(0, dataCount):
                                            pDataNode = None
                                            pTypeNodeList.get_item(t, pDataNode)
                                            szRace = [ 0, ]
                                            szGender = [ 0, ]
                                            szAdult = [ 0, ]

                                            if not XMLDoc.GetTextWithAttributeName(pDataNode, "race", szRace, len(szRace)):
                                                NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), !XMLDoc.GetTextWithAttributeName(pDataNode,""race"", szType, sizeof(szType))")
                                                return
                                            if not XMLDoc.GetTextWithAttributeName(pDataNode, "gender", szGender, len(szGender)):
                                                NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), !XMLDoc.GetTextWithAttributeName(pDataNode,""gender"", szType, sizeof(szType))")
                                                return
                                            if not XMLDoc.GetTextWithAttributeName(pDataNode, "adult", szAdult, len(szAdult)):
                                                NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), !XMLDoc.GetTextWithAttributeName(pDataNode,""adult"", szType, sizeof(szType))")
                                                return

                                            if strcmp(szRace, sRace.c_str()) != 0 or strcmp(szGender, sGender.c_str()) != 0 or strcmp(szAdult, sAdult.c_str()) != 0:
                                                continue

                                            if not XMLDoc.GetTextWithAttributeName(pDataNode, "attach_type", szAttachType, len(szAttachType)):
                                                NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), !XMLDoc.GetTextWithAttributeName(pDataNode,""attach_type"", szType, sizeof(szType))")
                                                return

                                            if not XMLDoc.GetTextWithAttributeName(pDataNode, "offset_x", szOffsetX, len(szOffsetX)):
                                                NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), !XMLDoc.GetTextWithAttributeName(pDataNode,""offset_x"", szType, sizeof(szType))")
                                                return
                                            if not XMLDoc.GetTextWithAttributeName(pDataNode, "offset_y", szOffsetY, len(szOffsetY)):
                                                NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), !XMLDoc.GetTextWithAttributeName(pDataNode,""offset_y"", szType, sizeof(szType))")
                                                return
                                            if not XMLDoc.GetTextWithAttributeName(pDataNode, "offset_z", szOffsetZ, len(szOffsetZ)):
                                                NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), !XMLDoc.GetTextWithAttributeName(pDataNode,""offset_z"", szType, sizeof(szType))")
                                                return
                                            if not XMLDoc.GetTextWithAttributeName(pDataNode, "scale", szScale, len(szScale)):
                                                NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), !XMLDoc.GetTextWithAttributeName(pDataNode,""scale"", szType, sizeof(szType))")
                                                return
                                            break

                XMLDoc.Destroy()

                #DBO_WARNING_MESSAGE("x:" << szOffsetX << " y:" << szOffsetY << " z:" << szOffsetZ << " sc:" << szScale);
                offset: "RwV3d" = None
                offset.x = atof(szOffsetX)
                offset.y = atof(szOffsetY)
                offset.z = atof(szOffsetZ)

                scale: "RwV3d" = None
                scale.x = scale.y = scale.z = atof(szScale)

                if strcmp(szAttachType, "ATTACH_WORLD_POS") == 0:
                    m_pTitleEffect.SetPosition(m_pSobObj.GetSobProxy().GetPosition())
                    m_pTitleEffect.SetDirection(m_pPLCharacter.GetDirection())
                    m_pTitleEffect.SetScale(atof(szScale))
                    Helper_AttachWorldPos(m_pPLCharacter, m_pTitleEffect, offset)
                elif strcmp(szAttachType, "ATTACH_BONE") == 0:
                    Helper_AttachBone(m_pPLCharacter, m_pTitleEffect, pBoneKey, offset, scale)

                m_pTitleEffect.SetSerialID(m_pSobObj.GetSerialID())
                m_pTitleEffect.SetVisible(True)

        else:
            bCreatePlayTitle = True
    else:

        return

def DeletePLPlayerTitle(self) -> None:
    if m_pTitleEffect:
        Helper_DetachPLEntity(m_pPLCharacter, m_pTitleEffect)
        GetSceneManager().DeleteEntity(m_pTitleEffect)
        m_pTitleEffect = None

def CreatePLAttackMark(self) -> None:
    DeletePLTargetMark()

    if m_pShareTargetMark and m_pShareTargetMark.IsShareTargeting():
        # If shared target setting is enabled, the normal mark does not appear.
        CreateShareTargetMark(m_pShareTargetMark.GetSlot(), CNtlShareTargetMark.SHARE_TARGET_ATTACK)
        return

    if m_pAttackMark == None:
        m_pAttackMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_ATTACK)
        vOffset: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vOffset, 0.0, m_pPLCharacter.GetHeight() + NTL_ATTACK_MARK_OFFSET, 0.0)
        Helper_AttachWorldPos(m_pPLCharacter, m_pAttackMark, vOffset)

        m_pAttackMark02 = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_ATTACK_02)
        fScale = max(m_pPLCharacter.GetWidth(), m_pPLCharacter.GetHeight())
        if fScale >= 2.0:
            m_pAttackMark02.SetScale(fScale * 0.5)

        Helper_AttachWorldPos(m_pPLCharacter, m_pAttackMark02)

def DeletePLAttackMark(self) -> None:
    if m_pAttackMark:
        if m_pShareTargetMark and m_pShareTargetMark.IsShareTargeting():
            m_pShareTargetMark.CreateShareTargetMark(m_pShareTargetMark.GetSlot(), CNtlShareTargetMark.SHARE_TARGET_NORMAL)

        Helper_DetachPLEntity(m_pPLCharacter, m_pAttackMark)
        GetSceneManager().DeleteEntity(m_pAttackMark)
        m_pAttackMark = None

        Helper_DetachPLEntity(m_pPLCharacter, m_pAttackMark02)
        GetSceneManager().DeleteEntity(m_pAttackMark02)
        m_pAttackMark02 = None

def CreatePLTargetMark(self) -> None:
    DeletePLAttackMark()

    if m_pShareTargetMark and m_pShareTargetMark.IsShareTargeting():
        # If shared target setting is enabled, the normal mark does not appear.
        CreateShareTargetMark(m_pShareTargetMark.GetSlot(), CNtlShareTargetMark.SHARE_TARGET_TARGET)
        return

    if m_pTargetMark == None:
        m_pTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_TARGET)
        vOffset: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vOffset, 0.0, m_pPLCharacter.GetHeight() + NTL_TARGET_MARK_OFFSET, 0.0)
        Helper_AttachWorldPos(m_pPLCharacter, m_pTargetMark, vOffset)

        if not IsNotCreateDecalMark():
            m_pTargetMark02 = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_TARGET_02)
            fScale = max(m_pPLCharacter.GetWidth(), m_pPLCharacter.GetHeight())
            if fScale >= 2.0:
                m_pTargetMark02.SetScale(fScale * 0.5)
            Helper_AttachWorldPosHeight(m_pPLCharacter, m_pTargetMark02)

def DeletePLTargetMark(self) -> None:
    if m_pShareTargetMark and m_pShareTargetMark.IsShareTargeting():
        m_pShareTargetMark.CreateShareTargetMark(m_pShareTargetMark.GetSlot(), CNtlShareTargetMark.SHARE_TARGET_NORMAL)
    elif m_pTargetMark:
        if m_pTargetMark:
            Helper_DetachPLEntity(m_pPLCharacter, m_pTargetMark)
            GetSceneManager().DeleteEntity(m_pTargetMark)
            m_pTargetMark = None
        if m_pTargetMark02:
            Helper_DetachPLEntity(m_pPLCharacter, m_pTargetMark02)
            GetSceneManager().DeleteEntity(m_pTargetMark02)
            m_pTargetMark02 = None

def CreatePLQuestMark(self, pKey) -> None:
    DeletePLQuestMark()

    fHeight = m_pPLCharacter.GetHeight()

    if m_pQuestMark == None:
        m_pQuestMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pKey)
        vOffset: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vOffset, 0.0, fHeight+NTL_QUEST_MARK_OFFSET, 0.0)
        Helper_AttachWorldPos(m_pPLCharacter, m_pQuestMark, vOffset)

def DeletePLQuestMark(self) -> None:
    if m_pQuestMark:
        Helper_DetachPLEntity(m_pPLCharacter, m_pQuestMark)
        GetSceneManager().DeleteEntity(m_pQuestMark)
        m_pQuestMark = None

def AddWorld(self) -> None:
    if m_pProxyTransform:
        m_pProxyTransform.AddWorld()

def RemoveWorld(self) -> None:
    if m_pProxyTransform:
        m_pProxyTransform.RemoveWorld()

def SetAlpha(self, byAlpha) -> None:
    if m_pShadowDecal:
        m_pShadowDecal.SetAlpha(byAlpha)

    if m_pPlayerName:
        m_pPlayerName.SetAlpha(byAlpha)

    if m_pTargetMark:
        m_pTargetMark.SetAlpha(byAlpha)
    if m_pTargetMark02:
        m_pTargetMark02.SetAlpha(byAlpha)

    if m_pAttackMark:
        m_pAttackMark.SetAlpha(byAlpha)
        m_pAttackMark02.SetAlpha(byAlpha)

def SetColor(self, byRed, byGreen, byBlue) -> None:
    if m_pShadowDecal:
        m_pShadowDecal.SetColor(byRed, byGreen, byBlue)

    if m_pPlayerName:
        m_pPlayerName.SetColor(byRed, byGreen, byBlue)

    if m_pTargetMark:
        m_pTargetMark.SetColor(byRed, byGreen, byBlue)
    if m_pTargetMark02:
        m_pTargetMark02.SetColor(byRed, byGreen, byBlue)

    if m_pAttackMark:
        m_pAttackMark.SetColor(byRed, byGreen, byBlue)
        m_pAttackMark02.SetColor(byRed, byGreen, byBlue)

def SetVisible(self, bEnable) -> None:
    if m_pShadowDecal:
        m_pShadowDecal.SetVisible(bEnable)

    if m_pPlayerName and m_pPlayerName.IsEnablePlayerNameVisible():
        m_pPlayerName.SetVisible(bEnable)

    if m_pTargetMark:
        m_pTargetMark.SetVisible(bEnable)
    if m_pTargetMark02:
        m_pTargetMark02.SetVisible(bEnable)

    if m_pAttackMark:
        m_pAttackMark.SetVisible(bEnable)
        m_pAttackMark02.SetVisible(bEnable)

def SetScale(self, fScale) -> None:
    # player name
    if m_pPlayerName:
        Helper_DetachPLEntity(m_pPLCharacter, m_pPlayerName)

        vOffset: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vOffset, 0.0, m_pPLCharacter.GetHeight()+NTL_NAMEBOX_OFFSET, 0.0)
        Helper_AttachWorldPos(m_pPLCharacter, m_pPlayerName, vOffset)

    # character target mark
    if m_pTargetMark:
        DeletePLTargetMark()
        CreatePLTargetMark()

    # character attack mark
    if m_pAttackMark:
        DeletePLAttackMark()
        CreatePLAttackMark()

    # Shadow
    if m_pShadowDecal:
        m_pShadowDecal.SetScale(m_fDefShadowScale * fScale)

def SetShadowOnOff(self, bOnOff) -> None:
    if bOnOff:
        if m_bShadowCreate and m_pShadowDecal == None:
            CreatePLShadowDecal()
    else:
        if m_pShadowDecal:
            DeletePLShadowDecal()

def EnablePlayerNameVisible(self, bVisible) -> None:
    # if(m_pPlayerName)
    # m_pPlayerName->SetVisible(bVisible);
    #
    # m_bNameVisible = bVisible;
    if m_pPlayerName:
        m_pPlayerName.EnablePlayerNameVisible( bVisible )

def CreateWeightElapsedController(self, fLifeTime, fWeightValue) -> None:
    if m_pShadowDecal:
        m_pShadowDecal.CreateWeightElapsedController(fLifeTime, fWeightValue)

    if m_pPlayerName:
        m_pPlayerName.CreateWeightElapsedController(fLifeTime, fWeightValue)

    if m_pTargetMark:
        m_pTargetMark.CreateWeightElapsedController(fLifeTime, fWeightValue)
    if m_pTargetMark02:
        m_pTargetMark02.CreateWeightElapsedController(fLifeTime, fWeightValue)

    if m_pAttackMark:
        m_pAttackMark.CreateWeightElapsedController(fLifeTime, fWeightValue)
        m_pAttackMark02.CreateWeightElapsedController(fLifeTime, fWeightValue)

def DeleteWeightElapsedController(self) -> None:
    if m_pShadowDecal:
        m_pShadowDecal.DeleteWeightElapsedController()

    if m_pPlayerName:
        m_pPlayerName.DeleteWeightElapsedController()

    if m_pTargetMark:
        m_pTargetMark.DeleteWeightElapsedController()
    if m_pTargetMark02:
        m_pTargetMark02.DeleteWeightElapsedController()

    if m_pAttackMark:
        m_pAttackMark.DeleteWeightElapsedController()
        m_pAttackMark02.DeleteWeightElapsedController()


def DetachConvertClassEquipItem(self) -> None:
    # shadow decal
    if m_pShadowDecal:
        Helper_DetachPLEntity(m_pPLCharacter, m_pShadowDecal)

    # player name
    if m_pPlayerName:
        Helper_DetachPLEntity(m_pPLCharacter, m_pPlayerName)

    # character target mark
    if m_pTargetMark:
        Helper_DetachPLEntity(m_pPLCharacter, m_pTargetMark)
    if m_pTargetMark02:
        Helper_DetachPLEntity(m_pPLCharacter, m_pTargetMark02)

    # character attack mark
    if m_pAttackMark:
        Helper_DetachPLEntity(m_pPLCharacter, m_pAttackMark)
        Helper_DetachPLEntity(m_pPLCharacter, m_pAttackMark02)

    # character quest mark
    if m_pQuestMark:
        Helper_DetachPLEntity(m_pPLCharacter, m_pQuestMark)

    # player title effect
    if m_pTitleEffect:
        Helper_DetachPLEntity(m_pPLCharacter, m_pTitleEffect)

def AttachConvertClassEquipItem(self, pPLCharacter) -> None:
    m_pPLCharacter = pPLCharacter

    # shadow decal
    if m_pShadowDecal:
        Helper_AttachWorldPosHeight(m_pPLCharacter, m_pShadowDecal)

    # player name
    if m_pPlayerName:
        vOffset: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vOffset, 0.0, m_pPLCharacter.GetHeight()+NTL_NAMEBOX_OFFSET, 0.0)
        Helper_AttachWorldPos(m_pPLCharacter, m_pPlayerName, vOffset)

    # character target mark
    if m_pTargetMark:
        DeletePLTargetMark()
        CreatePLTargetMark()

    # character attack mark
    if m_pAttackMark:
        DeletePLAttackMark()
        CreatePLAttackMark()

    # character quest mark
    if m_pQuestMark:
        vOffset: "RwV3d" = None
        fHeight = m_pPLCharacter.GetHeight()
        CNtlMath.MathRwV3dAssign(vOffset, 0.0, fHeight+NTL_QUEST_MARK_OFFSET, 0.0)
        Helper_AttachWorldPos(m_pPLCharacter, m_pQuestMark, vOffset)

    # Direction Indicate
    if m_pDBODirectorIndicate:
        m_pDBODirectorIndicate.SetCharacter(m_pPLCharacter)

    # Transform
    if m_pProxyTransform:
        m_pProxyTransform.SetActor(m_pSobObj, m_pPLCharacter)

    # player title effect
    if m_pTitleEffect:
        DeletePLPlayerTitle()
        CreatePLPlayerTitle(pchEffect, pchBone)

def SetNameColor(self, pwcName, nameColor, pwcGuildName, guildColor, pwcTitleName, titlecolor) -> None:
    if m_pPlayerName:
        m_pPlayerName.SetNameColor(pwcName, nameColor, pwcGuildName, guildColor, m_pEmblemFactor, pwcTitleName, titlecolor)

def SetNickNameColor(self, pwcNickName, nickNameColor) -> None:
    if m_pPlayerName:
        m_pPlayerName.SetNickNameColor(pwcNickName, nickNameColor)

def GetPLPlayerName(self) -> "CNtlPLPlayerName":
    return m_pPlayerName

def UpdatePlayerNamePosition(self, vPos, fNewHeight=0.0*/) -> None:
    if m_pPlayerName:
        RwV3dAssignMacro( m_vNamePos, vPos )

        if fNewHeight == 0.0:
            m_vNamePos.y += m_fNameHeightOffset
        else:
            m_vNamePos.y += fNewHeight + NTL_NAMEBOX_OFFSET

        m_pPlayerName.SetPosition( m_vNamePos )

def GetEmblemFactor(self) -> "sEmblemFactor":
    return m_pEmblemFactor

def SetEmblemFactor(self, byTypeA, byTypeAColor, byTypeB, byTypeBColor, byTypeC, byTypeCColor) -> None:
    m_pEmblemFactor.byTypeA = byTypeA
    m_pEmblemFactor.byTypeB = byTypeB
    m_pEmblemFactor.byTypeC = byTypeC
    m_pEmblemFactor.byTypeAColor = byTypeAColor
    m_pEmblemFactor.byTypeBColor = byTypeBColor
    m_pEmblemFactor.byTypeCColor = byTypeCColor

def CreateDirectorIndicate(self) -> None:
    if not m_pDBODirectorIndicate:
        m_pDBODirectorIndicate = NTL_NEW CDBODirectorIndicate(m_pPLCharacter)
        m_pDBODirectorIndicate.Create()
def DeleteDirectorIndicate(self) -> None:
    NTL_DELETE(m_pDBODirectorIndicate)

def SobDirectionNfy(self, pMsg) -> None:
    CreateDirectorIndicate()
    m_pDBODirectorIndicate.HandleEvents(pMsg)

def ResourceLoadComplete(self, bVisible) -> None:
    if None != m_pPlayerName:
        if m_pPlayerName.IsEnablePlayerNameVisible():
            m_pPlayerName.SetVisible(bVisible)

        # If m_bNameVisible is FALSE, but m_pPlayerName is currently set to SetVisible(TRUE), make it invisible.
        if not m_pPlayerName.IsEnablePlayerNameVisible() and m_pPlayerName.IsVisible():
            m_pPlayerName.SetVisible(False)

    m_bResLoaded = True
    m_bResLoadComplete = True

def ChangePLShadowDecal(self) -> None:
    if not m_pPLCharacter or not m_pShadowDecal:
        return

    color: "RwRGBA" = None
    GetSceneManager().GetWorldShadowColor(m_pPLCharacter.GetPosition(), color)
    color.red = (color.red * DECAL_RATIO)
    color.green = (color.green * DECAL_RATIO)
    color.blue = (color.blue * DECAL_RATIO)
    m_pShadowDecal.SetColor(color.red, color.green, color.blue)

def AttachRPBonusEffect(self) -> "RwBool":
    if not m_vecRPBonusEffect.empty():
        return False

    # List of bones to which the RP Bonus (effect/attachment) will be attached
    strBoneList1 = [None] * 7  # was str[7]
    strBoneList2: "str" = None
    strBoneList1[0] = "Bip01 Head"
    strBoneList1[1] = "Bip01 L Calf"
    strBoneList1[2] = "Bip01 R Calf"
    strBoneList1[3] = "Bip01 L Forearm"
    strBoneList1[4] = "Bip01 R Forearm"
    strBoneList1[5] = "Bip01 L Foot"
    strBoneList1[6] = "Bip01 R Foot"
    strBoneList2 = "Bip01 Pelvis"

    pEffect: "CNtlInstanceEffect" = None
    for i in range(0, 7):
        if m_pPLCharacter.GetBoneByName(strBoneList1[i].c_str()):
            pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_RPBOUNS_SMALL)
            if pEffect:
                m_pPLCharacter.AttachBone(pEffect, strBoneList1[i].c_str())
                m_vecRPBonusEffect.push_back(pEffect)

    if m_pPLCharacter.GetBoneByName(strBoneList2.c_str()):  # 큰 占쏙옙占쏙옙트
        pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_RPBONUS_BIG)
        if pEffect:
            m_pPLCharacter.AttachBone(pEffect, strBoneList2.c_str())
            m_vecRPBonusEffect.push_back(pEffect)

    return True

def DetachRPBonusEffect(self) -> "RwBool":
    if m_vecRPBonusEffect.empty():
        return False

    for each(CNtlInstanceEffect* pEffect in m_vecRPBonusEffect)
        pEffect.Finish()

    m_vecRPBonusEffect.clear()

    return True

def CreateGuardEffect(self, pKey) -> None:
    DeleteGuardEffect()

    m_pGuardEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pKey)
    if m_pGuardEffect:
        m_pGuardEffect.SetPosition(m_pPLCharacter.GetPosition())
        m_pGuardEffect.SetDirection(m_pPLCharacter.GetDirection())
        m_pGuardEffect.SetScale(m_pPLCharacter.GetScale())
        m_pPLCharacter.AttachBone(m_pGuardEffect, "nullroot")

        m_pRpGuardGroundEffect = CreateAttachedGroundEffect(pKey, NTL_VID_GUARD_PURPLE, NTL_VID_GUARD_REDT, m_pRpGuardPostGroundKey)

def DeleteGuardEffect(self, bPostEffect=False */) -> None:
    if m_pGuardEffect:
        GetSceneManager().DeleteEntity(m_pGuardEffect)
        m_pGuardEffect = None
    if m_pRpGuardGroundEffect:
        GetSceneManager().DeleteEntity(m_pRpGuardGroundEffect)
        m_pRpGuardGroundEffect = None

        if bPostEffect:
            CreatePostGroundEffect(m_pRpGuardPostGroundKey)

def CreateRpChargeEffect(self, pKey) -> None:
    DeleteRpChargeEffect()

    m_pRpChargeEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pKey)

    if m_pRpChargeEffect:
        m_pRpChargeEffect.SetPosition(m_pSobObj.GetSobProxy().GetPosition())
        m_pRpChargeEffect.SetScale(m_pPLCharacter.GetScale())
        m_pPLCharacter.AttachBone(m_pRpChargeEffect, "nullroot")

        m_pRpChargeGroundEffect = CreateAttachedGroundEffect(pKey, NTL_VID_RP_CHARGE_PURPLE, NTL_VID_RP_CHARGE_REDT, m_pRpChargePostGroundKey)

def DeleteRpChargeEffect(self, bPostEffect=False */) -> None:
    if m_pRpChargeEffect:
        GetSceneManager().DeleteEntity(m_pRpChargeEffect)
        m_pRpChargeEffect = None
    if m_pRpChargeGroundEffect:
        GetSceneManager().DeleteEntity(m_pRpChargeGroundEffect)
        m_pRpChargeGroundEffect = None

        if bPostEffect:
            CreatePostGroundEffect(m_pRpChargePostGroundKey)

            # tw: the purple charge also ends with a spark (ATTACH_BONE nullroot, attach scale 1 so the sparks spread around the model instead of collapsing at the feet)
            if m_pRpChargePostGroundKey and strcmp(m_pRpChargePostGroundKey, NTL_VID_GROUND_EFFECT_BIG_POST) == 0:
                (m_pSobObj.GetSobProxy()).CreatePLChildEffect(NTL_VID_RP_CHARGE_POST_SPARK, "nullroot", ZeroAxis, False, 1.0)

def CreateShareTargetMark(self, bySlot, type) -> None:
    if not m_pShareTargetMark:
        m_pShareTargetMark = NTL_NEW CNtlShareTargetMark(m_pSobObj)

    m_pShareTargetMark.CreateShareTargetMark(bySlot, type)

def DeleteShareTargetMark(self) -> None:
    if not m_pShareTargetMark:
        return

    m_pShareTargetMark.DeleteShareTargetMark()


def CreateTenkaichiMark(self, byType) -> None:
    DeleteTenkaichiMark()

    #by daneos
    # switch(byType)
    # {
    # case MARKING_TYPE_BUDOKAI_WINNER01:
    # m_pTenkaichiMark = GetSceneManager()->CreateEntity(PLENTITY_EFFECT, NTL_VID_TENKAICHI_WINNNER_01);
    # break;
    # case MARKING_TYPE_BUDOKAI_WINNER02:
    # m_pTenkaichiMark = GetSceneManager()->CreateEntity(PLENTITY_EFFECT, NTL_VID_TENKAICHI_WINNNER_02);
    # break;
    # case MARKING_TYPE_BUDOKAI_WINNER03:
    # m_pTenkaichiMark = GetSceneManager()->CreateEntity(PLENTITY_EFFECT, NTL_VID_TENKAICHI_WINNNER_03);
    # break;
    # }

    if m_pTenkaichiMark:
        pass  # TODO(snake): port the rest of this
        #   Helper_AttachWorldPos(m_pPLCharacter, m_pTenkaichiMark, ZeroAxis);

def DeleteTenkaichiMark(self) -> None:
    if m_pTenkaichiMark:
        GetSceneManager().DeleteEntity(m_pTenkaichiMark)
        m_pTenkaichiMark = None

def CreateTargetMarkingMark(self) -> None:
    DeleteTargetMarkingMark()

    m_pTargetMarkingMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_TARGET_MARKING)
    if m_pTargetMarkingMark:
        vOffset = ZeroAxis
        vOffset.y = m_pSobObj.GetSobProxy().GetPLEntityHeight() * 0.7
        Helper_AttachWorldPos(m_pPLCharacter, m_pTargetMarkingMark, vOffset)

def DeleteTargetMarkingMark(self) -> None:
    if m_pTargetMarkingMark:
        GetSceneManager().DeleteEntity(m_pTargetMarkingMark)
        m_pTargetMarkingMark = None

def SobShareTargetSelectHandler(self, pMsg) -> None:
    pData = pMsg.pData
    if pData.hSerialId == m_pSobObj.GetSerialID():
        # Before deleting the existing target mark, save its current state.
        bAttackMode = m_pAttackMark ? True : False
        bTargetMode = m_pTargetMark ? True : False

        DeletePLAttackMark()
        DeletePLTargetMark()

        if bAttackMode:
            CreateShareTargetMark(pData.bySlot, CNtlShareTargetMark.SHARE_TARGET_ATTACK)
        elif bTargetMode:
            CreateShareTargetMark(pData.bySlot, CNtlShareTargetMark.SHARE_TARGET_TARGET)
        else:
            CreateShareTargetMark(pData.bySlot, CNtlShareTargetMark.SHARE_TARGET_NORMAL)


def SobShareTargetReleaseHandler(self, pMsg) -> None:
    pData = pMsg.pData
    if pData.hSerialId == m_pSobObj.GetSerialID():
        DeleteShareTargetMark()

def SobTenkaichiMarkingHandler(self, pMsg) -> None:
    pData = pMsg.pData
    if pData.hSerialId != m_pSobObj.GetSerialID():
        return

    # CreateTenkaichiMark(pData->byType);

def SobTitleEffectHandler(self, pMsg) -> None:
    pData = pMsg.pData
    if pData.hSerialId != m_pSobObj.GetSerialID():
        return

    if pData.bCreate == False:
        DeletePLPlayerTitle()
    else:
        strcpy(pchEffect, pData.pchEffect)
        strcpy(pchBone, pData.pchBone)
        CreatePLPlayerTitle(pData.pchEffect, pData.pchBone)

def IsNotCreateDecalMark(self) -> "RwBool":
    # Buses do not draw floor decals.
    return Logic_IsBus(m_pSobObj)


def SobChangeAdult(self, pPLCharacter) -> None:
    if m_pProxyTransform:
        m_pProxyTransform.SetActor(m_pSobObj, pPLCharacter)
        m_pProxyTransform.PostChangeAdult()

def CreateAttachedGroundEffect(self, pKey, pPurpleKey, pRedKey, ppPostKey) -> "CNtlPLEntity":
    pGroundKey = None
    *ppPostKey = None

    if strcmp(pKey, pPurpleKey) == 0:
        pGroundKey = NTL_VID_GROUND_EFFECT_BIG
        *ppPostKey = NTL_VID_GROUND_EFFECT_BIG_POST
    elif strcmp(pKey, pRedKey) == 0:
        pGroundKey = NTL_VID_GROUND_EFFECT_SMALL
        *ppPostKey = NTL_VID_GROUND_EFFECT_SMALL_POST
    else:
        return None

    pGroundEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pGroundKey)
    if pGroundEffect:
        pGroundEffect.SetPosition(m_pSobObj.GetSobProxy().GetPosition())
        pGroundEffect.SetScale(m_pPLCharacter.GetScale())
        m_pPLCharacter.AttachBone(pGroundEffect, "nullroot")

    return pGroundEffect

# tw (post_guard_effect / post_charging_effect): the floor effect stays where the guard/charge ended, even when moving away, and fades out by itself
def CreatePostGroundEffect(self, pKey) -> None:
    if pKey == None:
        return

    pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pKey)
    if pEffect:
        # tw (NOT_ATTACH_WORLD_POS): scale, rotate like the character, then place at the character's world position.
        # CNtlSobCharProxy does not override GetPosition (the base returns zero), so take it from the PL character.
        vPos = m_pPLCharacter.GetPosition()

        pEffect.SetScale(m_pPLCharacter.GetScale())
        pEffect.SetRotate(m_pPLCharacter.GetAngleX(), m_pPLCharacter.GetAngleY(), 0.0)
        pEffect.SetPosition(vPos)

#/////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_pPLShop = None
    m_fHeight = 1.0

def __del__(self):
    if m_pPLShop:
        GetSceneManager().DeleteEntity(m_pPLShop)
        m_pPLShop = None

def SetData(self, pSobObj, pPLCharacter) -> None:
    bLoadScheduling = GetNtlResourceManager().IsLoadScheduling()
    GetNtlResourceManager().SetLoadScheduling(False)

    vPos = pSobObj.GetPosition()
    vDir = pSobObj.GetDirection()

    sObjectParam: "SPLObjectCreateParam" = None
    sObjectParam.bLoadMap = True
    sObjectParam.pPos = vPos

    fAngleY = CNtlMath.LineToAngleY(vDir)

    m_pPLShop = GetSceneManager().CreateEntity(PLENTITY_OBJECT, NTL_VID_PRIVATESHOP, sObjectParam)
    uiFlags = m_pPLShop.GetFlags()
    m_pPLShop.SetFlags(uiFlags & ~NTL_PLEFLAG_COLLISION)

    m_pPLShop.SetSerialID(pSobObj.GetSerialID())
    m_pPLShop.SetRotate(0.0, fAngleY, 0.0)

    # width, height, depth
    pBox = m_pPLShop.GetBoundingBox()
    if pBox:
        m_fWidth = pBox.sup.x - pBox.inf.x
        m_fHeight = pBox.sup.y - pBox.inf.y
        m_fDepth = pBox.sup.z - pBox.inf.z

    GetNtlResourceManager().SetLoadScheduling(bLoadScheduling)

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def GetHeight(self) -> "RwReal":
    return m_fHeight
