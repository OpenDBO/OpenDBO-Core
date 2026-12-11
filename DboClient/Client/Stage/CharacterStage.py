# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/CharacterStage.py

Python module, lovingly hand-ported from `DboClient/Client/Stage/CharacterStage.cpp` (599 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CharacterStage import *  # noqa: F403 (it is fine)

# network
from NtlClientNet import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlEventQueue import *  # noqa: F403 (it is fine)
from NtlNetSender import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from CharSelectGui import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from CharStageState import *  # noqa: F403 (it is fine)
from NtlGameTableContainer import *  # noqa: F403 (it is fine)

# shared
from PCTable import *  # noqa: F403 (it is fine)
from NewbieTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)

def __init__(self, pStageName):
    super().__init__()  # was a C++ initializer list: CNtlStage(pStageName)
    ,m_pState(None)
,m_pWorldEntity(None)
,m_pAvatar(None)
,m_pObjectEntity(None)
,m_pLtAmbient(None)
,m_pLtDirectional(None)
,m_pSkyEntity(None)
,m_pGuiGroup(None)
,m_bWorldAddCamera(False)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    pass  # TODO(snake): port the rest of this

def Create(self) -> "bool":
    NTL_FUNCTION("CCharacterStage::Create" )

    # event link
    LinkMsg(g_EventUpdateTick)
    LinkMsg(g_EventCharMake)
    LinkMsg(g_EventLobbyMessage)
    LinkMsg(g_EventCharStageStateEnter)

    # state create
    m_pState = NTL_NEW CCharStageState

    #Create World
    sCreateParam: "SPLDummyWorldCreateParam" = None
    sCreateParam.bb.inf.x = -1000.0
    sCreateParam.bb.inf.y = -1000.0
    sCreateParam.bb.inf.z = -1000.0
    sCreateParam.bb.sup.x = sCreateParam.bb.sup.y = sCreateParam.bb.sup.z = 1000.0
    m_pWorldEntity = GetSceneManager().CreateEntity(PLENTITY_DUMMY_WORLD, "NULL", None)

    #Camera
    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)
    m_bWorldAddCamera = True
    vCamPos = [ 0., 0.54198, 5.6921 ]
    vTargetPos = [ 0., 1., 0. ]
    API_PL_CameraLookAt(CNtlPLGlobal.m_RwCamera, vCamPos, vTargetPos)
    GetNtlGameCameraManager().SetFov(45.)

    #Create Object and Create Sky
    CreateBackGroundStage(RACE_UNKNOWN)
    vPos = [ 0., -1., 0. ]
    if m_pSkyEntity == None:
        #Create Sky
        m_pSkyEntity = GetSceneManager().CreateEntity( PLENTITY_SKY, "null" )
        m_pSkyEntity.SetPosition(vPos)
        NtlFieldProp: "sNTL_FIELD_PROP" = None
        CNtlPLEventGenerator.IsAnotherFieldChanged(NtlFieldProp)

    # Ambient Light Create
    m_pLtAmbient = RpLightCreate(rpLIGHTAMBIENT)
    color = [0.9, 0.9, 0.9, 1.0]
    RpLightSetColor(m_pLtAmbient, color)
    RpWorldAddLight(CNtlPLGlobal.m_pRpWorld, m_pLtAmbient)

    # Directional Light Create
    m_pLtDirectional = RpLightCreate(rpLIGHTDIRECTIONAL)
    if m_pLtDirectional:
        pFrame = None
        RpLightSetColor(m_pLtDirectional, color)
        pFrame = RwFrameCreate()
        if pFrame:
            RwFrameRotate(pFrame, CNtlPLGlobal.m_vXAxisV3, 135.0, rwCOMBINEREPLACE)
            RwFrameRotate(pFrame, CNtlPLGlobal.m_vYAxisV3, -45.0, rwCOMBINEPOSTCONCAT)
            RpLightSetFrame(m_pLtDirectional, pFrame)
            RpWorldAddLight(CNtlPLGlobal.m_pRpWorld, m_pLtDirectional)

    # Avatar Option
    m_iAvatarRotState = LMT_ROTATION_STOP
    m_fRotSpeedPerSec = 20.

    # Gui Group
    m_pGuiGroup = CCharGuiGroup
    if not m_pGuiGroup.Create():
        NTL_DELETE(m_pGuiGroup)
        NTL_RETURN(False)

    m_pState.ChangeState(CHAR_STATE_SERVER_INFORMAION)

    CEventTimer.RemoveAll()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CCharacterStage::Destroy" )

    # event unlink
    UnLinkMsg(g_EventUpdateTick)
    UnLinkMsg(g_EventCharMake)
    UnLinkMsg(g_EventLobbyMessage)
    UnLinkMsg(g_EventCharStageStateEnter)

    # state destroy
    if m_pState:
        m_pState.Destroy()

    DestroyAvatar()

    if m_pLtAmbient and m_pLtDirectional:
        RpWorldRemoveLight(CNtlPLGlobal.m_pRpWorld, m_pLtAmbient)
        RpWorldRemoveLight(CNtlPLGlobal.m_pRpWorld, m_pLtDirectional)

        frame = RpLightGetFrame(m_pLtDirectional)
        RpLightSetFrame(m_pLtDirectional, None)
        RwFrameDestroy(frame)
        RpLightDestroy(m_pLtDirectional)
        RpLightDestroy(m_pLtAmbient)

    if m_pObjectEntity:
        GetSceneManager().DeleteEntity(m_pObjectEntity)
        m_pObjectEntity = None

    if m_pSkyEntity:
        GetSceneManager().DeleteEntity(m_pSkyEntity)
        m_pSkyEntity = None

    if m_bWorldAddCamera:
        RpWorldRemoveCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

    if m_pWorldEntity:
        GetSceneManager().DeleteEntity(m_pWorldEntity)
        m_pWorldEntity = None

    if m_pGuiGroup:
        m_pGuiGroup.Destroy()
        del m_pGuiGroup
        m_pGuiGroup = None

    NTL_RETURNVOID()

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventUpdateTick:
        fElapsed = *float(pMsg.pData)
        EventProcUpdateTick(fElapsed)
    elif pMsg.Id == g_EventCharMake:
        pCharMake = SNtlEventCharMake(pMsg.pData)
        CreateDummyAvatar( pCharMake.byRace, pCharMake.byClass, pCharMake.byGender, pCharMake.byFace, pCharMake.byHair, pCharMake.bySkinColor, pCharMake.byHairColor)
    elif pMsg.Id == g_EventLobbyMessage:
        pLobbyMessage = SNtlEventLobbyMessage(pMsg.pData)
        if pLobbyMessage.byMessage == LMT_SELECTE_CHARACTER:
            uiCharIndex = pLobbyMessage.fValue
            if uiCharIndex == INVALID_INDEX:
                CreateBackGroundStage(INVALID_INDEX)
                DestroyAvatar()
            else:
                hServer = GetDboGlobal().GetSelectedServerHandle()
                pLobbyInfo = GetDboGlobal().GetLobbyInfo(hServer)
                charInfo = pLobbyInfo.Summary[uiCharIndex]

                CreateBackGroundStage(charInfo.byRace)
                CreateDownLoadAvatar(charInfo)
        elif pLobbyMessage.byMessage == LMT_ROTATION_LEFT or pLobbyMessage.byMessage == LMT_ROTATION_RIGHT or pLobbyMessage.byMessage == LMT_ROTATION_STOP:
            m_iAvatarRotState = pLobbyMessage.byMessage
            m_fRotSpeedPerSec = pLobbyMessage.fValue

        elif pLobbyMessage.byMessage == LMT_DESTORY_LOBBY_AVATAR:
            DestroyAvatar()
    elif pMsg.Id == g_EventCharStageStateEnter:
        pStageStateEnter = SDboEventCharStageStateEnter(pMsg.pData)

        if pStageStateEnter.byState == CHAR_STATE_MAKE_ENTER:
            CreateBackGroundStage(INVALID_INDEX)


