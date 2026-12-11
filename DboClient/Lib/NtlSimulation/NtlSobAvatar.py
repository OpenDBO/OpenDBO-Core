# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobAvatar.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobAvatar.cpp` (956 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

# shared
from PCTable import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)

# simulation
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlSobAttrFactory import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlFSMCharActLayer import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from DboTSCMain import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlClock import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from DboTSCTAgency import *  # noqa: F403 (it is fine)
from DboTSCObjAgency import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_charID = INVALID_SERIAL_ID

        m_pQAgency = None
        m_pPCTAgency = None
        m_pObjAgency = None
        m_bValidAvatarData = False

        pTCSMain = GetTSCMain()
        if pTCSMain and GetTSCMain().IsCreated():
            m_pQAgency = pTCSMain.CreateAgency_Quest()
            m_pPCTAgency = pTCSMain.CreateAgency_Trigger()
            m_pObjAgency = pTCSMain.CreateAgency_Object()

def __del__(self):
    pTCSMain = GetTSCMain()
    if pTCSMain:
        pTCSMain.DeleteAgency_Quest()
        pTCSMain.DeleteAgency_Trigger()
        pTCSMain.DeleteAgency_Object()
        m_pQAgency = None
        m_pPCTAgency = None
        m_pObjAgency = None

def CreateContents(self) -> "RwBool":
    if not m_SkillContainer.Create():
        return False

    # DB에 저장된 캐릭터 ID
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    m_charID = pAvatarInfo.sCharPf.charId

    # Party
    m_Party.Create()

    # Guild
    m_Guild.Create()
    m_GuildWarehouse.Create()

    # OtherParam
    m_OtherParam.Create()

    # PrivateShop
    m_PrivateShop.Create()

    # TMQ
    m_TMQ.Create()

    # CCBD
    m_CCBD.Create()

    # MailSystem
    m_MailSystem.Create()

    # RankBattle
    m_RankBattle.Create()

    # Friend List
    m_FriendList.Create()
    m_BlackList.Create()

    # Tenkaichi Budokai
    m_TBudokai.Create()

    # Hoipoi Mix
    m_HoipoiMix.Create()

    # 占쏙옙占쏙옙
    m_Dojo.Create()

    m_bValidAvatarData = True

    return True

def DestroyContents(self) -> None:
    # skill container destroy
    m_SkillContainer.Destroy()

    # pl slot item destroy
    m_Inventory.Destroy()

    # Warehouse
    m_WareHouse.Destroy()

    # Party
    m_Party.Destroy()

    # Guild
    m_Guild.Destroy()
    m_GuildWarehouse.Destroy()

    # OtherParam
    m_OtherParam.Destroy()

    # PrivateShop
    m_PrivateShop.Destroy()

    # TMQ
    m_TMQ.Destroy()

    # CCBD
    m_CCBD.Destroy()

    # MailSystem
    m_MailSystem.Destroy()

    # RankBattle
    m_RankBattle.Destroy()

    # Friend List
    m_FriendList.Destroy()
    m_BlackList.Destroy()

    m_TBudokai.Destroy()

    m_HoipoiMix.Destroy()

    m_Dojo.Destroy()

    m_bValidAvatarData = False

