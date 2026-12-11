# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/Quest.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/Quest.cpp` (3060 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from QuestDropTable import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)
from item import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from TriggerManager import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from TriggerObject import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from DojoManager import *  # noqa: F403 (it is fine)
from DungeonManager import *  # noqa: F403 (it is fine)
from ScriptAlgoObjectManager import *  # noqa: F403 (it is fine)
from WpsAlgoObject import *  # noqa: F403 (it is fine)
from QuestProgress import *  # noqa: F403 (it is fine)
from TimeQuest import *  # noqa: F403 (it is fine)
from TqsAlgoObject import *  # noqa: F403 (it is fine)
from DojoWar import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pMapQuestInProgress.clear()
    setQuestItems.clear()
    m_pkOwner = None

    memset(m_stCQInfo.abyQCInfo, None, len(m_stCQInfo.abyQCInfo))

    m_byLastSlot = 0
    m_vErasedDungeonQuestIDs.clear()
    m_byGeneralQuestsCount = 0
    m_bySpecialQuestsCount = 0

def __del__(self):
    for d in :map<QUESTID, CQuestProgress*>.iterator it = m_pMapQuestInProgress.begin(); it != m_pMapQuestInProgress.end(); it += 1:
        pQuest = it.second
        SAFE_DELETE(pQuest)
    m_pMapQuestInProgress.clear()

    for t in :iterator it = setQuestItems.begin(); it != setQuestItems.end(); it += 1:
        pItem = *it
        SAFE_DELETE(pItem)
    setQuestItems.clear()


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def Create(self, player) -> None:
    m_pkOwner = player


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def StartQuest(self, tId, tcId) -> "CQuestProgress":
    pQuestProgress = CQuestProgress(m_pkOwner, tId, tcId, GetFreeSlotID())

    m_pMapQuestInProgress[tId] = pQuestProgress

    UpdateQuestCounter(True, tId)

    return pQuestProgress

#--------------------------------------------------------------------------------------//
#		ERASE PC QUEST
#--------------------------------------------------------------------------------------//
def EraseQuest(self, qId) -> None:
    dict.iterator it = m_pMapQuestInProgress.find(qId)
    if it != m_pMapQuestInProgress.end():
        pQuest = it.second
        m_pMapQuestInProgress.erase(it)

        if pQuest.GetWpsScriptID() != INVALID_DWORD and not IsDungeonQuestID(qId):  #if player erase escort quest or something so he leave the wps script | DOES NOT APPLY TO DUNGEON QUESTS
            pScript = m_pkOwner.GetScript(pQuest.GetWpsScriptID())

            if pScript:
                ERR_LOG(LOG_USER, "Erase Quest (ID:%u,PreTcID:%u,CurTcID:%u) with WPS-Script connected", pQuest.GetProgressInfo().tId, pQuest.GetProgressInfo().uData.sQInfoV0.sMainTSP.tcPreId, pQuest.GetProgressInfo().uData.sQInfoV0.sMainTSP.tcCurId)
                pScript.NotifyPlayerLeave(m_pkOwner.GetID())

            pQuest.SetWpsScriptID(INVALID_DWORD)

        # delete quest items
        pProgressInfo = pQuest.GetProgressInfo()

        if pProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId != NTL_TS_TC_ID_INVALID:
            pTrig = g_pTriggerManager.FindQuestFromTS(pProgressInfo.tId)

            pAct = pTrig.GetGroup(pProgressInfo.uData.sQInfoV0.tgExcCGroup).GetChildCont(pProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId)
            if pAct != None:
                pEntity = pAct.FindChildEntity(pProgressInfo.uData.sQInfoV0.sSToCEvtData.taId)
                if pEntity != None:
                    pEvt = pEntity
                    evtdata = pEvt.GetEvtData()

                    match pEvt.GetEvtDataType():
                        case eSTOC_EVT_DATA_TYPE_MOB_KILL_ITEM_CNT:
                            for i in range(0, evtdata.MAX_MOB_KILL):
                                if pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] > 0:
                                    DeleteQuestItem(evtdata.sMobKillItemCnt[i].uiMobLIIdx, pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i])
                        break

                        case eSTOC_EVT_DATA_TYPE_DELIVERY_ITEM:
                            for i in range(0, uSTOC_EVT_DATA.MAX_DELIVERY_ITEM):
                                if evtdata.sDeliveryItemCnt[i].uiItemIdx != INVALID_TBLIDX and pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] != 0:
                                    DeleteQuestItem(evtdata.sDeliveryItemCnt[i].uiItemIdx, evtdata.sDeliveryItemCnt[i].nItemCnt)
                        break

                        case eSTOC_EVT_DATA_TYPE_OBJECT_ITEM:
                            for i in range(0, uSTOC_EVT_DATA.MAX_OBJECT_ITEM):
                                if evtdata.sObjectItemCnt[i].uiItemIdx != INVALID_TBLIDX and pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] != 0:
                                    DeleteQuestItem(evtdata.sObjectItemCnt[i].uiItemIdx, evtdata.sObjectItemCnt[i].nItemCnt)
                        break

                        case eSTOC_EVT_DATA_TYPE_PUBLIC_MOB_ITEM_CNT:
                            for i in range(0, uSTOC_EVT_DATA.MAX_PUBLIC_MOB_ITEM):
                                if evtdata.sPublicMobItemCnt[i].uiItemIdx != INVALID_TBLIDX and pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] != 0:
                                    DeleteQuestItem(evtdata.sPublicMobItemCnt[i].uiItemIdx, evtdata.sPublicMobItemCnt[i].nItemCnt)
                        break

                        case eSTOC_EVT_DATA_TYPE_VISIT:
                            for i in range(0, uSTOC_EVT_DATA.MAX_VISIT_EVT):
                                if evtdata.sVisitEvt[i].uiItemTblIdx != INVALID_TBLIDX and pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] != 0:
                                    DeleteQuestItem(evtdata.sVisitEvt[i].uiItemTblIdx, 1)
                        break

                        case _:
                            break

        if IsDungeonQuestID(qId):
            m_vErasedDungeonQuestIDs.push_back(qId)

        RemoveSlotID(pQuest.GetProgressInfo().bySlotId)

        UpdateQuestCounter(False, qId)

        SAFE_DELETE(pQuest)


#--------------------------------------------------------------------------------------//
#		LOAD QUEST FROM DATABASE
#--------------------------------------------------------------------------------------//
def StartQuest(self, questinfo) -> None:
    pQuestProgress = CQuestProgress(m_pkOwner)

    pQuestProgress.SetProgressInfo(questinfo)
    m_pMapQuestInProgress[questinfo.tId] = pQuestProgress

    UpdateQuestCounter(True, questinfo.tId)


#--------------------------------------------------------------------------------------//
#		GET QUEST PROGRESS INFO
#--------------------------------------------------------------------------------------//
def GetQuestProgressInfo(self, tId) -> "sPROGRESS_QUEST_INFO":
    dict.iterator it = m_pMapQuestInProgress.find(tId)
    if m_pMapQuestInProgress.end() == it:
        return None

    pQuest = it.second
    if pQuest == None:
        return None

    return pQuest.GetProgressInfo()


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def GetQuestProgress(self, tId) -> "CQuestProgress":
    dict.iterator it = m_pMapQuestInProgress.find(tId)
    if m_pMapQuestInProgress.end() == it:
        return None

    return it.second