def EventProcUpdateTick(self, fElapsed) -> None:
    m_pState.Update(fElapsed)

    if m_pAvatar != None and m_iAvatarRotState != LMT_ROTATION_STOP:
        pSobProxy = m_pAvatar.GetSobProxy()
        pCharacter = pSobProxy.GetPLMainEntity()

        if pCharacter:
            if m_iAvatarRotState == LMT_ROTATION_LEFT:
                pCharacter.SetAngleY(pCharacter.GetAngleY() - m_fRotSpeedPerSec * fElapsed)
            elif m_iAvatarRotState == LMT_ROTATION_RIGHT:
                pCharacter.SetAngleY(pCharacter.GetAngleY() + m_fRotSpeedPerSec * fElapsed)

def OnTimer(self) -> None:
    pass  # TODO(snake): port the rest of this


def CreateBackGroundStage(self, uiRace) -> None:
    vPos = [ 0., 0., 0. ]
    PLEntityCreateParam: "SPLEntityCreateParam" = None
    PLEntityCreateParam.pPos = vPos

    if m_pObjectEntity != None:
        GetSceneManager().DeleteEntity(m_pObjectEntity)
        m_pObjectEntity = None

    if m_pObjectEntity == None:
        if uiRace == RACE_HUMAN:
            m_pObjectEntity = GetSceneManager().CreateEntity(PLENTITY_OBJECT, "UI_HUMAN_BACK", PLEntityCreateParam)
        elif uiRace == RACE_NAMEK:
            m_pObjectEntity = GetSceneManager().CreateEntity(PLENTITY_OBJECT, "UI_NAMEK_BACK", PLEntityCreateParam)
        else:
            m_pObjectEntity = GetSceneManager().CreateEntity(PLENTITY_OBJECT, "UI_BACKGROUND", PLEntityCreateParam)