def CreateEvent(self) -> None:
    LinkMsg(g_EventActionMapHalt, 0)
    LinkMsg(g_EventActionMapJump, 0)
    LinkMsg(g_EventActionMapAirJump, 0)
    LinkMsg(g_EventActionMapSitAndStand, 0)
    LinkMsg(g_EventActionMapHTBUse, 0)
    LinkMsg(g_EventActionMapItemUse, 0)
    LinkMsg(g_EventActionMapSocialUse, 0)
    LinkMsg(g_EventActionMapPrivateShopOpen, 0)
    LinkMsg(g_EventActionMapCharging, 0)
    LinkMsg(g_EventActionMapBlocking, 0)
    LinkMsg(g_EventActionMapAutoFollow, 0)

    LinkMsg(g_EventTerrainClick, 0)
    LinkMsg(g_EventInputChangeHeading, 0)
    LinkMsg(g_EventKeyboardMove, 0)
    LinkMsg(g_EventKeyboardMoveStop, 0)
    LinkMsg(g_EventKeyboardDashMove, 0)
    LinkMsg(g_EventMouseDashMove, 0)
    LinkMsg(g_EventAirDashMove)
    LinkMsg(g_EventAirAccelMove)
    LinkMsg(g_EventAvatarAirUpDown)
    LinkMsg(g_EventSobTargetSelect, 0)
    LinkMsg(g_EventSobTargetSelectRelease, None)
    LinkMsg(g_EventSobAttackSelect, 0)

    LinkMsg(g_EventSobEquipItemDurDown, 0)
    LinkMsg(g_EventSobItemDurUpdate, 0)
    LinkMsg(g_EventSobItemUpgrade, 0)
    LinkMsg(g_EventSobItemChangeOptionSet)
    LinkMsg(g_EventSobItemChangeBattleAttribute, 0)
    LinkMsg(g_EventSobEquippedItemUpgradeAll, 0)

    LinkMsg(g_EventSobItemRestrictionUpdate, 0)
    LinkMsg(g_EventItemSocketInsertBead, 0)
    LinkMsg(g_EventItemSocketDestroyBead, 0)

    LinkMsg(g_EventSobWarehouseUpdate, 0)
    LinkMsg(g_EventSobWarehouseItemCreate, 0)
    LinkMsg(g_EventSobWarehouseItemAdd, 0)
    LinkMsg(g_EventSobWarehouseItemDelete, 0)
    LinkMsg(g_EventSobWarehouseItemMove, 0)
    LinkMsg(g_EventSobWarehouseItemStackMove, 0)
    LinkMsg(g_EventSobFakeBuffAdd, 0)
    LinkMsg(g_EventSobFakeBuffDrop, 0)
    LinkMsg(g_EventSobFakeBuffRefreshAll, 0)
    LinkMsg(g_EventSobFakeBuffActivate)

    LinkMsg(g_EventSLGuild, 0)

    LinkMsg(g_EventGuildWarehouse, 0)
    LinkMsg(g_EventGuildWarehouseItemInfo, 0)
    LinkMsg(g_EventGuildWarehouseItemMove, 0)
    LinkMsg(g_EventGuildWarehouseItemStackMove, 0)

    LinkMsg(g_EventHelpHint, 0)
    LinkMsg(g_EventBind, 0)

    LinkMsg(g_EventRegisterQuestPosMark)
    LinkMsg(g_EventUnregisterQuestPosMark)
    LinkMsg(g_EventShowQuestPosMark)

    LinkMsg(g_EventPrivateShopStateVisitor, 0)
    LinkMsg(g_EventPrivateShopItem, 0)
    LinkMsg(g_EventPrivateShopItemDataInfo, 0)
    LinkMsg(g_EventPrivateShopItemSelect, 0)
    LinkMsg(g_EventPrivateShopItemState, 0)
    LinkMsg(g_EventPrivateShopItemBuying, 0)

    # quest 占쏙옙占쏙옙 占쏙옙 占쏙옙占쏙옙.
    LinkMsg(g_EventQuestAcceptProposal_Nfy, 0)
    LinkMsg(g_EventQuestAcceptReward_Nfy, 0)

    # Social Action Cooling
    LinkMsg(g_EventSobSocialActionCooling, 0)

    # skill Init
    LinkMsg( g_EventSkillInit )

    # skill passive effect
    LinkMsg( g_EventSetSkillPassiveEffect )

    LinkMsg(g_EventTMQ)
    LinkMsg(g_EventTMQCleintState)

    # cc battle dungeon
    LinkMsg(g_EventBattleDungeonStateUpdate)

    # MailSystem
    LinkMsg(g_EventMailStart, 0)
    LinkMsg(g_EventMailLoadInfo, 0)
    LinkMsg(g_EventMailLoadData, 0)
    LinkMsg(g_EventMailSend, 0)
    LinkMsg(g_EventMailRead, 0)
    LinkMsg(g_EventMailDel, 0)
    LinkMsg(g_EventMailMultiDelRes, 0 )
    LinkMsg(g_EventMailReturn, 0)
    LinkMsg(g_EventMailItemReceive, 0)
    LinkMsg(g_EventMailReload, 0)
    LinkMsg(g_EventMailReloadNfy, 0)
    LinkMsg(g_EventMailLoad, 0)
    LinkMsg(g_EventMailLock, 0)
    LinkMsg(g_EventMailCloseNfy, 0)
    LinkMsg(g_EventCharAway, 0)

    # RPBonus
    LinkMsg(g_EventRpBonusSetupRes, 0)

    LinkMsg(g_EventChangeWorldConceptState, 0)

    # TMQ Director
    LinkMsg(g_EventDirectionNfy, None)
    LinkMsg(g_EventWorldChange, None)

    # 占쏙옙占쏙옙
    LinkMsg(g_EventTransform, None)

    # ����� ����
    LinkMsg(g_EventAfterEffectRemainTimeNfy, None)

    LinkMsg(NPEI_IS_MAPNAME_CHANGE, 0)

    # 채占쏙옙 占쏙옙占쏙옙
    LinkMsg(g_EventGameServerChannelChanged, 0)

    # TS Data reload
    LinkMsg(g_EventReloadTS, 0)

    LinkMsg(g_EventBusMove, 0)

    # 占쏙옙占쏙옙
    LinkMsg(g_EventDojo, 0)
    LinkMsg(g_EventDojoState, 0)
    LinkMsg(g_EventScrambleDefaultInfo, 0)