#--------------------------------------------------------------------------------------//
#		UPDATE QUEST EVT
#--------------------------------------------------------------------------------------//
def UpdateQuestEvt(self, SourceTblidx) -> None:
    app = g_pApp
    for d in :map<QUESTID, CQuestProgress*>.iterator it = m_pMapQuestInProgress.begin(); it != m_pMapQuestInProgress.end(); it += 1:
        pQuest = it.second
        if pQuest:
            pProgressInfo = pQuest.GetProgressInfo()

            if pProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId != NTL_TS_TC_ID_INVALID:
                pTrig = g_pTriggerManager.FindQuestFromTS(pProgressInfo.tId)

                pAct = pTrig.GetGroup(pProgressInfo.uData.sQInfoV0.tgExcCGroup).GetChildCont(pProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId)
                if pAct != None:
                    pEntity = pAct.FindChildEntity(pProgressInfo.uData.sQInfoV0.sSToCEvtData.taId)
                    if pEntity != None:
                        pEvt = pEntity
                        evtdata = pEvt.GetEvtData()

                        if pEvt.GetEvtDataType() == eSTOC_EVT_DATA_TYPE_MOB_KILL_CNT:  #KILL MONSTER
                            for i in range(0, evtdata.MAX_MOB_KILL):
                                if pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] < evtdata.sMobKillCnt[i].nMobCnt:
                                    mob = g_pTableContainer.GetMobTable().FindData(SourceTblidx)
                                    if mob:
                                        if mob.dwMobGroup == evtdata.sMobKillCnt[i].uiMobIdx:
                                            pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] += 1

                                            CNtlPacket packet(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                            res = packet.GetPacketData()
                                            res.wOpCode = GU_QUEST_SVREVT_UPDATE_NFY
                                            res.taId = pProgressInfo.uData.sQInfoV0.sSToCEvtData.taId
                                            res.tcId = pProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId
                                            res.tId = pProgressInfo.tId
                                            res.bySlot = i
                                            res.bySvrEvtType = eSTOC_EVT_DATA_TYPE_MOB_KILL_CNT
                                            res.uEvtData.sMobKillCnt.nCurMobCnt = pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i]
                                            packet.SetPacketLen(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                            g_pApp.Send(m_pkOwner.GetClientSessionID(), packet)

                                            break
                        elif pEvt.GetEvtDataType() == eSTOC_EVT_DATA_TYPE_MOB_KILL_ITEM_CNT:  # KILL MONSTER & RECEIVE ITEM
                            for i in range(0, evtdata.MAX_MOB_KILL_ITEM):
                                if pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] < evtdata.sMobKillItemCnt[i].nMobLICnt:
                                    mob = g_pTableContainer.GetMobTable().FindData(SourceTblidx)
                                    if mob:
                                        qDropTbldat = g_pTableContainer.GetQuestDropTable().FindData( mob.dropQuestTblidx )
                                        if qDropTbldat:
                                            for e in range(0, QUEST_ITEM_DROP_MAX_COUNT):
                                                if qDropTbldat.aQuestItemTblidx[e] == evtdata.sMobKillItemCnt[i].uiMobLIIdx:
                                                    if Dbo_CheckProbabilityF(qDropTbldat.aDropRate[e] * 100.) == True:
                                                        if CreateQuestItem(evtdata.sMobKillItemCnt[i].uiMobLIIdx, 1):
                                                            pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] += 1

                                                            CNtlPacket packet(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                                            res = packet.GetPacketData()
                                                            res.wOpCode = GU_QUEST_SVREVT_UPDATE_NFY
                                                            res.taId = pProgressInfo.uData.sQInfoV0.sSToCEvtData.taId
                                                            res.tcId = pProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId
                                                            res.tId = pProgressInfo.tId
                                                            res.bySlot = i
                                                            res.bySvrEvtType = eSTOC_EVT_DATA_TYPE_MOB_KILL_ITEM_CNT
                                                            res.uEvtData.sMobKillItemCnt.nCurMobLICnt = pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i]
                                                            packet.SetPacketLen(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                                            g_pApp.Send(m_pkOwner.GetClientSessionID(), packet)
                                                        break
                        elif pEvt.GetEvtDataType() == eSTOC_EVT_DATA_TYPE_PUBLIC_MOB_ITEM_CNT:  #kill any mob which has a +/- X lv difference
                            if pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[0] < evtdata.sPublicMobItemCnt[0].nItemCnt:
                                if Dbo_CheckProbabilityF(evtdata.sPublicMobItemCnt[0].fDropRate * 100.):
                                    if evtdata.sPublicMobItemCnt[0].uiRequireItemIdx != INVALID_TBLIDX:
                                        pRequiredItem = m_pkOwner.GetPlayerItemContainer().GetItemByIdx(evtdata.sPublicMobItemCnt[0].uiRequireItemIdx)
                                        if pRequiredItem == None:
                                            return

                                    pMobTbldat = g_pTableContainer.GetMobTable().FindData(SourceTblidx)
                                    if pMobTbldat:
                                        if m_pkOwner.GetLevel() <= pMobTbldat.byLevel + pEvt.GetEvtSubCondData().sLevelDiffLess.nLevelDiff and m_pkOwner.GetLevel() >= pMobTbldat.byLevel - pEvt.GetEvtSubCondData().sLevelDiffLess.nLevelDiff:
                                            pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[0] += 1

                                            CNtlPacket packet(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                            res = packet.GetPacketData()
                                            res.wOpCode = GU_QUEST_SVREVT_UPDATE_NFY
                                            res.taId = pProgressInfo.uData.sQInfoV0.sSToCEvtData.taId
                                            res.tcId = pProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId
                                            res.tId = pProgressInfo.tId
                                            res.bySlot = 0
                                            res.bySvrEvtType = eSTOC_EVT_DATA_TYPE_PUBLIC_MOB_ITEM_CNT
                                            res.uEvtData.sCustomEvtCnt.nCurCnt = pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[0]
                                            packet.SetPacketLen(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                            g_pApp.Send(m_pkOwner.GetClientSessionID(), packet)
                        elif pEvt.GetEvtDataType() == eSTOC_EVT_DATA_TYPE_CUSTOM_EVT_CNT:
                            for i in range(0, evtdata.MAX_MOB_KILL):
                                if evtdata.sCustomEvtCnt[i].uiCustomEvtID == SourceTblidx:
                                    if pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] < evtdata.sCustomEvtCnt[i].nMaxCnt:
                                        pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] += 1

                                        CNtlPacket packet(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                        res = packet.GetPacketData()
                                        res.wOpCode = GU_QUEST_SVREVT_UPDATE_NFY
                                        res.taId = pProgressInfo.uData.sQInfoV0.sSToCEvtData.taId
                                        res.tcId = pProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId
                                        res.tId = pProgressInfo.tId
                                        res.bySlot = i
                                        res.bySvrEvtType = eSTOC_EVT_DATA_TYPE_CUSTOM_EVT_CNT
                                        res.uEvtData.sCustomEvtCnt.nCurCnt = pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i]
                                        packet.SetPacketLen(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                        g_pApp.Send(m_pkOwner.GetClientSessionID(), packet)

                                        return

                        elif pEvt.GetEvtDataType() == eSTOC_EVT_DATA_TYPE_VISIT:
                            #	//NTL_PRINT(PRINT_APP,"MobId %d nCurMobLICnt %d nMobLICnt %d uiMobLIIdx %d\n",MobId, evtdata.sMobKillItemCnt->nCurMobLICnt, evtdata.sMobKillItemCnt->nMobLICnt, evtdata.sMobKillItemCnt->uiMobLIIdx);
                            for i in range(0, uSTOC_EVT_DATA.MAX_VISIT_EVT):
                                if m_pkOwner.GetWorldTblidx() == pEvt.GetEvtData().sVisitEvt[i].uiWorldTblIdx:
                                    if pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] == 0:
                                        if pEvt.GetEvtData().sVisitEvt[i].byObjType == OBJTYPE_NPC or pEvt.GetEvtData().sVisitEvt[i].byObjType == OBJTYPE_TOBJECT:
                                            if pEvt.GetEvtData().sVisitEvt[i].uiObjTblIdx == SourceTblidx:
                                                pProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] = SourceTblidx

                                                CNtlPacket packet(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                                res = packet.GetPacketData()
                                                res.wOpCode = GU_QUEST_SVREVT_UPDATE_NFY
                                                res.taId = pProgressInfo.uData.sQInfoV0.sSToCEvtData.taId
                                                res.tcId = pProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId
                                                res.tId = pProgressInfo.tId
                                                res.bySlot = i
                                                res.bySvrEvtType = eSTOC_EVT_DATA_TYPE_VISIT
                                                res.uEvtData.sVisitEvt.bCompleted = True
                                                packet.SetPacketLen(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                                g_pApp.Send(m_pkOwner.GetClientSessionID(), packet)

                                                break
                    else:
                        ERR_LOG(LOG_QUEST, "QUEST UpdateQuestEvt FindChildEntity Faile taid %d tId %d ", pProgressInfo.uData.sQInfoV0.sSToCEvtData.taId, pProgressInfo.tId)
                        pProgressInfo.uData.sQInfoV0.tcQuestInfo = pAct.GetErrorLinkID()
                        break
                else:
                    ERR_LOG(LOG_QUEST, "QUEST UpdateQuestEvt CDboTSContGAct Failed tcId %d tId %d ", pProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId, pProgressInfo.tId)
                    break


#--------------------------------------------------------------------------------------//
#		UPDATE QUEST / TS
#--------------------------------------------------------------------------------------//
def Update(self, dwTickDiff) -> None:
    for d in :map<QUESTID, CQuestProgress*>.iterator it = m_pMapQuestInProgress.begin(); it != m_pMapQuestInProgress.end(); it += 1:
        pQuest = it.second
        if pQuest:
            pQuest.TickProcess(dwTickDiff)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def GetFreeSlotID(self) -> "BYTE":
    bySlot = INVALID_BYTE

    if m_vSlotVec.size() > 0:
        bySlot = m_vSlotVec.front()
        m_vSlotVec.erase(m_vSlotVec.begin())
    else:
        bySlot = m_byLastSlot += 1

    return bySlot

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RemoveSlotID(self, bySlot) -> None:
    m_vSlotVec.push_back(bySlot)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def SaveQuestProgress(self) -> None:
    app = g_pApp

    for d in :map<QUESTID, CQuestProgress*>.iterator it = m_pMapQuestInProgress.begin(); it != m_pMapQuestInProgress.end(); it += 1:
        pQuest = it.second
        if pQuest:
            quest = pQuest.GetProgressInfo()

            if not CanStoreQuestInDatabase(quest.tId):  #only normal quests can be stored in database !
                continue

            if quest.uData.sQInfoV0.wQState != eTS_SVR_STATE_ERROR:
                CNtlPacket pQry(len(sGQ_QUEST_PROGRESS_DATA_CREATE_REQ))
                rQry = pQry.GetPacketData()
                rQry.wOpCode = GQ_QUEST_PROGRESS_DATA_CREATE_REQ
                rQry.charId = m_pkOwner.GetCharID()
                rQry.handle = m_pkOwner.GetID()
                memcpy(rQry.progressInfo, quest, len(sPROGRESS_QUEST_INFO))
                rQry.bIsComplete = False
                pQry.SetPacketLen(len(sGQ_QUEST_PROGRESS_DATA_CREATE_REQ))
                app.SendTo(app.GetQueryServerSession(), pQry)



#--------------------------------------------------------------------------------------//
#		ADD QUEST ITEM
#--------------------------------------------------------------------------------------//
def AddQuestItemData(self, data) -> None:
    newdata = sQUESTITEM_DATA
    memcpy(newdata,data,len(sQUESTITEM_DATA))

    setQuestItems.insert(newdata)
def AddQuestItemData(self, itemid, count, pos) -> None:
    newdata = sQUESTITEM_DATA
    newdata.byCurStackCount = count
    newdata.byPos = pos
    newdata.tblidx = itemid

    setQuestItems.insert(newdata)
#--------------------------------------------------------------------------------------//
#		REMOVE QUEST ITEM
#--------------------------------------------------------------------------------------//
def RemQuestItemData(self, byPos) -> None:
    for t in :iterator it = setQuestItems.begin(); it != setQuestItems.end(); it += 1:
        item = *it
        if item.byPos == byPos:
            setQuestItems.erase(it)
            del item
            break
#--------------------------------------------------------------------------------------//
#		GET QUEST ITEM DATA
#--------------------------------------------------------------------------------------//
def GetQuestItemData(self, byPos) -> "sQUESTITEM_DATA":
    for t in :iterator it = setQuestItems.begin(); it != setQuestItems.end(); it += 1:
        item = *it
        if item.byPos == byPos:
            return item

    return None
#--------------------------------------------------------------------------------------//
#		GET FREE QUEST INVENTORY POS
#--------------------------------------------------------------------------------------//
def GetFreeQuestInvPos(self) -> "BYTE":
    for pos in range(0, NTL_QUEST_INVENTORY_SLOT_COUNT):
        if GetQuestItemData(pos) == None:
            return pos

    return INVALID_BYTE
#--------------------------------------------------------------------------------------//
#		RETURN ITEM POS
#--------------------------------------------------------------------------------------//
def ReturnItemPos(self, ItemTblidx) -> "BYTE":
    for t in :iterator it = setQuestItems.begin(); it != setQuestItems.end(); it += 1:
        qItem = *it
        if qItem.tblidx == ItemTblidx:
            return qItem.byPos

    return INVALID_BYTE
#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def GetQuestItemData(self, ItemTblidx) -> "sQUESTITEM_DATA":
    for t in :iterator it = setQuestItems.begin(); it != setQuestItems.end(); it += 1:
        qItem = *it
        if qItem.tblidx == ItemTblidx:
            return qItem

    return None
#--------------------------------------------------------------------------------------//
#		CREATE QUEST ITEM. Return true on update and create. return false if create/update failed
#--------------------------------------------------------------------------------------//
def CreateQuestItem(self, ItemTblidx, byCount) -> "bool":
    app = g_pApp
    byUpdateType = eQUEST_ITEM_UPDATE_TYPE_CREATE

    pQuestItemTbldat = g_pTableContainer.GetQuestItemTable().FindData(ItemTblidx)
    if pQuestItemTbldat == None:
        return False

    qItem = GetQuestItemData(ItemTblidx)
    if qItem:
        if qItem.byCurStackCount + byCount < 255:  #Quest items max stack is 254
            byUpdateType = eQUEST_ITEM_UPDATE_TYPE_UPDATE

    if byUpdateType == eQUEST_ITEM_UPDATE_TYPE_UPDATE:
        qItem.byCurStackCount += byCount  #update map

        CNtlPacket pQry(len(sGQ_QUEST_ITEM_CREATE_REQ))
        rQry = pQry.GetPacketData()
        rQry.wOpCode = GQ_QUEST_ITEM_CREATE_REQ
        rQry.charId = m_pkOwner.GetCharID()
        rQry.handle = m_pkOwner.GetID()
        rQry.aItems.byUpdateType = eQUEST_ITEM_UPDATE_TYPE_UPDATE
        rQry.aItems.byCurCount = qItem.byCurStackCount
        rQry.aItems.byPos = qItem.byPos
        rQry.aItems.itemTblidx = qItem.tblidx
        pQry.SetPacketLen(len(sGQ_QUEST_ITEM_CREATE_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)


        CNtlPacket packet(len(sGU_QUEST_ITEM_UPDATE_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_QUEST_ITEM_UPDATE_NFY
        res.byCurCount = qItem.byCurStackCount
        res.byPos = qItem.byPos
        packet.SetPacketLen(len(sGU_QUEST_ITEM_UPDATE_NFY))
        app.Send(m_pkOwner.GetClientSessionID(), packet)

        return True
    else:
        byPos = GetFreeQuestInvPos()

        if byPos == INVALID_BYTE:
            return False

        CNtlPacket pQry(len(sGQ_QUEST_ITEM_CREATE_REQ))
        rQry = pQry.GetPacketData()
        rQry.wOpCode = GQ_QUEST_ITEM_CREATE_REQ
        rQry.charId = m_pkOwner.GetCharID()
        rQry.handle = m_pkOwner.GetID()
        rQry.aItems.byUpdateType = eQUEST_ITEM_UPDATE_TYPE_CREATE
        rQry.aItems.byCurCount = byCount
        rQry.aItems.byPos = byPos
        rQry.aItems.itemTblidx = ItemTblidx
        pQry.SetPacketLen(len(sGQ_QUEST_ITEM_CREATE_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)

        AddQuestItemData(ItemTblidx, byCount, byPos)

        CNtlPacket packet(len(sGU_QUEST_ITEM_CREATE_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_QUEST_ITEM_CREATE_NFY
        res.byCurCount = byCount
        res.byPos = byPos
        res.qItemTblidx = ItemTblidx
        packet.SetPacketLen(len(sGU_QUEST_ITEM_CREATE_NFY))
        g_pApp.Send(m_pkOwner.GetClientSessionID(), packet)

        return True

    return False
#--------------------------------------------------------------------------------------//
#		DELETE QUEST ITEM
#--------------------------------------------------------------------------------------//
def DeleteQuestItem(self, byPos) -> None:
    if byPos == INVALID_BYTE:
        return

    app = g_pApp

    CNtlPacket packet(len(sGU_QUEST_ITEM_DELETE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_QUEST_ITEM_DELETE_RES
    res.byDeletePos = byPos
    res.wResultCode = GAME_SUCCESS
    packet.SetPacketLen(len(sGU_QUEST_ITEM_DELETE_RES))
    app.Send(m_pkOwner.GetClientSessionID(), packet)

    CNtlPacket packet2(len(sGU_QUEST_ITEM_DELETE_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_QUEST_ITEM_DELETE_NFY
    res2.byDeletePos = byPos
    packet2.SetPacketLen(len(sGU_QUEST_ITEM_DELETE_NFY))
    app.Send(m_pkOwner.GetClientSessionID(), packet2)

    CNtlPacket pQry(len(sGQ_QUEST_ITEM_DELETE_REQ))
    rQry = pQry.GetPacketData()
    rQry.wOpCode = GQ_QUEST_ITEM_DELETE_REQ
    rQry.charId = m_pkOwner.GetCharID()
    rQry.handle = m_pkOwner.GetID()
    rQry.aItems.byUpdateType = eQUEST_ITEM_UPDATE_TYPE_DELETE
    rQry.aItems.byPos = byPos
    pQry.SetPacketLen(len(sGQ_QUEST_ITEM_DELETE_REQ))
    app.SendTo(app.GetQueryServerSession(), pQry)

    RemQuestItemData(byPos)
def DeleteQuestItem(self, ItemTblidx, nCount) -> None:
    app = g_pApp

    itemdelcount = nCount
    it = setQuestItems.begin()

    nLoopCount = 0

    while it != setQuestItems.end():
        nLoopCount += 1

        if nLoopCount > 1000:
            ERR_LOG(LOG_SYSTEM,"INFINITE LOOP FOUND")

        qItem = *it
        if qItem and qItem.tblidx == ItemTblidx and itemdelcount > 0:
            if itemdelcount >= qItem.byCurStackCount:  #delete all
                CNtlPacket pQry(len(sGQ_QUEST_ITEM_DELETE_REQ))
                rQry = pQry.GetPacketData()
                rQry.wOpCode = GQ_QUEST_ITEM_DELETE_REQ
                rQry.charId = m_pkOwner.GetCharID()
                rQry.handle = m_pkOwner.GetID()
                rQry.aItems.byUpdateType = eQUEST_ITEM_UPDATE_TYPE_DELETE
                rQry.aItems.byPos = qItem.byPos
                pQry.SetPacketLen(len(sGQ_QUEST_ITEM_DELETE_REQ))
                app.SendTo(app.GetQueryServerSession(), pQry)

                CNtlPacket packet2(len(sGU_QUEST_ITEM_DELETE_NFY))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GU_QUEST_ITEM_DELETE_NFY
                res2.byDeletePos = qItem.byPos
                packet2.SetPacketLen(len(sGU_QUEST_ITEM_DELETE_NFY))
                app.Send(m_pkOwner.GetClientSessionID(), packet2)

                itemdelcount -= qItem.byCurStackCount
                it = setQuestItems.erase(it)
                SAFE_DELETE(qItem)
            elif itemdelcount < qItem.byCurStackCount:  #update stack
                qItem.byCurStackCount -= itemdelcount  #update map

                CNtlPacket pQry(len(sGQ_QUEST_ITEM_CREATE_REQ))
                rQry = pQry.GetPacketData()
                rQry.wOpCode = GQ_QUEST_ITEM_CREATE_REQ
                rQry.charId = m_pkOwner.GetCharID()
                rQry.handle = m_pkOwner.GetID()
                rQry.aItems.byUpdateType = eQUEST_ITEM_UPDATE_TYPE_UPDATE
                rQry.aItems.byCurCount = qItem.byCurStackCount
                rQry.aItems.byPos = qItem.byPos
                rQry.aItems.itemTblidx = qItem.tblidx
                pQry.SetPacketLen(len(sGQ_QUEST_ITEM_CREATE_REQ))
                app.SendTo(app.GetQueryServerSession(), pQry)


                CNtlPacket packet(len(sGU_QUEST_ITEM_UPDATE_NFY))
                res = packet.GetPacketData()
                res.wOpCode = GU_QUEST_ITEM_UPDATE_NFY
                res.byCurCount = qItem.byCurStackCount
                res.byPos = qItem.byPos
                packet.SetPacketLen(len(sGU_QUEST_ITEM_UPDATE_NFY))
                app.Send(m_pkOwner.GetClientSessionID(), packet)

                itemdelcount = 0
                break
            else:
                it += 1
        else:
            it += 1

#--------------------------------------------------------------------------------------//
#		MOVE QUEST ITEM
#--------------------------------------------------------------------------------------//
def MoveQuestItem(self, byPos, byNewPos) -> None:
    app = g_pApp
    destitem = self.GetQuestItemData(byNewPos)
    srcitem = self.GetQuestItemData(byPos)

    if srcitem == None:
        return

    if destitem == None:  #if dest item null then we only move the item
        CNtlPacket pQry(len(sGQ_QUEST_ITEM_MOVE_REQ))
        rQry = pQry.GetPacketData()
        rQry.wOpCode = GQ_QUEST_ITEM_MOVE_REQ
        rQry.charId = m_pkOwner.GetCharID()
        rQry.handle = m_pkOwner.GetID()
        rQry.byDestPos = byNewPos
        rQry.bySrcPos = byPos
        rQry.dwSrcTblidx = srcitem.tblidx
        pQry.SetPacketLen(len(sGQ_QUEST_ITEM_MOVE_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)

        CNtlPacket packet(len(sGU_QUEST_ITEM_MOVE_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_QUEST_ITEM_MOVE_RES
        res.wResultCode = GAME_SUCCESS
        res.byDestPos = byNewPos
        res.bySrcPos = byPos
        res.dwDestTblidx = INVALID_TBLIDX
        res.dwSrcTblidx = srcitem.tblidx
        packet.SetPacketLen(len(sGU_QUEST_ITEM_MOVE_RES))
        app.Send(m_pkOwner.GetClientSessionID(), packet)

        srcitem.byPos = byNewPos
    else:  #else dest item NOT NULL. We switch item.
        CNtlPacket pQry(len(sGQ_QUEST_ITEM_MOVE_REQ))
        rQry = pQry.GetPacketData()
        rQry.wOpCode = GQ_QUEST_ITEM_CREATE_REQ
        rQry.charId = m_pkOwner.GetCharID()
        rQry.handle = m_pkOwner.GetID()
        rQry.byDestPos = byNewPos
        rQry.bySrcPos = byPos
        rQry.dwSrcTblidx = srcitem.tblidx
        rQry.dwDestTblidx = destitem.tblidx
        pQry.SetPacketLen(len(sGQ_QUEST_ITEM_MOVE_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)

        CNtlPacket packet(len(sGU_QUEST_ITEM_MOVE_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_QUEST_ITEM_MOVE_RES
        res.wResultCode = GAME_SUCCESS
        res.byDestPos = byNewPos
        res.bySrcPos = byPos
        res.dwDestTblidx = destitem.tblidx
        res.dwSrcTblidx = srcitem.tblidx
        packet.SetPacketLen(len(sGU_QUEST_ITEM_MOVE_RES))
        app.Send(m_pkOwner.GetClientSessionID(), packet)

        srcitem.byPos = byNewPos
        destitem.byPos = byPos


#--------------------------------------------------------------------------------------//
#		UPDATE QUEST EVT // CALLED ON DBO_ACT_TYPE_ID_ACT_QITEM
#--------------------------------------------------------------------------------------//
def UpdateQuestObjectItemEvt(self, qId, ItemTblidx, byCount) -> "WORD":
    quest = GetQuestProgressInfo(qId)
    if quest:
        pTrig = g_pTriggerManager.FindQuestFromTS(quest.tId)
        if pTrig:
            pAct = pTrig.GetGroup(quest.uData.sQInfoV0.tgExcCGroup).GetChildCont(quest.uData.sQInfoV0.sSToCEvtData.tcId)  #check if create item by stoc event
            if pAct:
                pEntity = pAct.FindChildEntity(quest.uData.sQInfoV0.sSToCEvtData.taId)
                if pEntity:
                    pEvt = pEntity
                    evtdata = pEvt.GetEvtData()

                    for i in range(0, evtdata.MAX_OBJECT_ITEM):
                        if evtdata.sObjectItemCnt[i].uiItemIdx == ItemTblidx:
                            if quest.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] >= evtdata.sObjectItemCnt[i].nItemCnt:
                                return GAME_TS_WARNING_ALREADY_VISITED

                            quest.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] += byCount

                            byCreateCnt = byCount

                            if quest.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] > evtdata.sObjectItemCnt[i].nItemCnt:
                                byCreateCnt = quest.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] - evtdata.sObjectItemCnt[i].nItemCnt

                                quest.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] = evtdata.sObjectItemCnt[i].nItemCnt

                            if CreateQuestItem(ItemTblidx, byCreateCnt):
                                CNtlPacket packet(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                res = packet.GetPacketData()
                                res.wOpCode = GU_QUEST_SVREVT_UPDATE_NFY
                                res.taId = quest.uData.sQInfoV0.sSToCEvtData.taId
                                res.tcId = quest.uData.sQInfoV0.sSToCEvtData.tcId
                                res.tId = quest.tId
                                res.bySlot = i
                                res.bySvrEvtType = eSTOC_EVT_DATA_TYPE_OBJECT_ITEM
                                res.uEvtData.sObjectItemCnt.nCurItemCnt = quest.uData.sQInfoV0.sSToCEvtData.m_aUserData[i]
                                packet.SetPacketLen(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                                m_pkOwner.SendPacket(packet)

                                return RESULT_SUCCESS
                            else:
                                quest.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] = UnsignedSafeDecrease<UINT32>(quest.uData.sQInfoV0.sSToCEvtData.m_aUserData[i], byCreateCnt)
                                return GAME_TS_WARNING_QUEST_INVENTORY_IS_FULL
            elif quest.uData.sQInfoV0.sSToCEvtData.tcId == NTL_TS_TC_ID_INVALID:  #If we dont create item by stoc event
                if CreateQuestItem(ItemTblidx, byCount):
                    return RESULT_SUCCESS
                else:
                    return GAME_TS_WARNING_QUEST_INVENTORY_IS_FULL

    return RESULT_FAIL


#--------------------------------------------------------------------------------------//
#		ADD COMPLETED QUEST
#--------------------------------------------------------------------------------------//
def SetQuestCompleteInfo(self, stCQInfo) -> None:
    memcpy( m_stCQInfo, stCQInfo, len(stCQInfo) )
#--------------------------------------------------------------------------------------//
#		CHECK IF QUEST HAS BEEN FINISHED
#--------------------------------------------------------------------------------------//
def HasBeenClearQuest(self, tId) -> "bool":
    if tId >= eQUEST_ID_RANGE_QUEST_MAX:
        #NTL_PRINT(PRINT_APP,"Over the max quest id. Info[%d]", tId );
        return True

    nShift = (tId % eCOMPLETE_QUEST_QUEST_PER_BYTE) * eCOMPLETE_QUEST_STATE_MAX

    if m_stCQInfo.abyQCInfo[tId / eCOMPLETE_QUEST_QUEST_PER_BYTE] & (eCOMPLETE_QUEST_STATE_CLEAR << nShift):
        return True

    return False
#--------------------------------------------------------------------------------------//
#		SET QUEST COMPLETED
#--------------------------------------------------------------------------------------//
def SetClearQuest(self, tId) -> None:
    if tId >= eQUEST_ID_RANGE_QUEST_MAX:
        #NTL_PRINT(PRINT_APP,"Over the max quest id. Info[%d]", tId );
        return

    if HasBeenClearQuest(tId):
        return

    nShift = (tId % eCOMPLETE_QUEST_QUEST_PER_BYTE) * eCOMPLETE_QUEST_STATE_MAX

    BIT_FLAG_SET(m_stCQInfo.abyQCInfo[tId / eCOMPLETE_QUEST_QUEST_PER_BYTE], eCOMPLETE_QUEST_STATE_CLEAR << nShift)

    if m_pkOwner:
        m_pkOwner.RefreshDwcConditions(True)  # completed quests are a dwc admission condition

def UnsetClearQuest(self, tId) -> None:
    nShift = (tId % eCOMPLETE_QUEST_QUEST_PER_BYTE) * eCOMPLETE_QUEST_STATE_MAX

    BIT_FLAG_UNSET(m_stCQInfo.abyQCInfo[tId / eCOMPLETE_QUEST_QUEST_PER_BYTE], eCOMPLETE_QUEST_STATE_CLEAR << nShift)

def GetClearQuestCount(self) -> "DWORD":
    dwCount = 0

    for i in range(0, _countof(m_stCQInfo.abyQCInfo)):
        while True:  # was: for(BYTE byBits = m_stCQInfo.abyQCInfo[i]; byBits; byBits &= byBits - 1)  TODO(snake): figure out what this loop does
            dwCount += 1

    return dwCount


#--------------------------------------------------------------------------------------//
#		CHECK QUEST ENTITY
#--------------------------------------------------------------------------------------//
def ProgressTsEntity(self, pEntity, tId, pQuestProgress, pTrigger=None*/) -> "WORD":
    #NTL_PRINT(PRINT_APP, "ENTITY-PROCESS: %s tId %d -", pEntity->GetClassNameA(), tId);

    qinfo = None

    if pQuestProgress:
        qinfo = pQuestProgress.GetProgressInfo()

    match pEntity.GetEntityType():
        case DBO_COND_TYPE_ID_CHECK_LVL:  #Check pc level
            nLvl = m_pkOwner.GetLevel()
            pLvl = pEntity

            if nLvl < pLvl.GetMinLvl() or nLvl > pLvl.GetMaxLvl():  #check if pc lower than min lv or higher than max lv
                return GAME_TS_WARNING_WRONG_CONDITION

        break
        case DBO_COND_TYPE_ID_CHECK_PCCLS:  #check pc class
            pClass = pEntity

            if not (pClass.GetClsFlags() & (1 << m_pkOwner.GetClass())):
                ERR_LOG(LOG_QUEST, "Quest %u class check failed %u and %u", tId, pClass.GetClsFlags(), 1 << m_pkOwner.GetClass())
                return GAME_TS_WARNING_WRONG_CONDITION
        break
        case DBO_COND_TYPE_ID_CHECK_PCRACE:  #check pc race
            pRace = pEntity

            if not (pRace.GetRaceFlags() & (1 << m_pkOwner.GetRace())):
                ERR_LOG(LOG_QUEST, "Quest %u race check failed %u and %u", tId, pRace.GetRaceFlags(), 1 << m_pkOwner.GetRace())
                return GAME_TS_WARNING_WRONG_CONDITION
        break
        case DBO_COND_TYPE_ID_CHECK_QITEM:  #check if pc got quest item
            pQItem = pEntity
            nSum = 0
            for i in range(0, NTL_QUEST_INVENTORY_SLOT_COUNT):
                qitemdaa = m_pkOwner.GetQuests().GetQuestItemData( i )
                if qitemdaa:
                    if qitemdaa.tblidx == pQItem.GetItemIdx():
                        nSum += qitemdaa.byCurStackCount

            if CheckQuestItem(pQItem.GetCheckType(), nSum, pQItem.GetItemCnt()) == False:
                return GAME_TS_WARNING_WRONG_CONDITION
        break
        case DBO_COND_TYPE_ID_CHECK_CLRQST:  #check clear quest
            pClrQst = pEntity

            # info
            # "not" is in every quest 0

            #Temporary disabled.


            #	NTL_PRINT(PRINT_APP,"QUEST-START: DBO_COND_TYPE_ID_CHECK_CLRQST GetNumOfNextQidLink %d", pClrQst->GetNumOfNextQidLink());
            it: "list.const_iterator" = None

            #check if previous quests
            AndList = pClrQst.GetAndIdList()
            if not AndList.empty():
                bCleared = True
                for it in range(AndList.begin(), AndList.end()):
                    bCleared = self.HasBeenClearQuest( *it )

                    if not bCleared:  #check if quest XX is not completed
                        return GAME_TS_WARNING_WRONG_CONDITION

            # check next quests | important: the client does not do this check but on server we must check it.
            if pClrQst.GetFlink() == True:
                if pClrQst.GetNumOfNextQidLink() > 0:
                    bNextCleared = False
                    for i in range(0, pClrQst.GetNumOfNextQidLink()):
                        if i == 0:
                            bNextCleared = self.HasBeenClearQuest(pClrQst.BeginNextQidLink())

                            #	if(bNextCleared)
                            #		printf("A Qid %u already cleared... wtf? \n", pClrQst->BeginNextQidLink());
                        else:
                            bNextCleared = self.HasBeenClearQuest(pClrQst.NextNextQidLink())

                            #	if (bNextCleared)
                            #		printf("B Qid %u already cleared... wtf? \n", pClrQst->NextNextQidLink());
                        if bNextCleared:  #check if quest XX has been cleared (should not happen)
                            return GAME_TS_WARNING_WRONG_CONDITION
        break
        case DBO_COND_TYPE_ID_CHECK_STOCEVT:  #Check for example kill mob count, have item count (check server to client evt)
            pCont = pEntity

            if qinfo == None:
                ERR_LOG(LOG_QUEST, "QUEST: Quest-ID %u. qinfo is NULL")
                return RESULT_SUCCESS

            pTmpGroup = pEntity.GetParent().GetParent()
            if pTmpGroup == None:
                ERR_LOG(LOG_QUEST, "QUEST: Quest-ID %u Could not find group parent. TA %u, TC %u", tId, qinfo.uData.sQInfoV0.sSToCEvtData.taId, qinfo.uData.sQInfoV0.sSToCEvtData.tcId)
                return GAME_TS_WARNING_WRONG_CONDITION

            pTmpAct = pTmpGroup.GetChildCont(qinfo.uData.sQInfoV0.sSToCEvtData.tcId)
            if pTmpAct == None:
                ERR_LOG(LOG_QUEST, "QUEST: Quest-ID %u Could not find CDboTSContGAct. TA %u, TC %u", tId, qinfo.uData.sQInfoV0.sSToCEvtData.taId, qinfo.uData.sQInfoV0.sSToCEvtData.tcId)
                return GAME_TS_WARNING_WRONG_CONDITION

            pActSToCEvt = pTmpAct.FindChildEntity(qinfo.uData.sQInfoV0.sSToCEvtData.taId)
            if pActSToCEvt == None:
                ERR_LOG(LOG_QUEST, "QUEST: Quest-ID %u Could not find CDboTSActSToCEvt. TA %u, TC %u", tId, qinfo.uData.sQInfoV0.sSToCEvtData.taId, qinfo.uData.sQInfoV0.sSToCEvtData.tcId)
                return GAME_TS_WARNING_WRONG_CONDITION

            match pCont.GetSToCEvtDataType():
                case eSTOC_EVT_DATA_TYPE_MOB_KILL_CNT:
                    bRet = True
                    for i in range(0, uSTOC_EVT_DATA.MAX_MOB_KILL):
                        if 0xffffffff == pActSToCEvt.GetEvtData().sMobKillCnt[i].uiMobIdx:
                            continue

                        bRet = (pActSToCEvt.GetEvtData().sMobKillCnt[i].nMobCnt <= qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] ) ? True : False

                        if bRet == False:
                            return GAME_TS_WARNING_WRONG_CONDITION
                break

                case eSTOC_EVT_DATA_TYPE_MOB_KILL_ITEM_CNT:
                    bRet = True
                    for i in range(0, uSTOC_EVT_DATA.MAX_MOB_KILL_ITEM):
                        if 0xffffffff == pActSToCEvt.GetEvtData().sMobKillItemCnt[i].uiMobLIIdx:
                            continue

                        bRet = (pActSToCEvt.GetEvtData().sMobKillItemCnt[i].nMobLICnt <= qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i]) ? True : False

                        if bRet == False:
                            return GAME_TS_WARNING_WRONG_CONDITION
                break

                case eSTOC_EVT_DATA_TYPE_DELIVERY_ITEM:
                    bRet = True
                    for i in range(0, uSTOC_EVT_DATA.MAX_DELIVERY_ITEM):
                        if 0xffffffff == pActSToCEvt.GetEvtData().sDeliveryItemCnt[i].uiItemIdx:
                            continue

                        bRet = (pActSToCEvt.GetEvtData().sDeliveryItemCnt[i].nItemCnt <= qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i]) ? True : False

                        if bRet == False:
                            return GAME_TS_WARNING_WRONG_CONDITION
                break

                case eSTOC_EVT_DATA_TYPE_OBJECT_ITEM:
                    bRet = True
                    for i in range(0, uSTOC_EVT_DATA.MAX_OBJECT_ITEM):
                        if 0xffffffff == pActSToCEvt.GetEvtData().sObjectItemCnt[i].uiItemIdx:
                            continue

                        bRet = (pActSToCEvt.GetEvtData().sObjectItemCnt[i].nItemCnt <= qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i]) ? True : False

                        if bRet == False:
                            return GAME_TS_WARNING_WRONG_CONDITION
                break

                case eSTOC_EVT_DATA_TYPE_PUBLIC_MOB_ITEM_CNT:
                    bRet = True
                    for i in range(0, uSTOC_EVT_DATA.MAX_PUBLIC_MOB_ITEM):
                        if 0xffffffff == pActSToCEvt.GetEvtData().sPublicMobItemCnt[i].uiItemIdx:
                            continue

                        bRet = (pActSToCEvt.GetEvtData().sPublicMobItemCnt[i].nItemCnt <= qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i]) ? True : False

                        if bRet == False:
                            return GAME_TS_WARNING_WRONG_CONDITION
                break

                case eSTOC_EVT_DATA_TYPE_CUSTOM_EVT_CNT:
                    bRet = True
                    for i in range(0, uSTOC_EVT_DATA.MAX_CUSTOM_EVT_CNT):
                        if 0xffffffff == pActSToCEvt.GetEvtData().sCustomEvtCnt[i].uiCustomEvtID:
                            continue

                        bRet = (pActSToCEvt.GetEvtData().sCustomEvtCnt[i].nMaxCnt <= qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i]) ? True : False

                        if bRet == False:
                            return GAME_TS_WARNING_WRONG_CONDITION
                break

                case eSTOC_EVT_DATA_TYPE_VISIT:
                    bRet = True
                    for i in range(0, uSTOC_EVT_DATA.MAX_VISIT_EVT):
                        if 0xffffffff == pActSToCEvt.GetEvtData().sVisitEvt[i].uiObjTblIdx:
                            continue

                        bRet = (pActSToCEvt.GetEvtData().sVisitEvt[i].uiObjTblIdx == qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i]) ? True : False

                        if bRet == False:
                            return GAME_TS_WARNING_WRONG_CONDITION
                break

                case _:
                    break


        break
        case DBO_COND_TYPE_ID_CHECK_ITEM:
            pItem = pEntity
            # //NTL_PRINT(PRINT_APP,"QUEST-START: PC CHECK ITEM IDX(%d) AND QTY(%d)", pItem->GetItemIdx(), pItem->GetItemCnt());
            itemcheck = m_pkOwner.GetPlayerItemContainer().GetItemByIdx(pItem.GetItemIdx())
            if itemcheck:
                if itemcheck.GetCount() < pItem.GetItemCnt():
                    return GAME_TS_WARNING_WRONG_CONDITION

            else:
                return GAME_TS_WARNING_CANNOT_FIND_QUEST_ITEM
        break
        case DBO_COND_TYPE_ID_CHECK_IN_WORLD:
            pWorld = pEntity
            if m_pkOwner.GetWorldTblidx() != pWorld.GetWorldTblIdx():
                return RESULT_FAIL
        break

        case DBO_COND_TYPE_ID_CHECK_NPCDEAD:
            pCheck = pEntity

            if m_pkOwner.GetCurWorld():
                pNpc = m_pkOwner.GetCurWorld().FindNpc(pCheck.GetNPCTableIndex(0))
                if pNpc and pNpc.IsFainting() == False:
                    return RESULT_FAIL
        break

        case DBO_COND_TYPE_ID_CHECK_DIST_WITH_NPC:
            pCheck = pEntity

            if m_pkOwner.GetCurWorld():
                pNpc = m_pkOwner.GetCurWorld().FindNpc(pCheck.GetNPCTableIndex(0))
                if pNpc:
                    if m_pkOwner.IsInRange(pNpc.GetCurLoc(), pCheck.GetDistance()):
                        return RESULT_FAIL
        break
        case DBO_COND_TYPE_ID_CHECK_PROG_QUEST:
            pQuest = pEntity
            if pQuest.GetNOT() == False:
                if GetQuestProgressInfo(pQuest.GetQuestID()) == None:
                    return RESULT_FAIL
        break
        case DBO_COND_TYPE_ID_CHECK_REPUTATION:
            uiRT = m_pkOwner.GetReputation()
            pRT = pEntity

            if uiRT < pRT.GetMinReputation() or uiRT > pRT.GetMaxReputation():  #check if pc lower than min repu or higher than max repu
                return GAME_TS_WARNING_WRONG_CONDITION

        case DBO_COND_TYPE_ID_CHECK_BUDOKAI_STATE:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_COND_TYPE_ID_CHECK_BUDOKAI_STATE - NEED TO DO tId %d  -", tId);
        case DBO_COND_TYPE_ID_CHECK_AVATARDEAD:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_COND_TYPE_ID_CHECK_AVATARDEAD - NEED TO DO tId %d  -", tId);
        case DBO_COND_TYPE_ID_CHECK_OUTRGN:  #check if player is out of the region. Return nothing if not in region
            pCond = pEntity

            CNtlVector vVec(pCond.GetPosX(), 0.0, pCond.GetPosZ())

            if m_pkOwner.GetWorldTblidx() == pCond.GetWorldTblIdx() and m_pkOwner.IsInRange(vVec, pCond.GetRadius()):  #first check location.
                return RESULT_FAIL
        break

        #///////////////////////
        #	CHECK EVENT
        #///////////////////////
        case DBO_EVENT_TYPE_ID_CLICK_NPC:
            pNpc = pEntity

            if m_pkOwner.GetCurWorld() == None:
                return RESULT_FAIL

            npcIdx = pNpc.GetNPCIdx()

            for l in range(0, pNpc.GetNumOfNPCIdx()):
                pObj = m_pkOwner.GetCurWorld().FindNpc(npcIdx)
                if pObj:
                    if m_pkOwner.IsInRange(pObj.GetCurLoc(), DBO_DISTANCE_CHECK_TOLERANCE * 2.) == True or m_pkOwner.GetTargetHandle() == pObj.GetID():  #dont do IsInRange3 otherwise it will can bug on npcs spawned by command
                        return RESULT_SUCCESS

                npcIdx = pNpc.NextNPCIdx()

            return RESULT_FAIL

        break
        case DBO_EVENT_TYPE_ID_CLICK_OBJECT:
            pClick = pEntity

            if pClick.GetWorldIdx() != m_pkOwner.GetWorldTblidx():
                return RESULT_FAIL

            if m_pkOwner.GetCurWorld() == None:
                return RESULT_FAIL

            objIdx = pClick.BeginObjectIdx()

            for l in range(0, pClick.GetNumOfObjectIdx()):
                pObj = m_pkOwner.GetCurWorld().FindStaticObjectByIdx(objIdx)
                if pObj:
                    if m_pkOwner.IsInRange(pObj.GetCurLoc(), DBO_DISTANCE_CHECK_TOLERANCE * 2.) == True or m_pkOwner.GetTargetHandle() == pObj.GetID():  #dont do IsInRange3 otherwise it will can bug on npcs spawned by command
                        return RESULT_SUCCESS

                objIdx = pClick.NextObjectIdx()

            return RESULT_FAIL
        break
        case DBO_EVENT_TYPE_ID_COL_OBJECT:
            pCol = pEntity
            if pCol:
                #check same world
                if m_pkOwner.GetWorldTblidx() != pCol.GetWorldIdx():
                    return GAME_TS_ERROR_TRIGGER_OBJECT_NOT_EXIST

                #dont allow while flying
                if m_pkOwner.GetAirState() == AIR_STATE_ON:
                    m_pkOwner.SendCharStateFalling(NTL_MOVE_NONE)
                    return GAME_COMMON_CANT_DO_THAT_IN_AIR_MODE_STATE
            else:
                return RESULT_FAIL
        break
        case DBO_EVENT_TYPE_ID_ITEM_USE:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_ITEM_USE - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_ITEM_GET:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_ITEM_GET - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_ITEM_EQUIP:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_ITEM_EQUIP - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_SCOUT_USE:
            pass  # TODO(snake): port the rest of this
        case DBO_EVENT_TYPE_ID_RCV_SVR_EVT:  #check if received server event | this is very important so users cant cheat and possible crash server
            pRecv = pEntity

            if m_pkOwner.GetQuests().GetEventMap().IsReceived(pRecv.GetEvtID()) == False:
                ERR_LOG(LOG_USER, "Player: %u did not receive eventId:%u. GetWorldTblidx:%u", m_pkOwner.GetCharID(), pRecv.GetEvtID(), m_pkOwner.GetWorldTblidx())
                return RESULT_FAIL

            if m_pkOwner.GetCurWorld() and m_pkOwner.GetCurWorld().GetTbldat().bDynamic == False:  # dont remove event when inside dungeon. Because we will remove events, when leaving dungeon.
                #if found, then we can delete it from event map
                m_pkOwner.GetQuests().GetEventMap().ClearScriptEvent(pRecv.GetEvtID())
        break
        case DBO_EVENT_TYPE_ID_SKILL_USE:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_SKILL_USE - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_COL_RGN:  #check if player is at the region
            pColRgn = pEntity
            #	NTL_PRINT(PRINT_APP, "QUEST-PROCESS: DBO_EVENT_TYPE_ID_COL_RGN pColRgn->GetWorldIdx() %u, pColRgn->GetColCheckType() %u", pColRgn->GetWorldIdx(), pColRgn->GetColCheckType());

            if m_pkOwner.GetWorldTblidx() == pColRgn.GetWorldIdx():  #some time it can happen that this function is called while player is teleporting(dont have world)
                match pColRgn.GetColCheckType():
                    case eCOL_RESULT_TYPE_ENTER:
                        if not pColRgn.IsInAABB(m_pkOwner.GetCurLoc().x, m_pkOwner.GetCurLoc().z):
                            return RESULT_FAIL
                    break

                    case eCOL_RESULT_TYPE_LEAVE:
                        if pColRgn.InCheck(m_pkOwner.GetCurLoc().x, m_pkOwner.GetCurLoc().z):
                            return RESULT_FAIL
                    break

                    case eCOL_RESULT_TYPE_THROUGH:
                        if not pColRgn.InCheck(m_pkOwner.GetCurLoc().x, m_pkOwner.GetCurLoc().z):
                            return RESULT_FAIL
                    break

                    case _:
                        print("CDboTSColRgn: GetColCheckType %u unknown \n", pColRgn.GetColCheckType())
                        return RESULT_FAIL
                        break
            else:
                return RESULT_FAIL
        break
        case DBO_EVENT_TYPE_ID_RB:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_RB - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_CLICK_MOB:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_CLICK_MOB - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_BIND_STONE:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_BIND_STONE - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_SEARCH_QUEST:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_SEARCH_QUEST - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_ITEM_UPGRADE:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_ITEM_UPGRADE - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_TELEPORT:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_TELEPORT - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_BUDOKAI:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_BUDOKAI - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_SLOTMACHINE:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_SLOTMACHINE - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_HOIPOIMIX:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_HOIPOIMIX - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_PRIVATESHOP:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_PRIVATESHOP - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_FREEBATTLE:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_FREEBATTLE - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_ITEMIDENTITY:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_ITEMIDENTITY - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_USERMAIL:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_USERMAIL - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_PARTY:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_PARTY - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_CLICK_SIDEICON:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_CLICK_SIDEICON - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_DIALOGOPEN:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_DIALOGOPEN - NEED TO DO tId %d  -", tId);

        case DBO_EVENT_TYPE_ID_QUEST:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_QUEST - NEED TO DO tId %d  -", tId);
        case DBO_EVENT_TYPE_ID_LEVELCHECK:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_EVENT_TYPE_ID_LEVELCHECK - NEED TO DO tId %d  -", tId);

        #///////////////////////
        #	CHECK ACTION
        #///////////////////////
        case DBO_ACT_TYPE_ID_ACT_ITEM:
            pAct = pEntity
            if pAct:
                itemInfo = pAct.GetItemInfo(0)
                itemInfo2 = pAct.GetItemInfo(1)
                itemInfo3 = pAct.GetItemInfo(2)

                if pAct.GetItemType() == eTSITEM_TYPE_CREATE:
                    byItemCnt = 0

                    for i in range(0, CDboTSActItem.eMAX_TS_ITEM_COUNT):
                        if pAct.GetItemInfo(i).uiItemIdx != 0 and pAct.GetItemInfo(i).uiItemIdx != INVALID_TBLIDX:
                            byItemCnt += 1

                    if m_pkOwner.GetPlayerItemContainer().CountEmptyInventory() < byItemCnt:
                        return GAME_TS_WARNING_INVENTORY_IS_FULL

                    if not g_pItemManager.CreateItem(m_pkOwner, itemInfo.uiItemIdx, 1):
                        return GAME_TS_WARNING_INVENTORY_IS_FULL

                    if itemInfo2.uiItemIdx != 0 and itemInfo2.uiItemIdx != INVALID_TBLIDX:
                        if not g_pItemManager.CreateItem(m_pkOwner, itemInfo2.uiItemIdx, 1):
                            return GAME_TS_WARNING_INVENTORY_IS_FULL

                    if itemInfo3.uiItemIdx != 0 and itemInfo3.uiItemIdx != INVALID_TBLIDX:
                        if not g_pItemManager.CreateItem(m_pkOwner, itemInfo3.uiItemIdx, 1):
                            return GAME_TS_WARNING_INVENTORY_IS_FULL
                else:
                    if itemInfo.uiItemIdx != 0 and itemInfo.uiItemIdx != INVALID_TBLIDX:
                        pItem = m_pkOwner.GetPlayerItemContainer().GetItemByIdx(itemInfo.uiItemIdx)
                        if pItem:
                            if pItem.GetPlace() == CONTAINER_TYPE_EQUIP:
                                if not m_pkOwner.UnequipItem(pItem):
                                    return GAME_TS_WARNING_INVENTORY_IS_LOCK

                            pItem.SetCount(0, False, True)

                    if itemInfo2.uiItemIdx != 0 and itemInfo2.uiItemIdx != INVALID_TBLIDX:
                        pItem = m_pkOwner.GetPlayerItemContainer().GetItemByIdx(itemInfo2.uiItemIdx)
                        if pItem:
                            if pItem.GetPlace() == CONTAINER_TYPE_EQUIP:
                                if not m_pkOwner.UnequipItem(pItem):
                                    return GAME_TS_WARNING_INVENTORY_IS_LOCK

                            pItem.SetCount(0, False, True)

                    if itemInfo3.uiItemIdx != 0 and itemInfo3.uiItemIdx != INVALID_TBLIDX:
                        pItem = m_pkOwner.GetPlayerItemContainer().GetItemByIdx(itemInfo3.uiItemIdx)
                        if pItem:
                            if pItem.GetPlace() == CONTAINER_TYPE_EQUIP:
                                if not m_pkOwner.UnequipItem(pItem):
                                    return GAME_TS_WARNING_INVENTORY_IS_LOCK

                            pItem.SetCount(0, False, True)
            else:
                return RESULT_FAIL
        break
        case DBO_ACT_TYPE_ID_ACT_STOCEVT:
            app = g_pApp
            pEvt = pEntity
            #NTL_PRINT(PRINT_APP, "DBO_ACT_TYPE_ID_ACT_STOCEVT GetEvtDataType %u GetEvtType %u GetEvtCondDataType %u, GetEvtSubCondDataType %u", pEvt->GetEvtDataType(), pEvt->GetEvtType(), pEvt->GetEvtCondDataType(), pEvt->GetEvtSubCondDataType());

            if qinfo == None:
                ERR_LOG(LOG_QUEST, "ERROR: !! QINFO IS NULL \n")
                return RESULT_FAIL

            #start quest
            if pEvt.GetEvtType() == eSTOC_EVT_TYPE_START:
                qinfo.uData.sQInfoV0.sSToCEvtData.Init()

                match pEvt.GetEvtDataType():
                    case eSTOC_EVT_DATA_TYPE_MOB_KILL_CNT:
                        break
                    case eSTOC_EVT_DATA_TYPE_MOB_KILL_ITEM_CNT:
                        break
                    case eSTOC_EVT_DATA_TYPE_DELIVERY_ITEM:
                        for i in range(0, uSTOC_EVT_DATA.MAX_DELIVERY_ITEM):
                            if pEvt.GetEvtData().sDeliveryItemCnt[i].uiItemIdx != INVALID_TBLIDX:
                                if GetQuestItemData(pEvt.GetEvtData().sDeliveryItemCnt[i].uiItemIdx) == None:
                                    if CreateQuestItem(pEvt.GetEvtData().sDeliveryItemCnt[i].uiItemIdx, pEvt.GetEvtData().sDeliveryItemCnt[i].nItemCnt) == False:
                                        return GAME_TS_WARNING_QUEST_INVENTORY_IS_FULL
                                qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] += pEvt.GetEvtData().sDeliveryItemCnt[i].nItemCnt
                    break
                    case eSTOC_EVT_DATA_TYPE_OBJECT_ITEM:
                        break
                    case eSTOC_EVT_DATA_TYPE_PUBLIC_MOB_ITEM_CNT:  #kill any mob which has a specific level
                    break
                    case eSTOC_EVT_DATA_TYPE_CUSTOM_EVT_CNT:
                        qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[0] = 0
                    break
                    case eSTOC_EVT_DATA_TYPE_VISIT:
                        for i in range(0, uSTOC_EVT_DATA.MAX_VISIT_EVT):
                            qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] = 0

                            if pEvt.GetEvtData().sVisitEvt[i].uiItemTblIdx != INVALID_TBLIDX:
                                if GetQuestItemData(pEvt.GetEvtData().sVisitEvt[i].uiItemTblIdx) == None:
                                    if CreateQuestItem(pEvt.GetEvtData().sVisitEvt[i].uiItemTblIdx, 1) == False:
                                        return GAME_TS_WARNING_QUEST_INVENTORY_IS_FULL
                    break
                    case _:
                        ERR_LOG(LOG_QUEST,"DBO_ACT_TYPE_ID_ACT_STOCEVT %d not found", pEvt.GetEvtDataType())
                        break

                match pEvt.GetEvtCondDataType():
                    case eSTOC_EVT_COND_DATA_TYPE_AUTO_EQUIP_ITEM:
                        uEvtCondData = pEvt.GetEvtCondData()
                        if m_pkOwner.GetPlayerItemContainer().GetItem(CONTAINER_TYPE_EQUIP, EQUIP_SLOT_TYPE_QUEST) == None and m_pkOwner.GetPlayerItemContainer().IsInventoryReserved(CONTAINER_TYPE_EQUIP, EQUIP_SLOT_TYPE_QUEST) == False:
                            pItemTbldat = g_pTableContainer.GetItemTable().FindData(uEvtCondData.sAutoEquipItem.uiItemTblIdx)
                            if pItemTbldat:
                                m_pkOwner.GetPlayerItemContainer().AddReservedInventory(CONTAINER_TYPE_EQUIP, EQUIP_SLOT_TYPE_QUEST)  #reserve quest equip slot so none can equip item

                                CNtlPacket pQry(len(sGQ_ITEM_AUTO_EQUIP_REQ))
                                resQry = pQry.GetPacketData()
                                resQry.wOpCode = GQ_ITEM_AUTO_EQUIP_REQ
                                resQry.charId = m_pkOwner.GetCharID()
                                resQry.handle = m_pkOwner.GetID()

                                resQry.sItem.byDestPlace = CONTAINER_TYPE_EQUIP
                                resQry.sItem.byDestPos = EQUIP_SLOT_TYPE_QUEST

                                resQry.sItem.sEquipItem.charId = m_pkOwner.GetCharID()
                                resQry.sItem.sEquipItem.itemNo = pItemTbldat.tblidx
                                resQry.sItem.sEquipItem.byStackcount = 1
                                resQry.sItem.sEquipItem.byPlace = CONTAINER_TYPE_EQUIP
                                resQry.sItem.sEquipItem.byPosition = EQUIP_SLOT_TYPE_QUEST
                                resQry.sItem.sEquipItem.byCurrentDurability = pItemTbldat.byDurability
                                resQry.sItem.sEquipItem.byRank = pItemTbldat.byRank
                                resQry.sItem.sEquipItem.bNeedToIdentify = False
                                resQry.sItem.sEquipItem.byDurationType = pItemTbldat.byDurationType
                                resQry.sItem.sEquipItem.byRestrictState = GetDefaultRestrictState(pItemTbldat.byRestrictType, pItemTbldat.byItem_Type, True)
                                CItem.GenerateOptionSet(False, pItemTbldat, resQry.sItem.sEquipItem)

                                if pItemTbldat.byDurationType == eDURATIONTYPE_FLATSUM:
                                    resQry.sItem.sEquipItem.nUseStartTime = time(0)
                                    resQry.sItem.sEquipItem.nUseEndTime = resQry.sItem.sEquipItem.nUseStartTime + pItemTbldat.dwUseDurationMax

                                pQry.SetPacketLen(len(sGQ_ITEM_AUTO_EQUIP_REQ))
                                app.SendTo(app.GetQueryServerSession(), pQry)
                            else:
                                return GAME_FAIL
                        else:
                            return GAME_TS_WARNING_EQUIP_SLOT_NOT_EMPTY
                    break
                    case eSTOC_EVT_COND_DATA_TYPE_EQUIP_ITEM:
                        break
                    case eSTOC_EVT_COND_DATA_TYPE_HAVE_ITEM:
                        break
                    case eSTOC_EVT_COND_DATA_TYPE_HAVE_QITEM:
                        break
                    case _:
                        break

                qinfo.uData.sQInfoV0.sSToCEvtData.taId = pEvt.GetActionId()
                qinfo.uData.sQInfoV0.sSToCEvtData.tcId = (pEvt.GetParent()).GetID()

                CNtlPacket startquest(len(sGU_QUEST_SVREVT_START_NFY))
                startquestres = startquest.GetPacketData()
                startquestres.wOpCode = GU_QUEST_SVREVT_START_NFY
                startquestres.taId = qinfo.uData.sQInfoV0.sSToCEvtData.taId
                startquestres.tcId = qinfo.uData.sQInfoV0.sSToCEvtData.tcId
                startquestres.tId = tId
                startquest.SetPacketLen(len(sGU_QUEST_SVREVT_START_NFY))
                g_pApp.Send( m_pkOwner.GetClientSessionID(), startquest )
            else:
                if pEvt.GetEvtDataType() != eSTOC_EVT_DATA_TYPE_INVALID:
                    pTmpGroup = pEntity.GetParent().GetParent()
                    if pTmpGroup:
                        pTmpAct = pTmpGroup.GetChildCont(qinfo.uData.sQInfoV0.sSToCEvtData.tcId)
                        if pTmpAct:
                            pActSToCEvt = pTmpAct.FindChildEntity(qinfo.uData.sQInfoV0.sSToCEvtData.taId)
                            if pActSToCEvt:
                                evtdata = pActSToCEvt.GetEvtData()

                                match pEvt.GetEvtDataType():
                                    case eSTOC_EVT_DATA_TYPE_MOB_KILL_ITEM_CNT:
                                        for i in range(0, evtdata.MAX_MOB_KILL):
                                            if qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] > 0:
                                                DeleteQuestItem(evtdata.sMobKillItemCnt[i].uiMobLIIdx, qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i])
                                    break
                                    case eSTOC_EVT_DATA_TYPE_DELIVERY_ITEM:
                                        UnequipAndDeleteQuestItem()
                                    break
                                    case eSTOC_EVT_DATA_TYPE_OBJECT_ITEM:
                                        for i in range(0, uSTOC_EVT_DATA.MAX_OBJECT_ITEM):
                                            if evtdata.sObjectItemCnt[i].uiItemIdx != INVALID_TBLIDX and qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] != 0:
                                                DeleteQuestItem(evtdata.sObjectItemCnt[i].uiItemIdx, evtdata.sObjectItemCnt[i].nItemCnt)
                                    break
                                    case eSTOC_EVT_DATA_TYPE_PUBLIC_MOB_ITEM_CNT:
                                        for i in range(0, uSTOC_EVT_DATA.MAX_PUBLIC_MOB_ITEM):
                                            if evtdata.sPublicMobItemCnt[i].uiItemIdx != INVALID_TBLIDX and qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] != 0:
                                                DeleteQuestItem(evtdata.sPublicMobItemCnt[i].uiItemIdx, evtdata.sPublicMobItemCnt[i].nItemCnt)
                                    break
                                    case eSTOC_EVT_DATA_TYPE_VISIT:
                                        for i in range(0, uSTOC_EVT_DATA.MAX_VISIT_EVT):
                                            if evtdata.sVisitEvt[i].uiItemTblIdx != INVALID_TBLIDX and qinfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] != 0:
                                                DeleteQuestItem(evtdata.sVisitEvt[i].uiItemTblIdx, 1)
                                    break

                                    case _:
                                        break

                match pEvt.GetEvtCondDataType():
                    case eSTOC_EVT_COND_DATA_TYPE_AUTO_EQUIP_ITEM:
                        UnequipAndDeleteQuestItem()
                    break
                    case eSTOC_EVT_COND_DATA_TYPE_EQUIP_ITEM:
                        break
                    case eSTOC_EVT_COND_DATA_TYPE_HAVE_ITEM:
                        break
                    case eSTOC_EVT_COND_DATA_TYPE_HAVE_QITEM:
                        break
                    case _:
                        break

                CNtlPacket endEvt(len(sGU_QUEST_SVREVT_END_NFY))
                rEndEvt = endEvt.GetPacketData()
                rEndEvt.wOpCode = GU_QUEST_SVREVT_END_NFY
                rEndEvt.taId = qinfo.uData.sQInfoV0.sSToCEvtData.taId
                rEndEvt.tcId = qinfo.uData.sQInfoV0.sSToCEvtData.tcId
                rEndEvt.tId = qinfo.tId
                endEvt.SetPacketLen(len(sGU_QUEST_SVREVT_END_NFY))
                g_pApp.Send( m_pkOwner.GetClientSessionID(), endEvt )

                qinfo.uData.sQInfoV0.sSToCEvtData.taId = NTL_TS_TA_ID_INVALID
                qinfo.uData.sQInfoV0.sSToCEvtData.tcId = NTL_TS_TC_ID_INVALID

        break
        case DBO_ACT_TYPE_ID_ACT_QITEM:
            pQItem = pEntity

            if qinfo:
                qinfo.uData.sQInfoV0.taQuestInfo = pQItem.GetActionId()

            match pQItem.GetQItemType():
                case eQITEM_TYPE_CREATE:
                    for i in range(0, pQItem.eMAX_TS_QITEM_COUNT):
                        tsqitem = pQItem.GetQItemInfo(i)
                        if tsqitem.uiQItemIdx != INVALID_TBLIDX and tsqitem.uiQItemIdx != 0:
                            if pTrigger:
                                return UpdateQuestObjectItemEvt(tId, tsqitem.uiQItemIdx, tsqitem.nQItemCnt)  #if act_qitem called when executed object then call this. otherwise call the other function
                            elif not CreateQuestItem(tsqitem.uiQItemIdx, tsqitem.nQItemCnt):
                                return GAME_TS_WARNING_QUEST_INVENTORY_IS_FULL
                break
                case eQITEM_TYPE_DELETE:
                    for i in range(0, pQItem.eMAX_TS_QITEM_COUNT):
                        tsqitem = pQItem.GetQItemInfo(i)
                        if tsqitem.uiQItemIdx != INVALID_TBLIDX and tsqitem.uiQItemIdx > 0 and tsqitem.nQItemCnt > 0:
                            DeleteQuestItem(tsqitem.uiQItemIdx, tsqitem.nQItemCnt)
                break
        break
        case DBO_ACT_TYPE_ID_ACT_NPCCONV:
            pAct = pEntity

            if m_pkOwner.GetCurWorld():
                pNpc = m_pkOwner.GetCurWorld().FindNpc(pAct.GetNPCIdx())
                if pNpc:
                    pass  # TODO(snake): port the rest of this
                    #crashes the client
                    # CNtlPacket packet(sizeof(sGU_TS_TRIGGER_OBJECT_DIALOG_NFY));
                    # sGU_TS_TRIGGER_OBJECT_DIALOG_NFY * res = (sGU_TS_TRIGGER_OBJECT_DIALOG_NFY *)packet.GetPacketData();
                    # res->wOpCode = GU_TS_TRIGGER_OBJECT_DIALOG_NFY;
                    # res->byDialogType = pAct->GetNPCConvType();
                    # res->textTblidx = pAct->GetNPCConv();
                    # res->hTriggerObject = pNpc->GetID();
                    # packet.SetPacketLen(sizeof(sGU_TS_TRIGGER_OBJECT_DIALOG_NFY));
                    # m_pkOwner->SendPacket(&packet);
        break
        case DBO_ACT_TYPE_ID_ACT_REGQINFO:
            #	//NTL_PRINT(PRINT_APP,"QUEST-START: DBO_ACT_TYPE_ID_ACT_REGQINFO");
            pRegQInfo = pEntity

            qinfo.uData.sQInfoV0.taQuestInfo = pRegQInfo.GetActionId()
            qinfo.uData.sQInfoV0.tgExcCGroup = (pRegQInfo.GetParent().GetParent()).GetID()
            qinfo.uData.sQInfoV0.tcQuestInfo = (pRegQInfo.GetParent()).GetID()

            # the dwc npc quest ("I will only guide you to the first entrance") sends the avatar into the first dwc,
            # the quest clears on the event 660 of the dwc script
            pTrig = g_pTriggerManager.FindQuestFromTS(qinfo.tId)
            if pTrig and pTrig.GetQC() == DWC_QUEST_CATEGORY:
                wResultCode = g_pDungeonManager.StartQuestDwc(m_pkOwner, DWC_QUEST_FIRST_DWC)
                if wResultCode != GAME_SUCCESS:
                    CNtlPacket packet(len(sGU_DWC_ENTER_RES))
                    res = packet.GetPacketData()
                    res.wOpCode = GU_DWC_ENTER_RES
                    res.wResultCode = wResultCode
                    res.hNpc = INVALID_HOBJECT
                    res.dwcTblidx = DWC_QUEST_FIRST_DWC
                    packet.SetPacketLen(len(sGU_DWC_ENTER_RES))
                    m_pkOwner.SendPacket(packet)
        break
        case DBO_ACT_TYPE_ID_ACT_DIR:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_DIR - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_OPCAM:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_OPCAM - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_TWAITTS:
            pass  # TODO(snake): port the rest of this
        break
        case DBO_ACT_TYPE_ID_ACT_INSSM:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_INSSM - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_TSSTATE:  #mostly/only called when executing quest group from timer
            pAct = pEntity

            qinfo.uData.sQInfoV0.wQState = pAct.GetTSState()

            if not pQuestProgress.IsInProgressState():  #if ts state updated to fail
                if pQuestProgress.GetWpsScriptID() != INVALID_DWORD:  #if a script is connected to quest then end script
                    pScript = m_pkOwner.GetScript(pQuestProgress.GetWpsScriptID())

                    if pScript:
                        pScript.NotifyPlayerLeave(m_pkOwner.GetID())

                    if pQuestProgress:
                        pQuestProgress.SetWpsScriptID(INVALID_DWORD)

            CNtlPacket packet(len(sGU_TS_UPDATE_STATE))
            res = packet.GetPacketData()
            res.wOpCode = GU_TS_UPDATE_STATE
            res.byTsType = TS_TYPE_QUEST_CS
            res.byType = pAct.GetType()
            res.tId = tId
            res.wTSState = pAct.GetTSState()
            packet.SetPacketLen(len(sGU_TS_UPDATE_STATE))
            m_pkOwner.SendPacket(packet)
        break
        case DBO_ACT_TYPE_ID_ACT_EXCEPT_TIMER_S:  #timer start
            pTime = pEntity

            if pTime.GetTimerSort() != eEXCEPT_TIMER_SORT_CLIENT_TIMER:
                for i in range(0, sEXCEPT_TIMER_SLOT.eTIMER_SLOT_MAX):
                    if qinfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].tcId == NTL_TS_TC_ID_INVALID:
                        qinfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].taId = pTime.GetActionId()
                        qinfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].tcId = (pTime.GetParent()).GetID()
                        qinfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].uiRemainTime = pTime.GetTime()

                        pQuestProgress.SetFailOnLogout(True)
                        pQuestProgress.SetTimer(pTime, i)
                        break
        break
        case DBO_ACT_TYPE_ID_ACT_EXCEPT_TIMER_E:  #timer end
            pTimerEnd = pEntity

            for i in range(0, sEXCEPT_TIMER_SLOT.eTIMER_SLOT_MAX):
                if qinfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].tcId == pTimerEnd.GetTCId():
                    pQuestProgress.SetFailOnLogout(False)
                    qinfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].tcId = NTL_TS_TC_ID_INVALID
                    qinfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].taId = NTL_TS_TA_ID_INVALID
                    break

        break
        case DBO_ACT_TYPE_ID_ACT_PORTAL:
            pPortal = pEntity
            if pPortal:
                if m_pkOwner.GetAspectStateId() == ASPECTSTATE_SPINNING_ATTACK or m_pkOwner.GetAspectStateId() == ASPECTSTATE_ROLLING_ATTACK:
                    return RESULT_FAIL

                if m_pkOwner.GetDragonballScrambleBallFlag() == 0:
                    CNtlVector destPos, destDir
                    pPortal.GetPosition(destPos.x, destPos.y, destPos.z)
                    pPortal.GetDirection(destDir.x, destDir.y, destDir.z)

                    destWorldID = (pPortal.GetWorldIdx() == INVALID_TBLIDX or m_pkOwner.GetUD() and pPortal.GetPotalType() == ePORTAL_TYPE_TELEPORT) ? m_pkOwner.GetWorldID() : pPortal.GetWorldIdx()

                    m_pkOwner.StartTeleport(destPos, destDir, destWorldID, TELEPORT_TYPE_DEFAULT)
                else:
                    return RESULT_FAIL
            else:
                return RESULT_FAIL
        break
        case DBO_ACT_TYPE_ID_ACT_CONC_CHECK:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_CONC_CHECK - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_OBJCONV:
            pConv = pEntity

            pObj = m_pkOwner.GetCurWorld().FindStaticObjectByIdx(pConv.GetObjIdx())
            if pObj:
                CNtlPacket packet(len(sGU_TS_TRIGGER_OBJECT_DIALOG_NFY))
                res = packet.GetPacketData()
                res.wOpCode = GU_TS_TRIGGER_OBJECT_DIALOG_NFY
                res.hTriggerObject = pObj.GetID()
                res.byDialogType = pConv.GetObjConvType()
                res.textTblidx = pConv.GetObjConv()
                pObj.Broadcast(packet)
        break
        case DBO_ACT_TYPE_ID_ACT_HINT:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_HINT - NEED TO DO tId %d  -", tId);
        break
        case DBO_ACT_TYPE_ID_ACT_SEND_SVR_EVT:  #SEND SERVER EVENT example to WPS (recv event from ts)
            pEvt = pEntity
            #	printf("CDboTSActSendSvrEvt: GetActionId %u GetEvtSendType %u GetEvtSendType_Radius %f GetSvrEvtID %u GetSvrEvtTriggerType %u GetSvrEvtType %u GetTblIdx %u \n",
            #		pEvt->GetActionId(), pEvt->GetEvtSendType(), pEvt->GetEvtSendType_Radius(), pEvt->GetSvrEvtID(), pEvt->GetSvrEvtTriggerType(), pEvt->GetSvrEvtType(), pEvt->GetTblIdx());

            if pEvt.GetSvrEvtTriggerType() == TS_TYPE_QUEST_CS:  #most likely send to players
                match pEvt.GetSvrEvtType():
                    case TRIGGER_SERVER_EVENT_TYPE_SPS:
                        pNpc = m_pkOwner.GetCurWorld().FindNpc(pEvt.GetTblIdx())
                        if pNpc and pNpc.IsInitialized():
                            pMsg: "CObjMsg_TriggerEvent" = None
                            pMsg.teid = pEvt.GetSvrEvtID()
                            pMsg.hSource = m_pkOwner.GetID()
                            pMsg.byTriggerType = TS_TYPE_QUEST_CS

                            pNpc.OnObjectMsg(pMsg)
                    break

                    case TRIGGER_SERVER_EVENT_TYPE_TS:
                        CNtlPacket packet(len(sGU_TS_UPDATE_EVENT_NFY))
                        res = packet.GetPacketData()
                        res.wOpCode = GU_TS_UPDATE_EVENT_NFY
                        res.byTsType = pEvt.GetSvrEvtTriggerType()
                        res.teid = pEvt.GetSvrEvtID()
                        packet.SetPacketLen(len(sGU_TS_UPDATE_EVENT_NFY))

                        match pEvt.GetEvtSendType():
                            case TS_EVENT_SEND_TYPE_WORLD:
                                m_pkOwner.GetCurWorld().AddEventIdToAllPlayers(pEvt.GetSvrEvtID())
                                m_pkOwner.GetCurWorld().Broadcast(packet)
                            break
                            case TS_EVENT_SEND_TYPE_WORLD_AREA:
                                m_pkOwner.GetCurWorld().AddEventIdToAllPlayers(pEvt.GetSvrEvtID(), m_pkOwner, pEvt.GetEvtSendType_Radius())
                                m_pkOwner.GetCurWorld().Broadcast(packet, m_pkOwner, pEvt.GetEvtSendType_Radius())
                            break
                            case TS_EVENT_SEND_TYPE_PARTY:
                                if m_pkOwner.GetParty():
                                    m_pkOwner.GetParty().AddEventIdToAll(pEvt.GetSvrEvtID())
                                    m_pkOwner.GetParty().SendMsgToParty(packet)
                                else:
                                    m_pkOwner.GetQuests().GetEventMap().OnEventReceived(pEvt.GetSvrEvtID())
                                    m_pkOwner.SendPacket(packet)
                            break
                            case TS_EVENT_SEND_TYPE_PARTY_AREA:
                                if m_pkOwner.GetParty():
                                    m_pkOwner.GetParty().AddEventIdToWithinRange(pEvt.GetSvrEvtID(), m_pkOwner, pEvt.GetEvtSendType_Radius())

                                    m_pkOwner.GetParty().BroadcastWithinRange(packet, m_pkOwner, pEvt.GetEvtSendType_Radius())
                                else:
                                    m_pkOwner.GetQuests().GetEventMap().OnEventReceived(pEvt.GetSvrEvtID())
                                    m_pkOwner.SendPacket(packet)
                            break
                            case TS_EVENT_SEND_TYPE_PC:
                                m_pkOwner.GetQuests().GetEventMap().OnEventReceived(pEvt.GetSvrEvtID())
                                m_pkOwner.SendPacket(packet)
                            break
                            case TS_EVENT_SEND_TYPE_OBJECT_TRIGGER:
                                ERR_LOG(LOG_USER, "case TS_EVENT_SEND_TYPE_OBJECT_TRIGGER not set yet. Quest ID %u", tId)
                            break
                    break

                    case TRIGGER_SERVER_EVENT_TYPE_WPS:
                        pScript = m_pkOwner.GetScript(pEvt.GetTblIdx())
                        if pScript:
                            pMsg: "CObjMsg_SendTsEventToWps" = None
                            pMsg.teId = pEvt.GetSvrEvtID()
                            pMsg.byTriggerType = TS_TYPE_QUEST_CS
                            pScript.OnObjectMsg(pMsg)
                    break

                    case _:
                        ERR_LOG(LOG_USER, "case pEvt->GetSvrEvtType(%u) not set yet. Quest ID %u", pEvt.GetSvrEvtType(), tId)
                        break
            elif pEvt.GetSvrEvtTriggerType() == TS_TYPE_OBJECT_TRIGGER_S:
                pScript = m_pkOwner.GetCurWorld().GetScript(pEvt.GetTblIdx())
                if pScript:
                    pMsg: "CObjMsg_SendTsEventToWps" = None
                    pMsg.teId = pEvt.GetSvrEvtID()
                    pMsg.byTriggerType = TS_TYPE_OBJECT_TRIGGER_S
                    pScript.OnObjectMsg(pMsg)
            elif pEvt.GetSvrEvtTriggerType() == TS_TYPE_INVALID:
                match pEvt.GetSvrEvtType():
                    case TRIGGER_SERVER_EVENT_TYPE_SPS:
                        pNpc = m_pkOwner.GetCurWorld().FindNpc(pEvt.GetTblIdx())
                        if pNpc and pNpc.IsInitialized():
                            pMsg: "CObjMsg_TriggerEvent" = None
                            pMsg.teid = pEvt.GetSvrEvtID()
                            pMsg.hSource = m_pkOwner.GetID()
                            pMsg.byTriggerType = TS_TYPE_QUEST_CS

                            pNpc.OnObjectMsg(pMsg)
                    break

                    case TRIGGER_SERVER_EVENT_TYPE_TQS:  #send to time quest script
                        if m_pkOwner.GetTMQ() and m_pkOwner.GetTMQ().GetTQS():
                            pMsg: "CObjMsg_TqsEvent" = None
                            pMsg.eventID = pEvt.GetSvrEvtID()
                            m_pkOwner.GetTMQ().GetTQS().OnObjectMsg(pMsg)
                    break

                    # case TRIGGER_SERVER_EVENT_TYPE_TMQ_LEAVE:
                    # {
                    # }
                    # break;

                    case TRIGGER_SERVER_EVENT_TYPE_WPS:  #send to wps
                        if pQuestProgress:
                            pScript = m_pkOwner.GetScript(pEvt.GetTblIdx())
                            if pScript:
                                pMsg: "CObjMsg_SendTsEventToWps" = None
                                pMsg.teId = pEvt.GetSvrEvtID()
                                pMsg.byTriggerType = TS_TYPE_QUEST_CS
                                pScript.OnObjectMsg(pMsg)
                        else:
                            pScript = m_pkOwner.GetCurWorld().GetScript(pEvt.GetTblIdx())
                            if pScript:
                                pMsg: "CObjMsg_SendTsEventToWps" = None
                                pMsg.teId = pEvt.GetSvrEvtID()
                                pMsg.byTriggerType = TS_TYPE_OBJECT_TRIGGER_S
                                pScript.OnObjectMsg(pMsg)
                    break

                    case _:
                        ERR_LOG(LOG_USER, "case pEvt->GetSvrEvtType(%u) not set yet. tID %u", pEvt.GetSvrEvtType(), tId)
                    break


        break
        case DBO_ACT_TYPE_ID_ACT_TMQ_STAGE:
            pTMQStage = pEntity
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_TMQ_STAGE - GetTMQStage %d", pTMQStage->GetTMQStage());


        break
        case DBO_ACT_TYPE_ID_ACT_OPEN_WINDOW:
            pass  # TODO(snake): port the rest of this
            #//NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_OPEN_WINDOW - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_TMQ_TIMEBONUS:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_TMQ_TIMEBONUS - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_TELECAST:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_TELECAST - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_DIRINDICATOR:
            pAct = pEntity

            CNtlPacket packet(len(sGU_DIRECTION_INDICATE_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_DIRECTION_INDICATE_NFY
            res.bIndicate = pAct.IsSelfDirIndicator()
            res.bAutoHide = pAct.IsDirIndicatorStart()
            res.vLoc.x = pAct.GetDirectionIndicatorData().sPos.fX
            res.vLoc.y = pAct.GetDirectionIndicatorData().sPos.fY
            res.vLoc.z = pAct.GetDirectionIndicatorData().sPos.fZ
            packet.SetPacketLen(len(sGU_DIRECTION_INDICATE_NFY))
            m_pkOwner.SendPacket(packet)
        break
        case DBO_ACT_TYPE_ID_ACT_ESCORT:
            pAct = pEntity

            pNpc = m_pkOwner.GetCurWorld().FindNpc(pAct.GetNPCTableIndex())


            if pNpc == None or not pNpc.IsInitialized():
                return RESULT_FAIL

            if pAct.IsEscortStart():  #start escort
                wTemp = RESULT_SUCCESS
                pNpc.GetEscortManager().AddTarget(pAct.IsTSShare(), pAct.GetEscortType(), m_pkOwner.GetID(), m_pkOwner.GetCharID(), m_pkOwner.GetPartyID(), TS_TYPE_QUEST_CS, tId, wTemp)


                if wTemp != RESULT_SUCCESS:
                    ERR_LOG(LOG_QUEST, "ERROR ADDTARGET TO ESCORT FAILED Result %u ! pAct->IsTSShare(%i), pAct->GetEscortType(%u), m_pkOwner->GetID(%u), m_pkOwner->GetCharID(%u), m_pkOwner->GetPartyID(%u)", wTemp, pAct.IsTSShare(), pAct.GetEscortType(), m_pkOwner.GetID(), m_pkOwner.GetCharID(), m_pkOwner.GetPartyID())
                    return wTemp

                pMsg: "CObjMsg_StartEscort" = None
                pMsg.m_byEscortType = pAct.GetEscortType()
                pNpc.OnObjectMsg(pMsg)
            else:
                pNpc.GetEscortManager().Clear()  #clear escort
        break
        case DBO_ACT_TYPE_ID_ACT_WORLDPLAYSCRIPT:
            pAct = pEntity
            #	printf("DBO_ACT_TYPE_ID_ACT_WORLDPLAYSCRIPT: GetScriptID %u IsStart %i IsUserOutFailed %i\n", pAct->GetScriptID(), pAct->IsStart(), pAct->IsUserOutFailed());

            if pAct.IsStart():
                if m_pkOwner.GetScript(pAct.GetScriptID()) == None:
                    if m_pkOwner.GetCurWorld():
                        rbStart = False
                        pObj = g_pScriptAlgoManager.CreateWpsObject(pAct.GetScriptID(), rbStart, m_pkOwner)
                        if pObj:
                            pObj.SetWorld(m_pkOwner.GetCurWorld())
                            pObj.AddPlayer(m_pkOwner.GetID())
                            pObj.SetStartedByQuest(True)

                            if pQuestProgress:
                                pQuestProgress.SetFailOnLogout(pAct.IsUserOutFailed())

                                qinfo.uData.sQInfoV0.wQState = eTS_SVR_STATE_WPS_MODE

                                pQuestProgress.SetWpsScriptID(pAct.GetScriptID())

                            m_pkOwner.AddScript(pObj)

                            if rbStart:  #if its new created script then start it
                                if m_pkOwner.GetTMQ():  #if inside TMQ then add script to world (This is needed. Because if we start wps, and NPC have to send something to this script)
                                    m_pkOwner.GetCurWorld().AddScript(pObj)

                                pObj.Start()
                        else:
                            return RESULT_FAIL
                    else:
                        return RESULT_FAIL
                else:
                    return RESULT_FAIL
            else:
                pQuestProgress.SetFailOnLogout(pAct.IsUserOutFailed())

                if qinfo.uData.sQInfoV0.wQState == eTS_SVR_STATE_WPS_MODE:
                    qinfo.uData.sQInfoV0.wQState = 0

                pQuestProgress.SetWpsScriptID(INVALID_DWORD)
        break
        case DBO_ACT_TYPE_ID_ACT_PCCONV:
            pPcConv = pEntity
            m_pkOwner.GetClientSession().SendPcTsDialogNfy(pPcConv.GetConvTblIdx())
        break
        case DBO_ACT_TYPE_ID_ACT_TELMUDOSA:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_TELMUDOSA - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_TELMINORMATCH:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_TELMINORMATCH - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_PIDGN:  #enter EXISTING ultimate dungeon or leave
            pAct = pEntity

            if m_pkOwner.GetAspectStateId() == ASPECTSTATE_SPINNING_ATTACK or m_pkOwner.GetAspectStateId() == ASPECTSTATE_ROLLING_ATTACK:
                return RESULT_FAIL

            if pAct.GetDungeonType() == ePARTY_DUNGEON_TYPE_ENTER:
                if m_pkOwner.GetParty() and m_pkOwner.GetPartyID() != INVALID_PARTYID:
                    pDungeon = g_pDungeonManager.FindUltimateDungeon(m_pkOwner.GetPartyID())
                    if pDungeon:
                        if m_pkOwner.GetLevel() < pDungeon.GetTbldat().byMinLevel:
                            return GAME_WORLD_ENTER_NEED_HIGH_LEVEL
                        elif m_pkOwner.GetLevel() > pDungeon.GetTbldat().byMaxLevel:
                            return GAME_WORLD_ENTER_NEED_LOW_LEVEL
                        elif m_pkOwner.GetRankBattleRoomTblidx() != INVALID_TBLIDX:
                            return GAME_RANKBATTLE_MEMBER_ALREADY_JOINED_RANKBATTLE
                        elif m_pkOwner.GetDragonballScrambleBallFlag() > 0:
                            return GAME_CAN_NOT_TELEPORT
                        else:
                            pWorld = pDungeon.GetWorld()

                            #/ NOT NEEDED I GUESS
                            #	if (m_pkOwner->GetParty()->IsSomeoneInDynamic(pWorld->GetID()) == true)
                            #		return GAME_PARTYMATCHING_ANY_MEMBER_IN_DYNAMIC_WORLD;

                            m_pkOwner.StartTeleport(pWorld.GetTbldat().vStart1Loc, pWorld.GetTbldat().vStart1Dir, pWorld.GetID(), TELEPORT_TYPE_DUNGEON)

                            pDungeon.JoinDungeon(m_pkOwner)
                            m_pkOwner.SetUD(pDungeon)
                    else:
                        return GAME_PARTY_DUNGEON_IS_NOT_CREATED
                else:
                    return GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
            else:
                pDungeon = m_pkOwner.GetUD()
                if pDungeon:
                    pWorld = pDungeon.GetWorld()

                    m_pkOwner.StartTeleport(pWorld.GetTbldat().outWorldLoc, pWorld.GetTbldat().outWorldDir, pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_DUNGEON)
        break
        case DBO_ACT_TYPE_ID_ACT_TLQ:  #enter time leap dungeon
            if m_pkOwner.GetAspectStateId() == ASPECTSTATE_SPINNING_ATTACK or m_pkOwner.GetAspectStateId() == ASPECTSTATE_ROLLING_ATTACK:
                return RESULT_FAIL

            pTLQ = pEntity
            if pTLQ:
                if pTLQ.GetDungeonType() == eTLQ_DUNGEON_TYPE_ENTER:
                    if m_pkOwner.GetRankBattleRoomTblidx() != INVALID_TBLIDX:
                        return GAME_RANKBATTLE_MEMBER_ALREADY_JOINED_RANKBATTLE
                    elif m_pkOwner.GetDragonballScrambleBallFlag() > 0:
                        return GAME_CAN_NOT_TELEPORT

                    #/ NOT NEEDED I GUESS
                    #	else if (m_pkOwner->GetParty() && m_pkOwner->GetParty()->IsSomeoneInDynamic(INVALID_WORLDID))
                    #		return GAME_PARTYMATCHING_ANY_MEMBER_IN_DYNAMIC_WORLD;

                    pDungeon = g_pDungeonManager.CreateTimeLeapDungeon(m_pkOwner, pTLQ.GetDungeonTblIdx())
                    if pDungeon == None:
                        return RESULT_FAIL

                    pWorld = pDungeon.GetWorld()

                    m_pkOwner.StartTeleport(pWorld.GetTbldat().vStart1Loc, pWorld.GetTbldat().vStart1Dir, pWorld.GetID(), TELEPORT_TYPE_TIMEQUEST)

                    m_pkOwner.SetTLQ(pDungeon)
                else:
                    pDungeon = m_pkOwner.GetTLQ()
                    if pDungeon:
                        pWorld = pDungeon.GetWorld()

                        m_pkOwner.StartTeleport(pWorld.GetTbldat().outWorldLoc, pWorld.GetTbldat().outWorldDir, pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_TIMEQUEST)
            else:
                return RESULT_FAIL
        break
        case DBO_ACT_TYPE_ID_ACT_BROAD_MSG:
            pAct = pEntity

            CNtlPacket packet(len(sGU_BROAD_MESSAGE_BEG_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_BROAD_MESSAGE_BEG_NFY
            res.byOwnerCondition = pAct.GetOwnerCondition()
            res.byOwnerType = pAct.GetOwnerType()
            res.byUIBalloonShapeType = pAct.GetUIBalloonShapeType()
            res.byUIDirType = pAct.GetUIDirType()
            res.byUIShowHideTypel = pAct.GetUIShowHideDirType()
            res.byUISpeechDirType = pAct.GetUISpeechDirType()
            res.fDisplayTime = pAct.GetDisplayTime()
            res.uiOwnerTblIdx = pAct.GetOwnerTableIndex()
            res.uiQuestTextTblidx = pAct.GetQuestTextTableIndex()
            packet.SetPacketLen(len(sGU_BROAD_MESSAGE_BEG_NFY))
            m_pkOwner.SendPacket(packet)
        break
        case DBO_ACT_TYPE_ID_ACT_MINI_NARRATION:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_MINI_NARRATION - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_REG_C_TIMING:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_REG_C_TIMING - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_EXC_C_GROUP:
            pAct = pEntity

            if pAct.IsRegister():
                pQuestProgress.RunGroup(pAct.GetExcuteClientTSGroupID())
        break
        case DBO_ACT_TYPE_ID_ACT_SKIP_CONT:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_SKIP_CONT - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_DOJO:  #go into dojo
            pDojo = pEntity
            if pDojo:
                if pDojo.GetDungeonType() == eDOJO_DUNGEON_TYPE_LEAVE and m_pkOwner.GetCurWorld():
                    pTWorld = m_pkOwner.GetCurWorld().GetTbldat()

                    m_pkOwner.TeleportAnotherServer(pTWorld.outWorldLoc, pTWorld.outWorldDir, pTWorld.outWorldTblidx, pTWorld.outWorldTblidx, TELEPORT_TYPE_DOJO, m_pkOwner.GetPrevChannelID(), 0, False)
                elif CDojo* pDojoWar = g_pDojoWarManager.GetDojo(m_pkOwner.GetGuildID()):
                    if pDojoWar.GetWarState() == eDBO_DOJO_STATUS_READY or pDojoWar.GetWarState() == eDBO_DOJO_STATUS_START:
                        if pDojoWar.GetDojoTblidx() == pDojo.GetDojoTblIdx():
                            dojoTbl = g_pTableContainer.GetDojoTable().FindData(pDojo.GetDojoTblIdx())

                            pTWorld = g_pTableContainer.GetWorldTable().FindData(dojoTbl.zoneTblidx)

                            if pDojo.GetDungeonType() == eDOJO_DUNGEON_TYPE_ENTER:
                                if pDojoWar.GetAttGuildID() == m_pkOwner.GetGuildID():
                                    CNtlVector vDst(pTWorld.vStart1Loc)
                                    vDst.x = -64.
                                    vDst.y = 84.100
                                    vDst.z = -43.7
                                    m_pkOwner.TeleportAnotherServer(vDst, pTWorld.vStart1Dir, pTWorld.tblidx, pTWorld.tblidx, TELEPORT_TYPE_DOJO, DOJO_CHANNEL_INDEX, 0, False)
                                else:
                                    m_pkOwner.TeleportAnotherServer(pTWorld.vStart2Loc, pTWorld.vStart2Dir, pTWorld.tblidx, pTWorld.tblidx, TELEPORT_TYPE_DOJO, DOJO_CHANNEL_INDEX, 0, False)
                            else:
                                m_pkOwner.TeleportAnotherServer(pTWorld.outWorldLoc, pTWorld.outWorldDir, pTWorld.outWorldTblidx, pTWorld.outWorldTblidx, TELEPORT_TYPE_DOJO, m_pkOwner.GetPrevChannelID(), 0, False)
                        else:
                            return RESULT_FAIL
                    else:
                        return RESULT_FAIL
                elif sDBO_DOJO_BRIEF* dojobrief = g_pDojoManager.GetDojoBrief(m_pkOwner.GetGuildID()):  # only dojo owner guild member if no war exist
                    dojoTbl = g_pTableContainer.GetDojoTable().FindData(dojobrief.dojoTblidx)

                    if pDojo.GetDungeonType() == eDOJO_DUNGEON_TYPE_ENTER:
                        if dojobrief.dojoTblidx == pDojo.GetDojoTblIdx():
                            pTWorld = g_pTableContainer.GetWorldTable().FindData(dojoTbl.zoneTblidx)

                            m_pkOwner.TeleportAnotherServer(pTWorld.vStart2Loc, pTWorld.vStart2Dir, pTWorld.tblidx, pTWorld.tblidx, TELEPORT_TYPE_DOJO, DOJO_CHANNEL_INDEX, 0, False)
                        else:
                            return GAME_GUILD_DOJO_YOU_DONT_BELONG_TO_THAT_DOJO
                    else:
                        pTWorld = g_pTableContainer.GetWorldTable().FindData(dojoTbl.zoneTblidx)

                        m_pkOwner.TeleportAnotherServer(pTWorld.outWorldLoc, pTWorld.outWorldDir, pTWorld.outWorldTblidx, pTWorld.outWorldTblidx, TELEPORT_TYPE_DOJO, m_pkOwner.GetPrevChannelID(), 0, False)
                else:
                    return RESULT_FAIL
            else:
                return RESULT_FAIL
        break
        case DBO_ACT_TYPE_ID_ACT_OUT_MSG:
            pOutMsg = pEntity
            m_pkOwner.GetClientSession().SendPcTsDialogNfy(pOutMsg.GetIdx())
        break
        case DBO_ACT_TYPE_ID_ACT_WPSFD:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_WPSFD - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_MAIL:
            pass  # TODO(snake): port the rest of this
            #NTL_PRINT(PRINT_APP,"QUEST-PROCESS: DBO_ACT_TYPE_ID_ACT_MAIL - NEED TO DO tId %d  -", tId);
        case DBO_ACT_TYPE_ID_ACT_AVATARDEAD:
            pAct = pEntity

            if pQuestProgress:
                pQuestProgress.SetFailOnDeath(pAct.GetStart() == 1)

        case DBO_ACT_TYPE_ID_ACT_SKYDGN:
            if m_pkOwner.GetAspectStateId() == ASPECTSTATE_SPINNING_ATTACK or m_pkOwner.GetAspectStateId() == ASPECTSTATE_ROLLING_ATTACK:
                return RESULT_FAIL

            pSkyUD = pEntity
            if pSkyUD:
                if pSkyUD.GetSkyDungeonType() == eTLQ_DUNGEON_TYPE_ENTER:
                    # Retail rules: solo only and 4 entries per day (reset at 04:00).
                    # The world table caps the open instances (nCreateCount), CreateWorld fails past it.
                    # Reference: https://www.dbocom.com/forum/showthread.php?t=19682 (patch notes).
                    if m_pkOwner.GetRankBattleRoomTblidx() != INVALID_TBLIDX:
                        return GAME_RANKBATTLE_MEMBER_ALREADY_JOINED_RANKBATTLE
                    elif m_pkOwner.GetDragonballScrambleBallFlag() > 0 or m_pkOwner.GetTLQ():
                        return GAME_CAN_NOT_TELEPORT
                    elif m_pkOwner.GetLevel() < SKY_DUNGEON_ENTER_MIN_LEVEL:
                        return GAME_WORLD_ENTER_NEED_HIGH_LEVEL
                    elif m_pkOwner.GetParty():
                        return GAME_SKY_DUNGEON_CAN_NOT_EXIST_PARTY
                    elif m_pkOwner.GetSkyDungeonRemainCount() == 0:
                        return GAME_SKY_DUNGEON_PLAYER_LIMIT_COUNT_IS_OVER

                    if CTimeLeapDungeon* pDungeon = g_pDungeonManager.CreateTimeLeapDungeon(m_pkOwner, pSkyUD.GetSkyDungeonTblIdx()):
                        pWorld = pDungeon.GetWorld()
                        m_pkOwner.StartTeleport(pWorld.GetTbldat().vStart1Loc, pWorld.GetTbldat().vStart1Dir, pWorld.GetID(), TELEPORT_TYPE_TIMEQUEST)
                        m_pkOwner.SetTLQ(pDungeon)
                        m_pkOwner.AddSkyDungeonEnterCount()
                    else:
                        return GAME_SKY_DUNGEON_WORLD_CAN_NOT_CREATE_DYNAMIC_WOLRD
                elif pSkyUD.GetSkyDungeonType() == eTLQ_DUNGEON_TYPE_LEAVE:
                    if CTimeLeapDungeon* pDungeon = m_pkOwner.GetTLQ():
                        pWorld = pDungeon.GetWorld()
                        m_pkOwner.StartTeleport(pWorld.GetTbldat().outWorldLoc, pWorld.GetTbldat().outWorldDir, pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_TIMEQUEST)
            else:
                return GAME_FAIL
        break


        case _:
            NTL_PRINT(PRINT_APP,"QUEST-PROCESS: (DEFAULT) %s - NEED TO DO tId %d -", pEntity.GetClassName(), tId)

    return RESULT_SUCCESS


#--------------------------------------------------------------------------------------//
#		CHECK IF THE QUEST SHOULD BE STORED IN DATABASE
#--------------------------------------------------------------------------------------//
def CanStoreQuestInDatabase(self, tId) -> "bool":
    return tId < eQUEST_ID_RANGE_SPECIAL_QUEST_MIN  #if quest id smaller than eQUEST_ID_RANGE_SPECIAL_QUEST_MIN then quest should be stored in database

#--------------------------------------------------------------------------------------//
#		CHECK IF THE QUEST SHOULD BE STORED IN DATABASE
#--------------------------------------------------------------------------------------//
def IsDungeonQuestID(self, tId) -> "bool":
    return tId >= eQUEST_ID_RANGE_SPECIAL_QUEST_MIN


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def PlayerDied(self) -> None:
    for d in :map<QUESTID, CQuestProgress*>.iterator it = m_pMapQuestInProgress.begin(); it != m_pMapQuestInProgress.end(); it += 1:
        pQuest = it.second
        if pQuest:
            pQuest.OnPlayerDied()

def WpsFailed(self, dwWpsIndex) -> None:
    for d in :map<QUESTID, CQuestProgress*>.iterator it = m_pMapQuestInProgress.begin(); it != m_pMapQuestInProgress.end(); it += 1:
        pQuest = it.second
        if pQuest and pQuest.GetWpsScriptID() == dwWpsIndex:
            pQuest.OnWpsFailed()
            break

#--------------------------------------------------------------------------------------//
#		CALLED WHEN LEAVING DUNGEON
#--------------------------------------------------------------------------------------//
def LeaveWorld(self, bLogout=False*/, bLeaveTMQ=False*/) -> None:
    #loop active quest
    for d in :map<QUESTID, CQuestProgress*>.iterator it = m_pMapQuestInProgress.begin(); it != m_pMapQuestInProgress.end();:
        pQuest = it.second
        if pQuest:
            if IsDungeonQuestID(it.first):
                m_vErasedDungeonQuestIDs.push_back(it.first)

                CNtlPacket packet2(len(sGU_QUEST_GIVEUP_RES))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GU_QUEST_GIVEUP_RES
                res2.tId = it.first
                res2.wResultCode = GAME_SUCCESS  #INVALID TO AVOID IN-GAME ANNOUNCEMENT THAT THE QUEST HAS BEEN GIVEN UP
                m_pkOwner.SendPacket(packet2)

                pQuest.RunGroup(NTL_TS_EXCEPT_GIVEUP_ID)  #run give up group

                UpdateQuestCounter(False, it.first)

                it = m_pMapQuestInProgress.erase(it)

                RemoveSlotID(pQuest.GetProgressInfo().bySlotId)

                SAFE_DELETE(pQuest)
            else:
                if bLogout and pQuest.IsFailOnLogout():
                    if pQuest.IsInProgressState():
                        if pQuest.GetWpsScriptID():
                            pQuest.GetProgressInfo().uData.sQInfoV0.wQState = eTS_SVR_STATE_USER_OUT_FAILED_WPS
                        else:
                            pQuest.GetProgressInfo().uData.sQInfoV0.wQState = eTS_SVR_STATE_FAILED

                it += 1
        else:
            it += 1

    #required for TMQ
    if not bLogout and bLeaveTMQ:
        CNtlPacket packet(len(sGU_QUEST_RESET_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_QUEST_RESET_NFY
        res.startResetQID = INVALID_QUESTID
        res.endResetQID = 0

        for d in :vector<QUESTID>.iterator it = m_vErasedDungeonQuestIDs.begin(); it != m_vErasedDungeonQuestIDs.end(); it += 1:
            qId = *it

            if qId < res.startResetQID:
                res.startResetQID = qId

            if qId > res.endResetQID:
                res.endResetQID = qId

            if HasBeenClearQuest(qId):
                UnsetClearQuest(qId)

        m_pkOwner.SendPacket(packet)

        #	printf("m_vErasedDungeonQuestIDs.size() = %I64u, res->startResetQID = %u, res->endResetQID = %u\n", m_vErasedDungeonQuestIDs.size(), res->startResetQID, res->endResetQID);

    m_vErasedDungeonQuestIDs.clear()

def ResetQuestRange(self, tMin, tMax) -> None:
    for d in :map<QUESTID, CQuestProgress*>.iterator it = m_pMapQuestInProgress.begin(); it != m_pMapQuestInProgress.end();:
        pQuest = it.second
        if pQuest == None or it.first < tMin or it.first >= tMax:
            it += 1
            continue

        CNtlPacket packet(len(sGU_QUEST_GIVEUP_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_QUEST_GIVEUP_RES
        res.tId = it.first
        res.wResultCode = GAME_SUCCESS
        m_pkOwner.SendPacket(packet)

        pQuest.RunGroup(NTL_TS_EXCEPT_GIVEUP_ID)  #run give up group

        UpdateQuestCounter(False, it.first)

        it = m_pMapQuestInProgress.erase(it)

        RemoveSlotID(pQuest.GetProgressInfo().bySlotId)

        SAFE_DELETE(pQuest)

    for qId in range(tMin, tMax):
        if HasBeenClearQuest(qId):
            UnsetClearQuest(qId)

    # the client drops its quests tMin <= id < tMax and forgets they were completed
    CNtlPacket packet(len(sGU_QUEST_RESET_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_QUEST_RESET_NFY
    res.startResetQID = tMin
    res.endResetQID = tMax
    packet.SetPacketLen(len(sGU_QUEST_RESET_NFY))
    m_pkOwner.SendPacket(packet)

def CheckQuestCounter(self, tId) -> "bool":
    #printf("m_byGeneralQuestsCount %u m_bySpecialQuestsCount %u\n", m_byGeneralQuestsCount, m_bySpecialQuestsCount);
    if tId < eQUEST_ID_RANGE_SPECIAL_QUEST_MIN:
        return m_byGeneralQuestsCount < eMAX_CAN_PROGRESS_GENERAL_QUEST_NUM
    else:
        return m_bySpecialQuestsCount < eMAX_CAN_PROGRESS_SPECIAL_QUEST_NUM

def UpdateQuestCounter(self, bIncrease, tId) -> None:
    if bIncrease:
        if tId < eQUEST_ID_RANGE_SPECIAL_QUEST_MIN:
            m_byGeneralQuestsCount += 1
        else:
            m_bySpecialQuestsCount += 1
    else:
        if tId < eQUEST_ID_RANGE_SPECIAL_QUEST_MIN:
            m_byGeneralQuestsCount -= 1
        else:
            m_bySpecialQuestsCount -= 1


def CheckQuestItem(self, checktype, haveCnt, needCnt) -> "bool":
    match checktype:
        case eQUEST_ITEM_CHECK_TYPE_EQUAL:
            if haveCnt != needCnt:
                return False
        break
        case eQUEST_ITEM_CHECK_TYPE_MORE:
            if haveCnt < needCnt:
                return False
        break
        case eQUEST_ITEM_CHECK_TYPE_LESS:
            if haveCnt > needCnt:
                return False

    return True

def UnequipAndDeleteQuestItem(self) -> None:
    item = m_pkOwner.GetPlayerItemContainer().GetItem(CONTAINER_TYPE_EQUIP, EQUIP_SLOT_TYPE_QUEST)
    if item:
        if m_pkOwner.UnequipItem(item):
            item.SetCount(0, False, True)
        else:
            ERR_LOG(LOG_USER, "UnequipAndDeleteQuestItem Failed. Unequip failed. Hacker ?! Player %d", m_pkOwner.GetCharID())