def CreateDummyAvatar(self, byRace, byClass, byGender, byFace, byHair, bySkinColor, byHairColor) -> None:
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    fCurAnimTime = 0.
    if m_pAvatar:
        pSobProxy = m_pAvatar.GetSobProxy()
        pCharacter = pSobProxy.GetPLMainEntity()
        fCurAnimTime = pCharacter.GetBaseCurrentAnimTime()
        DestroyAvatar()

    hSerialId = 1
    pAvatarInfo.uiSerialId = hSerialId += 1

    pPcTable = GetGameTableContainer().GetPCTable()
    pTblData = pPcTable.GetPcTbldat(byRace, byClass, byGender)
    pAvatarInfo.sCharPf.tblidx = pTblData.tblidx

    #Character Name
    #wcscpy_s(pAvatarInfo->sCharPf.awchName, NTL_MAX_SIZE_CHAR_NAME_UNICODE, L"동동동");

    pAvatarInfo.sCharPf.sPcShape.byFace = byFace
    pAvatarInfo.sCharPf.sPcShape.byHair = byHair
    pAvatarInfo.sCharPf.sPcShape.byHairColor = byHairColor
    pAvatarInfo.sCharPf.sPcShape.bySkinColor = bySkinColor

    pAvatarInfo.sCharPf.avatarAttribute.byBaseStr = 1
    pAvatarInfo.sCharPf.avatarAttribute.byLastStr = 1
    pAvatarInfo.sCharPf.avatarAttribute.byBaseCon = 1
    pAvatarInfo.sCharPf.avatarAttribute.byLastCon = 1
    pAvatarInfo.sCharPf.avatarAttribute.byBaseFoc = 1
    pAvatarInfo.sCharPf.avatarAttribute.byLastFoc = 1
    pAvatarInfo.sCharPf.avatarAttribute.byBaseDex = 1
    pAvatarInfo.sCharPf.avatarAttribute.byLastDex = 1
    pAvatarInfo.sCharPf.avatarAttribute.byBaseSol = 1
    pAvatarInfo.sCharPf.avatarAttribute.byLastSol = 1
    pAvatarInfo.sCharPf.avatarAttribute.byBaseEng = 1
    pAvatarInfo.sCharPf.avatarAttribute.byLastEng = 1

    pAvatarInfo.sCharPf.wCurLP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseMaxLP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastMaxLP = 100
    pAvatarInfo.sCharPf.wCurEP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseMaxEP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastMaxEP = 100
    pAvatarInfo.sCharPf.wCurRP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseMaxRP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastMaxRP = 100

    pAvatarInfo.sCharPf.avatarAttribute.wBasePhysicalOffence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastPhysicalOffence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBasePhysicalDefence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastPhysicalDefence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseEnergyOffence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastEnergyOffence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseEnergyDefence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastEnergyDefence = 100

    pAvatarInfo.sCharPf.avatarAttribute.wBaseAttackRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastAttackRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseDodgeRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastDodgeRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseBlockRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastBlockRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastPhysicalCriticalRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastEnergyCriticalRate = 100

    pAvatarInfo.sCharPf.avatarAttribute.fLastRunSpeed = 8.0
    pAvatarInfo.sCharPf.byLevel = 1
    pAvatarInfo.sCharPf.dwCurExp = 1

    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z = 0.0

    pAvatarInfo.sCharState.sCharStateBase.vCurDir.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.z = 1.0

    pAvatarInfo.byItemCount = 0
    pAvatarInfo.bySkillCount = 0
    pAvatarInfo.byHTBCount = 0

    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z = 0.0

    pAvatarInfo.sCharState.sCharStateBase.vCurDir.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.z = 1.0

    pAvatarInfo.sCharState.sCharStateBase.byStateID = CHARSTATE_STANDING

    pAvatarInfo.sWorldInfo.tblidx = 0
    pAvatarInfo.sWorldInfo.worldID = 0


    # Newbie Item Create
    pNewbieTable = GetGameTableContainer().GetNewbieTable()
    pNewbieTblData = sNEWBIE_TBLDAT( pNewbieTable.GetNewbieTbldat(byRace, byClass) )

    pAvatarInfo.byItemCount = 0
    for i in range(0, NTL_MAX_NEWBIE_ITEM):
        if pNewbieTblData.aitem_Tblidx[i] == INVALID_TBLIDX:
            continue

        if pNewbieTblData.abyPos[i] == EQUIP_SLOT_TYPE_UNKNOWN:
            continue

        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].handle = hSerialId += 1
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].tblidx = pNewbieTblData.aitem_Tblidx[i]
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].byPlace = CONTAINER_TYPE_EQUIP
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].byPos = pNewbieTblData.abyPos[i]
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].byStackcount = 1
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].byRank = ITEM_RANK_NORMAL
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].byCurDur  # 여기는 채워 넣으시면 됩니다.
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].Option = INVALID_TBLIDX
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].bNeedToIdentify = False
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].byGrade = 0
        pAvatarInfo.byItemCount += 1

    m_pAvatar = CNtlSobAvatar(CNtlSLEventGenerator.SobAvatarCreate(SLCLASS_AVATAR, pAvatarInfo.uiSerialId, pAvatarInfo.sCharState))
    if m_pAvatar:
        vPos = [0., 0., 0. ]
        pSobProxy = m_pAvatar.GetSobProxy()
        pCharacter = pSobProxy.GetPLMainEntity()
        m_pAvatar.SetPosition(vPos)
        pCharacter.SetVisible(True)
        pCharacter.SetBaseCurrentAnimTime(fCurAnimTime)