def DestroyEvent(self) -> None:
    UnLinkMsg(g_EventActionMapHalt)
    UnLinkMsg(g_EventActionMapJump)
    UnLinkMsg(g_EventActionMapAirJump)
    UnLinkMsg(g_EventActionMapSitAndStand)
    UnLinkMsg(g_EventActionMapHTBUse)
    UnLinkMsg(g_EventActionMapItemUse)
    UnLinkMsg(g_EventActionMapSocialUse)
    UnLinkMsg(g_EventActionMapPrivateShopOpen)
    UnLinkMsg(g_EventActionMapCharging)
    UnLinkMsg(g_EventActionMapBlocking)
    UnLinkMsg(g_EventActionMapAutoFollow)

    UnLinkMsg(g_EventTerrainClick)
    UnLinkMsg(g_EventInputChangeHeading)
    UnLinkMsg(g_EventKeyboardMove)
    UnLinkMsg(g_EventKeyboardMoveStop)
    UnLinkMsg(g_EventKeyboardDashMove)
    UnLinkMsg(g_EventMouseDashMove)
    UnLinkMsg(g_EventAirDashMove)
    UnLinkMsg(g_EventAirAccelMove)
    UnLinkMsg(g_EventAvatarAirUpDown)
    UnLinkMsg(g_EventSobTargetSelect)
    UnLinkMsg(g_EventSobTargetSelectRelease)
    UnLinkMsg(g_EventSobAttackSelect)

    UnLinkMsg(g_EventSobEquipItemDurDown)
    UnLinkMsg(g_EventSobItemDurUpdate)
    UnLinkMsg(g_EventSobItemUpgrade)
    UnLinkMsg(g_EventSobItemChangeOptionSet)
    UnLinkMsg(g_EventSobItemChangeBattleAttribute)
    UnLinkMsg(g_EventSobEquippedItemUpgradeAll)

    UnLinkMsg(g_EventSobItemRestrictionUpdate)
    UnLinkMsg(g_EventItemSocketInsertBead)
    UnLinkMsg(g_EventItemSocketDestroyBead)

    UnLinkMsg(g_EventSobWarehouseUpdate)
    UnLinkMsg(g_EventSobWarehouseItemCreate)
    UnLinkMsg(g_EventSobWarehouseItemAdd)
    UnLinkMsg(g_EventSobWarehouseItemDelete)
    UnLinkMsg(g_EventSobWarehouseItemMove)
    UnLinkMsg(g_EventSobWarehouseItemStackMove)
    UnLinkMsg(g_EventSobFakeBuffAdd)
    UnLinkMsg(g_EventSobFakeBuffDrop)
    UnLinkMsg(g_EventSobFakeBuffRefreshAll)
    UnLinkMsg(g_EventSobFakeBuffActivate)

    UnLinkMsg(g_EventSLGuild)

    UnLinkMsg(g_EventGuildWarehouse)
    UnLinkMsg(g_EventGuildWarehouseItemInfo)
    UnLinkMsg(g_EventGuildWarehouseItemMove)
    UnLinkMsg(g_EventGuildWarehouseItemStackMove)

    UnLinkMsg(g_EventHelpHint)
    UnLinkMsg(g_EventBind)

    UnLinkMsg(g_EventRegisterQuestPosMark)
    UnLinkMsg(g_EventUnregisterQuestPosMark)
    UnLinkMsg(g_EventShowQuestPosMark)

    UnLinkMsg(g_EventPrivateShopStateVisitor)
    UnLinkMsg(g_EventPrivateShopItem)
    UnLinkMsg(g_EventPrivateShopItemDataInfo)
    UnLinkMsg(g_EventPrivateShopItemSelect)
    UnLinkMsg(g_EventPrivateShopItemState)
    UnLinkMsg(g_EventPrivateShopItemBuying)

    # quest 占쏙옙占쏙옙 占쏙옙 占쏙옙占쏙옙.
    UnLinkMsg(g_EventQuestAcceptProposal_Nfy)
    UnLinkMsg(g_EventQuestAcceptReward_Nfy)

    # Social Action Cooling
    UnLinkMsg(g_EventSobSocialActionCooling)

    # Skill Init
    UnLinkMsg( g_EventSkillInit )

    # skill passive effect
    UnLinkMsg( g_EventSetSkillPassiveEffect )

    UnLinkMsg(g_EventTMQ)
    UnLinkMsg(g_EventTMQCleintState)

    # cc battle dungeon
    UnLinkMsg(g_EventBattleDungeonStateUpdate)

    # MailSystem
    UnLinkMsg(g_EventMailStart)
    UnLinkMsg(g_EventMailLoadInfo)
    UnLinkMsg(g_EventMailLoadData)
    UnLinkMsg(g_EventMailSend)
    UnLinkMsg(g_EventMailRead)
    UnLinkMsg(g_EventMailDel)
    UnLinkMsg(g_EventMailMultiDelRes)
    UnLinkMsg(g_EventMailReturn)
    UnLinkMsg(g_EventMailItemReceive)
    UnLinkMsg(g_EventMailReload)
    UnLinkMsg(g_EventMailReloadNfy)
    UnLinkMsg(g_EventMailLoad)
    UnLinkMsg(g_EventMailLock)
    UnLinkMsg(g_EventMailCloseNfy)
    UnLinkMsg(g_EventCharAway)

    UnLinkMsg(g_EventRpBonusSetupRes)
    UnLinkMsg(g_EventChangeWorldConceptState)
    UnLinkMsg(g_EventDirectionNfy)
    UnLinkMsg(g_EventWorldChange)
    UnLinkMsg(g_EventTransform)
    UnLinkMsg(NPEI_IS_MAPNAME_CHANGE)
    UnLinkMsg(g_EventAfterEffectRemainTimeNfy)
    UnLinkMsg(g_EventGameServerChannelChanged)

    UnLinkMsg(g_EventReloadTS)
    UnLinkMsg(g_EventBusMove)

    UnLinkMsg(g_EventDojo)
    UnLinkMsg(g_EventDojoState)
    UnLinkMsg(g_EventScrambleDefaultInfo)

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobAvatar::Create")

    if not CNtlSobPlayer.Create():
        NTL_RETURN(False)

    SetFlags(GetFlags() | SLFLAG_NOT_HITSHOCK | SLFLAG_CAMERASHAKE_ENABLE | SLFLAG_SERVER_SENDER)

    # class name 占쏙옙占쏙옙.
    SetClassName(SLCLASS_NAME_AVATAR)

    if not CreateContents():
        NTL_RETURN(False)

    # event link
    CreateEvent()

    NTL_RETURN(True)


def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSobAvatar::Destroy")

    # event unlink
    DestroyEvent()

    DestroyContents()

    CNtlSobPlayer.Destroy()

    NTL_RETURNVOID()

def ServerChangeOut(self) -> None:
    DestroyContents()

    CNtlSobPlayer.ServerChangeOut()

def ServerChangeIn(self) -> None:
    CreateContents()

    CNtlSobPlayer.ServerChangeIn()

def Update(self, fElapsed) -> None:
    CNtlSobPlayer.Update(fElapsed)

    API_GetGameClock().Update( GetTickCount() )

    if m_pQAgency:
        m_pQAgency.UT_UpdateAvatarPos( Logic_GetActiveWorldTableId(), m_vPos.x, m_vPos.z )

        m_pQAgency.Update()
    if m_pPCTAgency:
        m_pPCTAgency.UT_UpdateAvatarPos( Logic_GetActiveWorldTableId(), m_vPos.x, m_vPos.z )

        m_pPCTAgency.Update()
    if m_pObjAgency:
        m_pObjAgency.Update()

    # Item group Cooltime
    m_Inventory.CoolTimeUpdate( fElapsed )

    m_Party.Update(fElapsed)
    m_TMQ.Update(fElapsed)
    m_Dojo.Update(fElapsed)