def CreateDownLoadAvatar(self, pCharInfo) -> None:

    byRace = pCharInfo.byRace
    byClass = pCharInfo.byClass
    byGender = pCharInfo.byGender
    byFace = pCharInfo.byFace
    byHair = pCharInfo.byHair
    bySkinColor = pCharInfo.bySkinColor
    byHairColor = pCharInfo.byHairColor

    pPcTable = GetGameTableContainer().GetPCTable()
    pTblData = pPcTable.GetPcTbldat(byRace, byClass, byGender)

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    fCurAnimTime = 0.
    if m_pAvatar:
        pSobProxy = m_pAvatar.GetSobProxy()
        pCharacter = pSobProxy.GetPLMainEntity()
        fCurAnimTime = pCharacter.GetBaseCurrentAnimTime()
        DestroyAvatar()

    pAvatarInfo.sCharPf.tblidx = pTblData.tblidx
    pAvatarInfo.uiSerialId = pCharInfo.charId

    #CItemTable *pItemTbl = GetGameTableContainer()->GetItemTable();

    hSerialId = pAvatarInfo.uiSerialId
    hSerialId = hSerialId += 1

    #wcscpy_s(pAvatarInfo->sCharPf.awchName, NTL_MAX_SIZE_CHAR_NAME_UNICODE, characterInfo.awchName);
    pAvatarInfo.sCharPf.sPcShape.byFace = byFace
    pAvatarInfo.sCharPf.sPcShape.byHair = byHair
    pAvatarInfo.sCharPf.sPcShape.byHairColor = byHairColor
    pAvatarInfo.sCharPf.sPcShape.bySkinColor = bySkinColor

    pAvatarInfo.sCharPf.avatarAttribute.byBaseStr = 1
    pAvatarInfo.sCharPf.avatarAttribute.byLastStr = 1
    pAvatarInfo.sCharPf.avatarAttribute.byBaseCon = 1
    pAvatarInfo.sCharPf.avatarAttribute.byLastCon = 1
    pAvatarInfo.sCharPf.avatarAttribute.byBaseFoc = 1
    pAvatarInfo.sCharPf.avatarAttribute.byLastFoc = 1
    pAvatarInfo.sCharPf.avatarAttribute.byBaseDex = 1
    pAvatarInfo.sCharPf.avatarAttribute.byLastDex = 1
    pAvatarInfo.sCharPf.avatarAttribute.byBaseSol = 1
    pAvatarInfo.sCharPf.avatarAttribute.byLastSol = 1
    pAvatarInfo.sCharPf.avatarAttribute.byBaseEng = 1
    pAvatarInfo.sCharPf.avatarAttribute.byLastEng = 1

    pAvatarInfo.sCharPf.wCurLP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseMaxLP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastMaxLP = 100
    pAvatarInfo.sCharPf.wCurEP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseMaxEP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastMaxEP = 100
    pAvatarInfo.sCharPf.wCurRP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseMaxRP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastMaxRP = 100

    pAvatarInfo.sCharPf.avatarAttribute.wBasePhysicalOffence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastPhysicalOffence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBasePhysicalDefence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastPhysicalDefence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseEnergyOffence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastEnergyOffence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseEnergyDefence = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastEnergyDefence = 100

    pAvatarInfo.sCharPf.avatarAttribute.wBaseAttackRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastAttackRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseDodgeRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastDodgeRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wBaseBlockRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastBlockRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastPhysicalCriticalRate = 100
    pAvatarInfo.sCharPf.avatarAttribute.wLastEnergyCriticalRate = 100

    pAvatarInfo.sCharPf.avatarAttribute.fLastRunSpeed = 8.0
    pAvatarInfo.sCharPf.byLevel = 1
    pAvatarInfo.sCharPf.dwCurExp = 1

    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z = 0.0

    pAvatarInfo.sCharState.sCharStateBase.vCurDir.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.z = 1.0

    pAvatarInfo.byItemCount = 0
    pAvatarInfo.bySkillCount = 0
    pAvatarInfo.byHTBCount = 0

    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z = 0.0

    pAvatarInfo.sCharState.sCharStateBase.vCurDir.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.z = 1.0
    pAvatarInfo.sCharState.sCharStateBase.byStateID = CHARSTATE_STANDING
    pAvatarInfo.sWorldInfo.tblidx = 0
    pAvatarInfo.sWorldInfo.worldID = 0

    pAvatarInfo.byItemCount = 0
    pItemTbl = GetGameTableContainer().GetItemTable()
    for i in range(0, EQUIP_SLOT_TYPE_COUNT):
        if pCharInfo.sItem[i].tblidx == INVALID_TBLIDX:
            continue

        pItemTblData = GetGameTableContainer().GetItemTable().FindData(pCharInfo.sItem[i].tblidx)
        if pItemTblData == None or pItemTblData.byEquip_Type == EQUIP_TYPE_UNKNOWN:
            continue

        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].handle = hSerialId += 1
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].tblidx = pCharInfo.sItem[i].tblidx
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].byPlace = CONTAINER_TYPE_EQUIP
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].byPos = i
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].byStackcount = 1
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].byRank = pCharInfo.sItem[i].byRank
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].byCurDur  # 여기는 채워 넣으시면 됩니다.
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].Option = pCharInfo.sItem[i].Option
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].bNeedToIdentify = False
        pAvatarInfo.sItemPf[pAvatarInfo.byItemCount].byGrade = pCharInfo.sItem[i].byGrade
        pAvatarInfo.byItemCount += 1

    m_pAvatar = CNtlSobAvatar(CNtlSLEventGenerator.SobAvatarCreate(SLCLASS_AVATAR, pAvatarInfo.uiSerialId, pAvatarInfo.sCharState))
    if m_pAvatar:
        vPos = [0., 0., 0. ]
        pSobProxy = m_pAvatar.GetSobProxy()
        pCharacter = pSobProxy.GetPLMainEntity()
        m_pAvatar.SetPosition(vPos)
        pCharacter.SetVisible(True)
        pCharacter.SetBaseCurrentAnimTime(fCurAnimTime)

def DestroyAvatar(self) -> None:
    if m_pAvatar:
        pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
        CNtlSLEventGenerator.SobDelete(pAvatarInfo.uiSerialId)
        m_pAvatar = None
        GetNtlSLGlobal().SetSobAvatar(None)