def CreateFSM(self) -> "CNtlFSMLayer":
    pFSMLayer = NTL_NEW CNtlFSMCharActLayer
    pFSMLayer.SetActor(self)
    pFSMLayer.Create(SLCONTROLLER_PLYAER)
    return pFSMLayer

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSobAvatar::HandleEvents")

    if pMsg.Id == g_EventSobCreate:
        pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

        # game attribute data setting.
        GetSobAttr().HandleEvents(pMsg)

        # item setting
        m_Inventory.HandleEvents(pMsg)

        # quest item setting
        m_QuestInventory.HandleEvents(pMsg)

        # skill setting
        # peessi: The skill must be initialized beforehand because it updates the cooldown information of the previous login status.
        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_SKILL_UI_INIT, 0 )

        m_SkillContainer.HandleEvents(pMsg)

        # buff setting
        m_pBuffContainer.HandleEvents(pMsg)

        # quest setting
        if m_pQAgency:
            m_pQAgency.HandleEvents(pMsg)

        if m_pPCTAgency:
            m_pPCTAgency.HandleEvents(pMsg)

        if m_pObjAgency:
            m_pObjAgency.HandleEvents(pMsg)

        # proxy setting
        GetSobProxy().HandleEvents(pMsg)
        GetSobProxy().EnablePicking(False)

        # Coordinate and orientation settings.
        RwV3d vLoc, vDir
        CNtlMath.MathRwV3dAssign(vLoc, pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x, pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y, pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z)
        CNtlMath.MathRwV3dAssign(vDir, pAvatarInfo.sCharState.sCharStateBase.vCurDir.x, pAvatarInfo.sCharState.sCharStateBase.vCurDir.y, pAvatarInfo.sCharState.sCharStateBase.vCurDir.z)

        SetPosition(vLoc)
        SetDirection(vDir)

        # actor
        CNtlSobActor.HandleEvents(pMsg)

        #--------------------------
        # event 占쌩삼옙.
        # gui data update
        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_ATTR | EVENT_AIUT_SKILL | EVENT_AIUT_ITEM | EVENT_AIUT_ZENNY | EVENT_AIUT_QUESTITEM | EVENT_AIUT_BUFF, 0 )

        if Logic_IsFirstClass( self ) and pAvatarInfo.sCharPf.bChangeClass:  # 1�����̸鼭 ���������� ���� ������.
            CNtlSLEventGenerator.ChangeClassAuthorityChanged( pAvatarInfo.sCharPf.bChangeClass )

        # server sync avatar type
        SetServerSyncAvatarType(DBO_AVATAR_TYPE_AVATAR)

        # Character Title
        SetCharTitle(pAvatarInfo.sCharPf.bInvisibleTitle, pAvatarInfo.sCharPf.charTitle)

        # the avatar is recreated on world changes while its mascot stays summoned
        pSummonedMascot = GetNtlSLGlobal().GetAvatarMascotInfo().GetSummoned()
        if pSummonedMascot:
            SetMascotTblidx(pSummonedMascot.tblidx, False)
    elif pMsg.Id == g_EventSobItemAdd or pMsg.Id == g_EventSobItemDelete or pMsg.Id == g_EventSobEquipItemDurDown or pMsg.Id == g_EventSobItemMove or pMsg.Id == g_EventSobItemStackMove or pMsg.Id == g_EventSobItemUpdate or pMsg.Id == g_EventSobItemDurUpdate or pMsg.Id == g_EventSobItemUpgrade or pMsg.Id == g_EventSobEquippedItemUpgradeAll or pMsg.Id == g_EventSobItemChangeBattleAttribute:
        CNtlSobPlayer.HandleEvents(pMsg)
        m_Inventory.HandleEvents(pMsg)
        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_ITEM, 0)
    elif pMsg.Id == g_EventSobItemSort:
        pItemSort = SNtlEventSobItemSort(pMsg.pData)

        if IsBankContainer(pItemSort.byPlace):
            m_WareHouse.HandleEvents(pMsg)
        else:
            m_Inventory.HandleEvents(pMsg)

        # the guis are refreshed once the whole container is sorted
        if pItemSort.bLast:
            CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_ITEM, 0)
    elif pMsg.Id == g_EventSobItemChangeOptionSet:
        m_Inventory.HandleEvents(pMsg)
        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_ITEM, 0)
    elif pMsg.Id == g_EventSobItemRestrictionUpdate:
        m_Inventory.HandleEvents(pMsg)

        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_ITEM, 0)
    elif pMsg.Id == g_EventItemSocketInsertBead or pMsg.Id == g_EventItemSocketDestroyBead:
        m_Inventory.HandleEvents(pMsg)
    elif pMsg.Id == g_EventSobWarehouseUpdate:
        m_WareHouse.HandleEvents(pMsg)

        pSobWarehouseUpdate = SNtlEventSobWarehouseUpdate( pMsg.pData )
        CNtlSLEventGenerator.SobUpdate(pSobWarehouseUpdate.uiSerial, EVENT_AIUT_WAREHOUSE, pSobWarehouseUpdate.uiMessageType)
    elif pMsg.Id == g_EventSobWarehouseItemCreate or pMsg.Id == g_EventSobWarehouseItemAdd or pMsg.Id == g_EventSobWarehouseItemDelete or pMsg.Id == g_EventSobWarehouseItemMove or pMsg.Id == g_EventSobWarehouseItemStackMove:
        m_WareHouse.HandleEvents(pMsg)
        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_ITEM, 0)
    elif pMsg.Id == g_EventSobQuestItemAdd or pMsg.Id == g_EventSobQuestItemDelete or pMsg.Id == g_EventSobQuestItemMove or pMsg.Id == g_EventSobQuestItemUpdate:
        m_QuestInventory.HandleEvents(pMsg)
        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_QUESTITEM, 0)
    elif pMsg.Id == g_EventSobSkillAdd:
        m_SkillContainer.HandleEvents(pMsg)
        pSkillAdd = SNtlEventSobSkillAdd(pMsg.pData)
        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_SKILL_LEARN, pSkillAdd.bySkillSlotIdx)
    elif pMsg.Id == g_EventSobSkillUpgrade:
        m_SkillContainer.HandleEvents(pMsg)
        pSkillUpgrade = SNtlEventSobSkillUpgrade(pMsg.pData)
        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_SKILL_LEVELUP, pSkillUpgrade.bySkillSlotIdx)
    elif pMsg.Id == g_EventSobSkillResetOne:
        pSkillResetOne = SNtlEventSobSkillResetOne(pMsg.pData)
        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_SKILL_RESET_ONE, pSkillResetOne.skillIndex)
        m_SkillContainer.HandleEvents(pMsg)
        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_SKILL_CHECK_UPGRADABLE, pSkillResetOne.skillIndex)
    elif pMsg.Id == g_EventSobHTBSkillAdd:
        m_SkillContainer.HandleEvents(pMsg)
        pHTBSkillAdd = SNtlEventSobHTBSkillAdd(pMsg.pData)
        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_HTBSKILL_LEARN, pHTBSkillAdd.byHTBSkillSlotIdx )
    elif pMsg.Id == g_EventSobSkillAction or pMsg.Id == g_EventSobHTBSkillAction:
        m_SkillContainer.HandleEvents(pMsg)
        CNtlSobPlayer.HandleEvents(pMsg)
    elif pMsg.Id == g_EventSobSocialActionCooling:
        m_SkillContainer.HandleEvents(pMsg)
    elif pMsg.Id == g_EventSobItemUseAction:
        m_Inventory.HandleEvents(pMsg)
        CNtlSobPlayer.HandleEvents(pMsg)
    elif pMsg.Id == g_EventQuestAcceptProposal_Nfy or pMsg.Id == g_EventQuestAcceptReward_Nfy:
        GetSobProxy().HandleEvents(pMsg)
        NTL_RETURNVOID()
    elif pMsg.Id == g_EventSLGuild:
        m_Guild.HandleEvents(pMsg)
    elif pMsg.Id == g_EventGuildWarehouse or pMsg.Id == g_EventGuildWarehouseItemInfo or pMsg.Id == g_EventGuildWarehouseItemMove or pMsg.Id == g_EventGuildWarehouseItemStackMove:
        m_GuildWarehouse.HandleEvents(pMsg)
    elif pMsg.Id == g_EventChangeGuildName:
        m_Guild.HandleEvents(pMsg)
        CNtlSobPlayer.HandleEvents(pMsg)
    elif pMsg.Id == g_EventChangeCharName:
        m_Guild.HandleEvents(pMsg)  # update name in guild list
        m_FriendList.HandleEvents(pMsg)  # update name in friend list
        m_Party.HandleEvents(pMsg)  # update party member name

        CNtlSobPlayer.HandleEvents(pMsg)
    elif pMsg.Id == g_EventHelpHint or pMsg.Id == g_EventBind:
        m_OtherParam.HandleEvents(pMsg)
    elif pMsg.Id == g_EventSobFakeBuffAdd or pMsg.Id == g_EventSobFakeBuffDrop or pMsg.Id == g_EventSobFakeBuffRefreshAll or pMsg.Id == g_EventSobFakeBuffActivate:
        m_Party.HandleEvents(pMsg)
    elif pMsg.Id == g_EventPrivateShopState or pMsg.Id == g_EventPrivateShopStateVisitor or pMsg.Id == g_EventPrivateShopItem or pMsg.Id == g_EventPrivateShopItemDataInfo or pMsg.Id == g_EventPrivateShopItemSelect or pMsg.Id == g_EventPrivateShopItemState or pMsg.Id == g_EventPrivateShopItemBuying:
        m_PrivateShop.HandleEvents(pMsg)

        if pMsg.Id == g_EventPrivateShopState:
            CNtlSobPlayer.HandleEvents(pMsg)
    elif pMsg.Id == g_EventTMQ or pMsg.Id == g_EventTMQCleintState:
        m_TMQ.HandleEvents(pMsg)

        CNtlSobPlayer.HandleEvents(pMsg)
    elif pMsg.Id == g_EventBattleDungeonStateUpdate:
        m_CCBD.HandleEvents(pMsg)
    elif pMsg.Id == g_EventRegisterQuestPosMark or pMsg.Id == g_EventUnregisterQuestPosMark or pMsg.Id == g_EventShowQuestPosMark:
        m_OtherParam.HandleEvents(pMsg)
    elif pMsg.Id == g_EventMailStart or pMsg.Id == g_EventMailLoadInfo or pMsg.Id == g_EventMailLoadData or pMsg.Id == g_EventMailSend or pMsg.Id == g_EventMailRead or pMsg.Id == g_EventMailDel or pMsg.Id == g_EventMailMultiDelRes or pMsg.Id == g_EventMailReturn or pMsg.Id == g_EventMailItemReceive or pMsg.Id == g_EventMailReload or pMsg.Id == g_EventMailReloadNfy or pMsg.Id == g_EventMailLoad or pMsg.Id == g_EventMailLock or pMsg.Id == g_EventCharAway or pMsg.Id == g_EventMailCloseNfy:
        m_MailSystem.HandleEvents(pMsg)
    elif pMsg.Id == g_EventChangeWorldConceptState:
        m_TMQ.HandleEvents(pMsg)
        m_CCBD.HandleEvents(pMsg)
    elif pMsg.Id == g_EventRpBonusSetupRes:
        m_SkillContainer.HandleEvents(pMsg)
        pData = SNtlEventRpBonusSetupRes(pMsg.pData)
        CNtlSLEventGenerator.SobUpdate(GetSerialID(), EVENT_AIUT_SKILL_RPBONUS, pData.bySlotIndex)
    elif pMsg.Id == g_EventSobTargetSelect:
        pSobTargetSelect = SNtlEventSobTargetSelect( pMsg.pData )
        SetTargetID(pSobTargetSelect.hSerialId)

        CNtlSobPlayer.HandleEvents(pMsg)
    elif pMsg.Id == g_EventSobTargetSelectRelease:
        SetTargetID(INVALID_SERIAL_ID)
        CNtlSobPlayer.HandleEvents(pMsg)  # // required to remove the yellow effect from yourself as selected target
    elif pMsg.Id == g_EventSobAttackSelect:
        pSobAttackSelect = pMsg.pData
        SetTargetID(pSobAttackSelect.hSerialId)

        CNtlSobPlayer.HandleEvents(pMsg)
    elif pMsg.Id == NPEI_IS_MAPNAME_CHANGE:
        m_Guild.HandleEvents(pMsg)
    elif pMsg.Id == g_EventTransform:
        if GetSobProxy():
            GetSobProxy().HandleEvents(pMsg)

        CNtlSobPlayer.HandleEvents(pMsg)  # Idle占쏙옙占쏙옙占쏙옙 처占쏙옙占싼댐옙.
    elif pMsg.Id == g_EventWorldChange or pMsg.Id == g_EventDirectionNfy:
        # 툴팁을 보이고 있는 경우 해제한다.
        # 클占쏙옙占싱억옙트 占쏙옙占싱억옙占쏙옙 UI占쏙옙占쏙옙占쏙옙 占쌨쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙
        CNtlSLEventGenerator.ShowToolTip(False, 0, 0, L"")

        # ����ī�޶��� ��� �����Ѵ�
        CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_FREE)

        if GetSobProxy():
            GetSobProxy().HandleEvents(pMsg)
    elif pMsg.Id == g_EventGameServerChannelChanged:
        DeleteTSAgency()
    elif pMsg.Id == g_EventSkillInit:
        m_SkillContainer.HandleEvents( pMsg )
        CNtlSLEventGenerator.SobUpdate( GetSerialID(), EVENT_AIUT_SKILL_INIT, 0 )
    elif pMsg.Id == g_EventSetSkillPassiveEffect:
        m_SkillContainer.HandleEvents( pMsg )
    elif pMsg.Id == g_EventReloadTS:
        pTCSMain = GetTSCMain()

        pTCSMain.Delete()

        if pTCSMain.Create():
            m_pQAgency = pTCSMain.CreateAgency_Quest()
            m_pPCTAgency = pTCSMain.CreateAgency_Trigger()
            m_pObjAgency = pTCSMain.CreateAgency_Object()
        else:
            m_pQAgency = None
            m_pPCTAgency = None
            m_pObjAgency = None
    elif pMsg.Id == g_EventBusMove:
        m_OtherParam.HandleEvents(pMsg)
    elif pMsg.Id == g_EventDojo or pMsg.Id == g_EventDojoState or pMsg.Id == g_EventScrambleDefaultInfo:
        m_Dojo.HandleEvents(pMsg)
    else:
        CNtlSobPlayer.HandleEvents(pMsg)

    NTL_RETURNVOID()

def IsAvatarReady(self) -> "RwBool":
    if m_pFSMLayer:
        pStateBase = m_pFSMLayer.GetCurrentState()
        if not pStateBase:
            return False

        return pStateBase.IsActorActiveState()
    else:
        return False

def DeleteTSAgency(self) -> None:
    pTCSMain = GetTSCMain()
    if pTCSMain:
        pTCSMain.DeleteAgency_Quest()
        pTCSMain.DeleteAgency_Trigger()
        pTCSMain.DeleteAgency_Object()
        m_pQAgency = None
        m_pPCTAgency = None
        m_pObjAgency = None

# avooo' position & direction test
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
def SetPosition(self, pPos) -> None:
    if not pPos:
        return

    # avooo' position
    DBO_ASSERT(-INVALID_FLOAT < pPos.x, "min posX : " << pPos.x)
    DBO_ASSERT(-INVALID_FLOAT < pPos.y, "min posX : " << pPos.y)
    DBO_ASSERT(-INVALID_FLOAT < pPos.z, "min posX : " << pPos.z)

    DBO_ASSERT(INVALID_FLOAT > pPos.x, "max posX : " << pPos.x)
    DBO_ASSERT(INVALID_FLOAT > pPos.y, "max posX : " << pPos.y)
    DBO_ASSERT(INVALID_FLOAT > pPos.z, "max posX : " << pPos.z)

    v3Pos = *pPos
    if not GetSceneManager().GetAvailablePos(v3Pos):
        DBO_FAIL("unavailable avatar position. x : " << pPos.x << " y : " << pPos.y << " z : " << pPos.z)
        return

    CNtlSobFeelingActor.SetPosition(pPos)

# avooo's position & direction test
def SetDirection(self, pDir) -> None:
    if not pDir:
        return

    DBO_ASSERT(-INVALID_FLOAT < pDir.x, "min dirX : " << pDir.x)
    DBO_ASSERT(-INVALID_FLOAT < pDir.y, "min dirX : " << pDir.y)
    DBO_ASSERT(-INVALID_FLOAT < pDir.z, "min dirX : " << pDir.z)

    DBO_ASSERT(INVALID_FLOAT > pDir.x, "max dirX : " << pDir.x)
    DBO_ASSERT(INVALID_FLOAT > pDir.y, "max dirX : " << pDir.y)
    DBO_ASSERT(INVALID_FLOAT > pDir.z, "max dirX : " << pDir.z)

    CNtlSob.SetDirection(pDir)
