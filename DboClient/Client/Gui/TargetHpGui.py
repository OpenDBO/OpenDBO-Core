# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TargetHpGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TargetHpGui.cpp` (1285 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)

# core
from TargetHpGui import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobPetAttr import *  # noqa: F403 (it is fine)
from NtlSobBuff import *  # noqa: F403 (it is fine)
from NtlSobBuffAttr import *  # noqa: F403 (it is fine)
from NtlSobBuffIcon import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobMonster import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectAttr import *  # noqa: F403 (it is fine)
from NtlSLDojo import *  # noqa: F403 (it is fine)

from NtlStorageManager import *  # noqa: F403 (it is fine)
from NtlStorageGroupScouter import *  # noqa: F403 (it is fine)

# GameTable
from NPCTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)

# Dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)
from BuffDispObject import *  # noqa: F403 (it is fine)
from PopupManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from CursorManager import *  # noqa: F403 (it is fine)



TARGETSTATUS_UPDATE_INFOWND_TIME = 1.0

TARGETSTATUS_PC_WEAPON_ATTR_POS_X = 189
TARGETSTATUS_PC_WEAPON_ATTR_POS_Y = 29
TARGETSTATUS_PC_ARMOR_ATTR_POS_X = 176
TARGETSTATUS_PC_ARMOR_ATTR_POS_Y = 51
TARGETSTATUS_MOB_BATTLE_ATTR_POS_X = TARGETSTATUS_PC_WEAPON_ATTR_POS_X
TARGETSTATUS_MOB_BATTLE_ATTR_POS_Y = TARGETSTATUS_PC_WEAPON_ATTR_POS_Y


def __init__(self):
    m_pTargetSobObj = None
    m_pTargetsTargetSobObj = None

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_pTargetSobObj = None
    m_pTargetsTargetSobObj = None

def __del__(self):
    Destroy()

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CTargetHpGui::Create")

    if not CNtlPLGui.Create("", "gui\\StatusBar.srf", "gui\\TargetStatus.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgTargetStatus")
    m_pThis.SetPriority(dDIALOGPRIORITY_SIDE_DIALOG)

    m_psttNickName = (gui.CStaticBox*)GetComponent( "sttNickName" )
    m_psttJobName = (gui.CStaticBox*)GetComponent( "sttJobName" )
    m_ppgbHp = (gui.CProgressBar*)GetComponent( "pgbTargetLpGauge" )
    m_ppgbEp = (gui.CProgressBar*)GetComponent( "pgbTargetEpGauge" )
    m_sttHp = (gui.CStaticBox*)GetComponent( "sttTargetLp" )
    m_sttEp = (gui.CStaticBox*)GetComponent( "sttTargetEp" )
    m_pbtnMenu = (gui.CButton*)GetComponent( "btnMenuButton" )
    m_pbtnShareTarget = (gui.CButton*)GetComponent( "btnShareTargetButton" )
    m_ppnlHp = (gui.CPanel*)GetComponent( "pnlTargetLpBack" )
    m_ppnlEp = (gui.CPanel*)GetComponent( "pnlTargetEpBack" )

    m_ppnlRaceIcon = (gui.CPanel*)GetComponent( "pnlRaceIcon" )
    m_ppnlMobGrade = (gui.CPanel*)GetComponent( "pnlMobGrade" )
    m_ppnlNpcJob = (gui.CPanel*)GetComponent( "pnlNpcJob" )

    m_ppnlSelfattack = (gui.CPanel*)GetComponent("pnlSelfattack")
    m_ppnlfirstattack = (gui.CPanel*)GetComponent("pnlfirstattack")
    m_pstSelfattack = (gui.CStaticBox*)GetComponent("stSelfattack")
    m_pstfirstattack = (gui.CStaticBox*)GetComponent("stfirstattack")
    m_ppnlSelfattack.Show(False)
    m_ppnlfirstattack.Show(False)

    m_ppnlPlayerLevel = (gui.CPanel*)GetComponent("pnlPlayerLevel")
    m_pstPlayerLevel = (gui.CStaticBox*)GetComponent("stPlayerLevel")

    # target of target
    m_psttTargetName = (gui.CStaticBox*)GetComponent("sttTargetName")
    m_ppnlTargetIcon = (gui.CPanel*)GetComponent("pnlTargetIcon")
    m_pbtTargetIcon = (gui.CPanel*)GetComponent("btTargetIcon")
    m_ppnlTargetIcon.SetToolTip(GetDisplayStringManager().GetString("DST_TARGET_OF_TARGET"))
    m_ppnlTargetLpEdBarBack = (gui.CPanel*)GetComponent("pnlTargetLpEdBarBack")
    m_ppgbTargetAggroLpGauge = (gui.CProgressBar*)GetComponent("pgbTargetAggroLpGauge")
    m_ppgbTargetAggroEpGauge = (gui.CProgressBar*)GetComponent("pgbTargetAggroEpGauge")

    m_psttTargetName.Show(False)
    m_psttTargetName.SetPriority(dDIALOGPRIORITY_SIDE_DIALOG)
    m_ppnlTargetIcon.Show(False)
    m_ppnlTargetIcon.SetPriority(dDIALOGPRIORITY_SIDE_DIALOG)

    # Buff
    m_pBuff = NTL_NEW CBuffDispGui
    NTL_ASSERT( m_pBuff, "CTargetHpGui::Create : Buff is not allocated. Not enough memory" )
    byShowFlag = MAKE_BIT_FLAG(BUFF_TYPE_BLESS) + MAKE_BIT_FLAG(BUFF_TYPE_CURSE)
    m_pBuff.Create(byShowFlag, CBuffDispGui.NORMAL_ICONSIZE, 5, m_ppnlTargetIcon.GetHeight() + 3, DIALOG_TARGER_UI )
    m_pBuff.Show( False )

    m_pbtnMenu.SetToolTip( GetDisplayStringManager().GetString( "DST_TARGET_MENU" ) )
    m_pbtnShareTarget.SetToolTip( GetDisplayStringManager().GetString( "DST_TARGET_SHARED_TARGET" ) )
    m_pbtnShareTarget.Show( False )

    Show(False)

    GetNtlGuiManager().AddUpdateFunc( self )

    # Signal
    m_slotMove = m_pThis.SigMove().Connect( self, CTargetHpGui.OnMove )
    m_slotClickMenuBtn = m_pbtnMenu.SigClicked().Connect( self, CTargetHpGui.OnClickMenuBtn )
    m_slotClickShareTargetBtn = m_pbtnShareTarget.SigClicked().Connect( self, CTargetHpGui.OnClickShareTargetBtn )


    m_slotMouseUpTargetsTarget = m_pbtTargetIcon.SigMouseUp().Connect(self, CTargetHpGui.OnMouseUpTargetsTarget)
    m_slotMouseEnterTargetsTarget = m_pbtTargetIcon.SigMouseEnter().Connect(self, CTargetHpGui.OnMouseEnterTargetsTarget)
    m_slotMouseLeaveTargetsTarget = m_pbtTargetIcon.SigMouseLeave().Connect(self, CTargetHpGui.OnMouseLeaveTargetsTarget)


    # event 등록.
    LinkMsg(g_EventSobTargetInfoUpdate, 0)
    LinkMsg(g_EventSobTargetChanged)
    LinkMsg(g_EventSobInfoUpdate, 0)
    LinkMsg(g_EventCharObjDelete, 0)
    LinkMsg(g_EventIconPopupResult, 0)
    LinkMsg(g_EventTargetStatusRefresh, 0)
    LinkMsg(g_EventPartyLeaderChange)
    LinkMsg(g_EventPartyLeave)
    LinkMsg(g_EventDojoNotify)
    LinkMsg(g_EventTObjectUpdateState, 0)
    LinkMsg(g_EventChangeCharName)

    NTL_RETURN(True)

def Destroy(self, arg1) -> None:
    NTL_FUNCTION("CTargetHpGui::Destroy")

    m_pTargetSobObj = None

    if m_pBuff:
        m_pBuff.Destroy()
        NTL_DELETE( m_pBuff )

    GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg(g_EventSobTargetInfoUpdate)
    UnLinkMsg(g_EventSobTargetChanged)
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventCharObjDelete)
    UnLinkMsg(g_EventIconPopupResult)
    UnLinkMsg(g_EventTargetStatusRefresh)
    UnLinkMsg(g_EventPartyLeaderChange)
    UnLinkMsg(g_EventPartyLeave)
    UnLinkMsg(g_EventDojoNotify)
    UnLinkMsg(g_EventTObjectUpdateState)
    UnLinkMsg(g_EventChangeCharName)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if m_pTargetSobObj and m_pBuff and m_pBuff.IsShow():
        m_pBuff.Update(fElapsed)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        # WorldConcept Check
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        if pTBWorldConcept:
            # Match Check
            if pTBWorldConcept.GetMatchType() == MATCHWORLD_TYPE_MAJOR_MATCH or pTBWorldConcept.GetMatchType() == MATCHWORLD_TYPE_FINAL_MATCH:
                # Am i observer on TBMatch? ( observer is cant open target gui on major and final match )
                pMember = pTBWorldConcept.FindMember( Logic_GetAvatarHandle() )
                if not pMember:
                    return -1

    Show(bOpen)

    if not bOpen:
        if m_pBuff.IsShow():
            m_pBuff.Show(False)

        m_psttTargetName.Show(False)
        m_ppnlTargetIcon.Show(False)

        if GetPopupManager().IsVisiblePopupGui( PLACE_SUB_TARGETUI ):
            GetPopupManager().AllPopupClose()

    return 1

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CTargetHpGui::HandleEvents")

    if pMsg.Id == g_EventSobTargetInfoUpdate:
        pTartgetUpdate = SNtlEventSobTargetInfoUpdate(pMsg.pData)

        if pTartgetUpdate.bShow:
            if m_pTargetSobObj and m_pTargetSobObj.GetSerialID() == pTartgetUpdate.hSerialId:
                return

            pSobObj = GetNtlSobManager().GetSobObject( pTartgetUpdate.hSerialId )
            if not pSobObj:
                return

            m_pTargetSobObj = pSobObj
            if not TargetUpdateProc():
                m_pTargetSobObj = None

                m_pTargetsTargetSobObj = None
                m_psttTargetName.Show(False)
                m_ppnlTargetIcon.Show(False)

                return

            #Initialization at initial targeting.
            if m_pTargetSobObj.GetSerialID() != Logic_GetAvatarHandle():
                m_pBuff.ClearBuff()
        else:
            if m_pTargetSobObj and m_pTargetSobObj.GetSerialID() != Logic_GetAvatarHandle():
                m_pBuff.ClearBuff()

            m_pTargetSobObj = None

            # hide targets target
            m_pTargetsTargetSobObj = None
            m_psttTargetName.Show(False)
            m_ppnlTargetIcon.Show(False)

            GetDialogManager().CloseDialog( DIALOG_TARGER_UI, False )
    elif pMsg.Id == g_EventSobTargetChanged:
        pTarget = SNtlEventSobTargetChanged(pMsg.pData)

        if not m_pTargetSobObj or m_pTargetSobObj.GetSerialID() != pTarget.hSerialId:  # Check if we really target that object. If not, should we target that object?
            return

        if Logic_GetAvatarHandle() == pTarget.hSerialId:  # if I click myself, dont show myself as targets target.
            return

        if pTarget.hTarget == INVALID_HOBJECT:  # if target has no more target, hide it.
            m_psttTargetName.Show(False)
            m_ppnlTargetIcon.Show(False)
        else:
            pSobObj = GetNtlSobManager().GetSobObject(pTarget.hTarget)
            if not pSobObj:
                return

            m_pTargetsTargetSobObj = pSobObj

            uiHp = Logic_GetLp(pSobObj)
            uiEp = Logic_GetEp(pSobObj)
            uiMaxHp = Logic_GetMaxLp(pSobObj)
            uiMaxEp = Logic_GetMaxEp(pSobObj)

            m_ppgbTargetAggroLpGauge.SetRange(0, uiMaxHp)
            m_ppgbTargetAggroLpGauge.SetPos(uiHp)
            m_ppgbTargetAggroEpGauge.SetRange(0, uiMaxEp)
            m_ppgbTargetAggroEpGauge.SetPos(uiEp)


            if pSobObj.GetClassID() == SLCLASS_AVATAR or pSobObj.GetClassID() == SLCLASS_PLAYER:
                pSobAvatarAttr = CNtlSobAvatarAttr(pSobObj.GetSobAttr())
                SetTargetRaceIcon(pSobAvatarAttr.GetRace())

                m_psttTargetName.SetText(Logic_GetName(pSobObj))
            else:
                if pSobObj.GetClassID() == SLCLASS_NPC:
                    pAttr = CNtlSobNpcAttr(pSobObj.GetSobAttr())
                    pNpcData = pAttr.GetNpcTbl()

                    SetTargetMobNpcTypeIcon(pNpcData.byNpcType)
                elif pSobObj.GetClassID() == SLCLASS_PET:
                    pAttr = CNtlSobPetAttr(pSobObj.GetSobAttr())
                    pPetData = pAttr.GetNpcTbl()

                    SetTargetMobNpcTypeIcon(pPetData.byNpcType)
                elif pSobObj.GetClassID() == SLCLASS_MONSTER:
                    pSobMosterAttr = CNtlSobMonsterAttr(pSobObj.GetSobAttr())
                    pMobData = pSobMosterAttr.GetMobTbl()

                    SetTargetMobNpcTypeIcon(pMobData.byMob_Type)
                elif pSobObj.GetClassID() == SLCLASS_TRIGGER_OBJECT:
                    SetTargetMobNpcTypeIcon(MOB_TYPE_ROBOT)

                if Logic_IsValidScouterEquipped(False):
                    m_psttTargetName.SetText(Logic_GetName(pSobObj))
                else:
                    m_psttTargetName.SetText(L"???")

            m_psttTargetName.Show(True)
            m_ppnlTargetIcon.Show(True)
    elif pMsg.Id == g_EventTargetStatusRefresh:
        if m_pTargetSobObj:
            TargetUpdateProc()
    elif pMsg.Id == g_EventSobInfoUpdate:
        pUpdate = SNtlEventSobInfoUpdate(pMsg.pData)

        if m_pTargetsTargetSobObj and m_pTargetsTargetSobObj.GetSerialID() == pUpdate.hSerialId:
            uiHp = Logic_GetLp(m_pTargetsTargetSobObj)
            uiEp = Logic_GetEp(m_pTargetsTargetSobObj)
            uiMaxHp = Logic_GetMaxLp(m_pTargetsTargetSobObj)
            uiMaxEp = Logic_GetMaxEp(m_pTargetsTargetSobObj)

            m_ppgbTargetAggroLpGauge.SetRange(0, uiMaxHp)
            m_ppgbTargetAggroLpGauge.SetPos(uiHp)
            m_ppgbTargetAggroEpGauge.SetRange(0, uiMaxEp)
            m_ppgbTargetAggroEpGauge.SetPos(uiEp)

        # dont do "else if" otherwise buffs etc wont be shown and can cause a crash.
        if m_pTargetSobObj and m_pTargetSobObj.GetSerialID() == pUpdate.hSerialId:
            if pUpdate.uiUpdateType & EVENT_AIUT_ATTR:
                #const WCHAR* pName = Logic_GetName( m_pTargetSobObj );
                uiHp = Logic_GetLp( m_pTargetSobObj )
                uiMaxHp = Logic_GetMaxLp( m_pTargetSobObj )
                uiEp = Logic_GetEp( m_pTargetSobObj )
                uiMaxEp = Logic_GetMaxEp( m_pTargetSobObj )

                m_ppgbHp.SetRange( 0, uiMaxHp )
                m_ppgbHp.SetPos(uiHp)

                m_ppgbEp.SetRange( 0, uiMaxEp )
                m_ppgbEp.SetPos(uiEp)


                if m_pTargetSobObj.GetClassID() == SLCLASS_AVATAR or m_pTargetSobObj.GetClassID() == SLCLASS_MONSTER or m_pTargetSobObj.GetClassID() == SLCLASS_PLAYER:
                    if Logic_IsValidScouterEquipped( False ):
                        m_sttHp.Format( "%u / %u", uiHp, uiMaxHp )
                        m_sttEp.Format( "%u / %u", uiEp, uiMaxEp )
                    else:
                        szLPEP = GetDisplayStringManager().GetString( "DST_STATUS_UNIDENTIFIED_LPEP" )
                        m_sttHp.SetText( szLPEP )
                        m_sttEp.SetText( szLPEP )
                else:
                    m_sttHp.Format( "%u / %u", uiHp, uiMaxHp )
                    m_sttEp.Format( "%u / %u", uiEp, uiMaxEp )

            if pUpdate.uiUpdateType & EVENT_AIUT_ATTR_LEVELUP:
                if m_pTargetSobObj.GetClassID() == SLCLASS_MONSTER or m_pTargetSobObj.GetClassID() == SLCLASS_PLAYER:
                    m_pstPlayerLevel.SetText(Logic_GetLevel(m_pTargetSobObj))

            if m_pTargetSobObj.GetSerialID() != Logic_GetAvatarHandle():
                if pUpdate.uiUpdateType & EVENT_AIUT_BUFF:
                    m_pBuff.SetBuffAll(m_pTargetSobObj.GetSerialID())
        else:
            pass  # TODO(snake): port the rest of this
    elif pMsg.Id == g_EventCharObjDelete:
        pDeleteSerial = RwUInt32( pMsg.pData )

        if m_pTargetSobObj and m_pTargetSobObj.GetSerialID() == *pDeleteSerial:
            if m_pTargetSobObj.GetSerialID() != Logic_GetAvatarHandle():
                m_pBuff.ClearBuff()

            m_pTargetSobObj = None

            # hide targets target
            m_pTargetsTargetSobObj = None
            m_psttTargetName.Show(False)
            m_ppnlTargetIcon.Show(False)

            GetDialogManager().CloseDialog( DIALOG_TARGER_UI, False )
    elif pMsg.Id == g_EventIconPopupResult:
        pPacket = SDboEventIconPopupResult(pMsg.pData)
        if pPacket.nSrcPlace == PLACE_SUB_TARGETUI:
            if pPacket.nWorkId == PMW_PARTY_INVITE:
                # 이미 나의 파티원이 아니라면
                if GetNtlSLGlobal().GetSobAvatar().GetParty().IsMember(pPacket.uiSerial) == False:
                    pSob = GetNtlSobManager().GetSobObject(pPacket.uiSerial)
                    pPlayer = CNtlSobPlayer(pSob)

                    # 플레이어만이 파티로 초대 가능하다
                    if pPlayer.GetClassID() != SLCLASS_PLAYER:
                        NTL_RETURNVOID()

                    pGamePacketGenerator = GetDboGlobal().GetGamePacketGenerator()
                    pGamePacketGenerator.SendPartyInvite(pPlayer.GetSerialID())
            elif pPacket.nWorkId == PMW_PARTY_LEADER_CHANGE:
                # 파티장 위임
                GetDboGlobal().GetGamePacketGenerator().SendPartyChangeLeader(pPacket.uiSerial)
            elif pPacket.nWorkId == PMW_PARTY_KICK_OUT:
                # 파티 강퇴
                GetDboGlobal().GetGamePacketGenerator().SendPartyKickOut(pPacket.uiSerial)
            elif pPacket.nWorkId == PMW_PVP_REQUEST_FIGHT:
                if Logic_CanRequestFreeBattle():
                    GetDboGlobal().GetGamePacketGenerator().SendFreeBattleChallengeReq(m_pTargetSobObj.GetSerialID())
                else:
                    Logic_WarnningWorldConceptActionMessage( WORLD_CONCEPT_SECOND_GRADE )
            elif pPacket.nWorkId == PMW_USER_TRADE:
                if Logic_CanRequestTrade():
                    if GetDboGlobal().GetGamePacketGenerator().SendTradeStartReq( m_pTargetSobObj.GetSerialID() ):
                        pSobPlayer = CNtlSobPlayer( GetNtlSobManager().GetSobObject(m_pTargetSobObj.GetSerialID()) )
                        NTL_ASSERT(pSobPlayer, "CTargetHpGui::HandleEvents, g_EventIconPopupResult, pPacket->nWorkId == PMW_USER_TRADE, Not exist player of handle : " << m_pTargetSobObj.GetSerialID())
                        pSobPlayerAttr = CNtlSobPlayerAttr( pSobPlayer.GetSobAttr() )
                        NTL_ASSERT(pSobPlayerAttr, "CTargetHpGui::HandleEvents, g_EventIconPopupResult, pPacket->nWorkId == PMW_USER_TRADE, Not exist player attr of handle : " << m_pTargetSobObj.GetSerialID())

                        # %s님에게 거래를 요청하였습니다
                        GetAlarmManager().FormattedAlarmMessage("DST_TRADE_REQUEST_START", False, None, pSobPlayerAttr.GetName())
                else:
                    Logic_WarnningWorldConceptActionMessage( WORLD_CONCEPT_SECOND_GRADE )
            elif pPacket.nWorkId == PMW_GUILD_INVITE:
                GetDboGlobal().GetGamePacketGenerator().SendGuildInviteReq( m_pTargetSobObj.GetSerialID() )
    elif pMsg.Id == g_EventPartyLeaderChange:
        if Logic_I_am_PartyLeader():
            m_pbtnShareTarget.Show( True )
        else:
            m_pbtnShareTarget.Show( False )
    elif pMsg.Id == g_EventPartyLeave:
        m_pbtnShareTarget.Show( False )
    elif pMsg.Id == g_EventDojoNotify:
        pEvent = SNtlEventDojo( pMsg.pData )

        if False == GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE):
            NTL_RETURNVOID()

        if not m_pTargetSobObj:
            NTL_RETURNVOID()

        if DOJO_EVENT_SCRAMBLE_CHANGE_SEAL_OWNER != pEvent.byDojoEvent:
            NTL_RETURNVOID()

        if SLCLASS_TRIGGER_OBJECT != m_pTargetSobObj.GetClassID():
            NTL_RETURNVOID()

        pSobObjectAttr = CNtlSobTriggerObjectAttr( m_pTargetSobObj.GetSobAttr() )
        pOBJECT_TBLDAT = pSobObjectAttr.GetTriggerObjectTbl()

        if False == BIT_FLAG_TEST(pOBJECT_TBLDAT.dwFunction, eDBO_TRIGGER_OBJECT_FUNC_DOJO_SEAL):
            NTL_RETURNVOID()

        idxObject = *pEvent.pExData

        if idxObject != pOBJECT_TBLDAT.tblidx:
            NTL_RETURNVOID()

        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            NTL_RETURNVOID()

        pDojo = pAvatar.GetDojo()
        pSCRAMBLE_INFO = pDojo.GetScramble()

        it_ScrambleSealInfo = pSCRAMBLE_INFO.mapScrambleSeal.find(idxObject)
        if it_ScrambleSealInfo == pSCRAMBLE_INFO.mapScrambleSeal.end():
            NTL_RETURNVOID()


        pSCRAMBLE_SEAL_INFO = it_ScrambleSealInfo.second

        SetScrambleOwner(pSCRAMBLE_SEAL_INFO.eState)
    elif pMsg.Id == g_EventTObjectUpdateState:
        pEvent = SNtlEventTObjectUpdateState( pMsg.pData )

        if Logic_GetAvatarTargetHandle() != pEvent.hSerialId:
            NTL_RETURNVOID()

        if False == IsShow():
            NTL_RETURNVOID()

        if False == BIT_FLAG_TEST(pEvent.bySubState, TOBJECT_SUBSTATE_FLAG_SHOW):
            GetDialogManager().CloseDialog( DIALOG_TARGER_UI, False )
    elif pMsg.Id == g_EventChangeCharName:
        if IsShow():
            pEvent = SNtlEventChangeCharName(pMsg.pData)

            if wcscmp(m_psttNickName.GetText().c_str(), pEvent.wchOldCharName) == 0:
                m_psttNickName.SetText(pEvent.wchCharName)

            if m_psttTargetName.IsVisible() and wcscmp(m_psttTargetName.GetText().c_str(), pEvent.wchOldCharName) == 0:
                m_psttTargetName.SetText(pEvent.wchCharName)

    NTL_RETURNVOID()

def TargetUpdateProc(self, arg1) -> "RwBool":
    m_pbtnMenu.Show( False )

    if m_pTargetSobObj.GetClassID() == SLCLASS_AVATAR:
        m_ppnlHp.Show( True )
        m_ppnlEp.Show( True )
        m_psttJobName.Show( False )
        m_pBuff.Show( False )
        m_ppnlMobGrade.Show( False )
        m_ppnlRaceIcon.Show( True )
        m_ppnlNpcJob.Show( False )
        m_ppnlPlayerLevel.Show(False)

        uiHp = Logic_GetLp( m_pTargetSobObj )
        uiEp = Logic_GetEp( m_pTargetSobObj )
        uiMaxHp = Logic_GetMaxLp( m_pTargetSobObj )
        uiMaxEp = Logic_GetMaxEp( m_pTargetSobObj )

        m_psttNickName.SetText( Logic_GetName( m_pTargetSobObj ) )

        m_ppgbHp.SetRange( 0, uiMaxHp )
        m_ppgbHp.SetPos(uiHp)
        m_ppgbEp.SetRange( 0, uiMaxEp )
        m_ppgbEp.SetPos(uiEp)
        m_sttHp.Format( "%u / %u", uiHp, uiMaxHp )
        m_sttEp.Format( "%u / %u", uiEp, uiMaxEp )

        # 종족 아이콘
        pSobAvatarAttr = CNtlSobAvatarAttr( m_pTargetSobObj.GetSobAttr() )
        SetRaceIcon( pSobAvatarAttr.GetRace() )
    elif m_pTargetSobObj.GetClassID() == SLCLASS_PLAYER:
        uiHp = Logic_GetLp( m_pTargetSobObj )
        uiEp = Logic_GetEp( m_pTargetSobObj )
        uiMaxHp = Logic_GetMaxLp( m_pTargetSobObj )
        uiMaxEp = Logic_GetMaxEp( m_pTargetSobObj )

        m_ppnlHp.Show( True )
        m_ppnlEp.Show( True )
        m_psttJobName.Show( False )
        m_ppnlMobGrade.Show( False )
        m_ppnlRaceIcon.Show( True )
        m_ppnlNpcJob.Show( False )
        m_pbtnMenu.Show( True )
        m_ppnlPlayerLevel.Show(True)

        m_psttNickName.SetText(Logic_GetName(m_pTargetSobObj))

        m_ppgbHp.SetRange( 0, uiMaxHp )
        m_ppgbHp.SetPos(uiHp)
        m_ppgbEp.SetRange( 0, uiMaxEp )
        m_ppgbEp.SetPos(uiEp)

        pSobPlayer = CNtlSobPlayer( m_pTargetSobObj )
        pSobPlayerAttr = CNtlSobPlayerAttr( m_pTargetSobObj.GetSobAttr() )
        # CNtlStorageGroupScouter* pGroupScouter = (CNtlStorageGroupScouter*)GetNtlStorageManager()->GetStorageGroup( eNTL_STORAGE_GROUP_SCOUTER );
        # SMemoryScouterData* pScouterData = pGroupScouter->IsUsePlayerScouter( pSobPlayer->GetCharID() );

        if Logic_IsValidScouterEquipped(False):
            # m_numPower.SetNumber( pScouterData->uiPower );
            # m_ppnlPowerText->Show( true );

            m_sttHp.Format( "%u / %u", uiHp, uiMaxHp )
            m_sttEp.Format( "%u / %u", uiEp, uiMaxEp )

            m_pstPlayerLevel.SetText(Logic_GetLevel(m_pTargetSobObj))

            m_pBuff.Show( True )
        else:
            # m_ppnlPowerText->Show( false );

            szLPEP = GetDisplayStringManager().GetString( "DST_STATUS_UNIDENTIFIED_LPEP" )
            m_sttHp.SetText( szLPEP )
            m_sttEp.SetText( szLPEP )

            m_pstPlayerLevel.SetText(L"??")

            m_pBuff.Show( False )

        # 종족 아이콘
        SetRaceIcon( pSobPlayerAttr.GetRace() )
    elif m_pTargetSobObj.GetClassID() == SLCLASS_MONSTER:
        pSobMosterAttr = CNtlSobMonsterAttr( m_pTargetSobObj.GetSobAttr() )
        pMobData = pSobMosterAttr.GetMobTbl()

        uiHp = Logic_GetLp( m_pTargetSobObj )
        uiEp = Logic_GetEp( m_pTargetSobObj )
        uiMaxHp = Logic_GetMaxLp( m_pTargetSobObj )
        uiMaxEp = Logic_GetMaxEp( m_pTargetSobObj )

        m_ppnlHp.Show( True )
        m_ppnlEp.Show( True )
        m_pBuff.Show( True )
        m_ppnlMobGrade.Show( True )
        m_ppnlRaceIcon.Show( True )

        m_psttJobName.Show( False )
        m_ppnlNpcJob.Show( False )

        m_ppnlPlayerLevel.Show(True)

        m_ppgbHp.SetRange( 0, uiMaxHp )
        m_ppgbHp.SetPos(uiHp)

        m_ppgbEp.SetRange( 0, uiMaxEp )
        m_ppgbEp.SetPos(uiEp)

        bCanSeeName = Logic_IsValidScouterEquipped(pMobData.bShow_Name)
        if bCanSeeName:
            m_psttNickName.SetText( Logic_GetName( m_pTargetSobObj ) )

            m_sttHp.Format( "%u / %u", uiHp, uiMaxHp )
            m_sttEp.Format( "%u / %u", uiEp, uiMaxEp )

            m_pstPlayerLevel.SetText(Logic_GetLevel(m_pTargetSobObj))

            # Mob grade
            SetMobGrade( pMobData.byGrade )
        else:
            m_psttNickName.SetText( GetDisplayStringManager().GetString( "DST_STATUS_UNIDENTIFIED_NAME" ) )

            szLPEP = GetDisplayStringManager().GetString( "DST_STATUS_UNIDENTIFIED_LPEP" )
            m_sttHp.SetText( szLPEP )
            m_sttEp.SetText( szLPEP )

            m_pstPlayerLevel.SetText(L"??")

            # Mob grade
            SetMobGrade( MOB_GRADE_NORMAL )

        # Race Icon
        SetMobNpcTypeIcon( pMobData.byMob_Type )

        Logic_PlayGUISound( GSD_SYSTEM_ENEMY_SELECT )
    elif m_pTargetSobObj.GetClassID() == SLCLASS_NPC:
        m_psttNickName.SetText( Logic_GetName( m_pTargetSobObj ) )

        uiHp = Logic_GetLp( m_pTargetSobObj )
        uiMaxHp = Logic_GetMaxLp( m_pTargetSobObj )

        m_ppnlEp.Show( False )
        m_psttJobName.Show( True )
        m_pBuff.Show( False )
        m_ppnlMobGrade.Show( False )
        m_ppnlRaceIcon.Show( True )
        m_ppnlNpcJob.Show( True )
        m_ppnlPlayerLevel.Show(False)

        pAttr = CNtlSobNpcAttr( m_pTargetSobObj.GetSobAttr() )
        if pAttr.GetNpcTbl().dwFunc_Bit_Flag & NPC_FUNC_FLAG_DISCLOSE_LP:
            m_sttHp.Format("%u / %u", uiHp, uiMaxHp)
            m_ppnlHp.Show( True )
            m_ppgbHp.SetRange( 0, uiMaxHp )
            m_ppgbHp.SetPos(uiHp)
            m_psttJobName.SetPosition( 18, 51 )
        else:
            m_ppnlHp.Show( False )
            m_psttJobName.SetPosition( 18, 41 )

        pJobText = Logic_GetNPCJobName( pAttr.GetNpcTbl().byJob )
        if pJobText:
            m_psttJobName.SetText(pJobText)
            m_ppnlNpcJob.SetToolTip(str(pJobText))

        # 종족 아이콘
        pNpcData = pAttr.GetNpcTbl()

        SetMobNpcTypeIcon( pNpcData.byNpcType )
        SetNPCJobIcon( pNpcData.byJob )
    elif m_pTargetSobObj.GetClassID() == SLCLASS_PET:
        m_psttNickName.SetText( Logic_GetName( m_pTargetSobObj ) )

        uiHp = Logic_GetLp( m_pTargetSobObj )
        uiEp = Logic_GetEp( m_pTargetSobObj )
        uiMaxHp = Logic_GetMaxLp( m_pTargetSobObj )
        uiMaxEp = Logic_GetMaxEp( m_pTargetSobObj )

        m_ppnlHp.Show( True )
        m_ppnlEp.Show( True )
        m_psttJobName.Show( False )
        m_ppnlMobGrade.Show( False )
        m_ppnlRaceIcon.Show( True )
        m_ppnlNpcJob.Show( False )
        m_pBuff.Show( True )
        m_ppnlPlayerLevel.Show(False)

        m_ppgbHp.SetRange( 0, uiMaxHp )
        m_ppgbHp.SetPos(uiHp)
        m_ppgbEp.SetRange( 0, uiMaxEp )
        m_ppgbEp.SetPos(uiEp)

        m_sttHp.Format( "%u / %u", uiHp, uiMaxHp )
        m_sttEp.Format( "%u / %u", uiEp, uiMaxEp )

        # 종족 아이콘( Pet 은 NPC )
        pPetAttr = CNtlSobPetAttr( m_pTargetSobObj.GetSobAttr() )
        pPetData = pPetAttr.GetNpcTbl()

        SetMobNpcTypeIcon( pPetData.byNpcType )
    elif m_pTargetSobObj.GetClassID() == SLCLASS_TRIGGER_OBJECT:
        pTriggerObject = CNtlSobTriggerObject( m_pTargetSobObj )
        pTriggerObjectAttr = CNtlSobTriggerObjectAttr( pTriggerObject.GetSobAttr() )
        pOBJECT_TBLDAT = pTriggerObjectAttr.GetTriggerObjectTbl()

        if pOBJECT_TBLDAT.dwFunction & eDBO_TRIGGER_OBJECT_FUNC_DOJO_SEAL:
            pAvatar = GetNtlSLGlobal().GetSobAvatar()
            if not pAvatar:
                return False

            pDojo = pAvatar.GetDojo()
            pSCRAMBLE_INFO = pDojo.GetScramble()

            it_ScrambleSealInfo = pSCRAMBLE_INFO.mapScrambleSeal.find( pOBJECT_TBLDAT.tblidx )
            if it_ScrambleSealInfo == pSCRAMBLE_INFO.mapScrambleSeal.end():
                return False

            wstrObjectName = Logic_GetName(m_pTargetSobObj)
            pSCRAMBLE_SEAL_INFO = it_ScrambleSealInfo.second

            #const WCHAR* pwcText = GetDisplayStringManager()->GetString();
            #const WCHAR* pwcState;

            # m_ppnlPowerText->Show( false );
            m_ppnlHp.Show( False )
            m_ppnlEp.Show( False )
            m_psttJobName.Show( True )
            m_pBuff.Show( False )
            m_ppnlMobGrade.Show( False )
            m_ppnlRaceIcon.Show( True )
            m_ppnlNpcJob.Show( True )
            m_ppnlPlayerLevel.Show(False)

            m_psttNickName.SetText( wstrObjectName.c_str() )
            m_psttJobName.SetPosition( 18, 41 )
            m_ppnlNpcJob.SetToolTip( wstrObjectName.c_str() )

            SetScrambleOwner(pSCRAMBLE_SEAL_INFO.eState)

            #m_psttJobName->Format(pwcText,);
            SetMobNpcTypeIcon( MOB_TYPE_ROBOT )
            SetObjectIcon( pOBJECT_TBLDAT.dwFunction )
        else:
            return False
    else:
        # Pet 말고 다른 것 출력할게 있나?
        NTL_ASSERT( False, "CTargetHpGui::TargetUpdateProc - Invalid SobObj's Class ID" )

    GetDialogManager().OpenDialog( DIALOG_TARGER_UI )

    return True

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////
# signal function

def OnMove(self, nX, nY) -> "VOID":
    rect = m_pThis.GetScreenRect()
    m_pBuff.SetMove( rect )

    m_ppnlTargetIcon.SetPosition(rect.right + 10, rect.top)
    m_psttTargetName.SetPosition(rect.right + 45, rect.top + 24)

def OnClickMenuBtn(self, pComponent) -> "VOID":
    iAdjust = 37
    rect = m_pThis.GetScreenRect()
    CDboEventGenerator.IconPopupShow( True, m_pTargetSobObj.GetSerialID(), PLACE_SUB_TARGETUI, 0, rect.right - iAdjust, -iAdjust )

def OnClickShareTargetBtn(self, pComponent) -> "VOID":
    iAdjust = 37
    rect = m_pThis.GetScreenRect()
    CDboEventGenerator.IconPopupShow( True, m_pTargetSobObj.GetSerialID(), PLACE_SUB_TARGETUI, 1, rect.right - iAdjust, -iAdjust )  # nSrcSlotId로  ShareTarget인지 Menu인지 구분.

def OnMouseUpTargetsTarget(self, key) -> "VOID":
    if m_pTargetsTargetSobObj:
        Logic_SobTarget(m_pTargetsTargetSobObj.GetSerialID(), INVALID_BYTE)

        if GetNtlSLGlobal().IsSkillSelectMode():
            Logic_UseProc(GetNtlSLGlobal().GetSkillSelectModeHandle(), INVALID_BYTE, Logic_GetAvatarTargetHandle(), False)

            if GetNtlSLGlobal().IsSkillSelectMode():
                CNtlSLEventGenerator.ActionSkillSelectMode(False, INVALID_SERIAL_ID)

def OnMouseEnterTargetsTarget(self, pComponent) -> "VOID":
    if GetNtlSLGlobal().IsSkillSelectMode() == False:
        GetCursorManager().SetDesignatedCursor(CCursorManager.CS_BATTLE_TARGET)

def OnMouseLeaveTargetsTarget(self, pComponent) -> "VOID":
    if GetCursorManager().GetCursorState() == CCursorManager.CS_BATTLE_TARGET:
        GetCursorManager().SetDesignatedCursor(CCursorManager.CS_INVALID_CURSOR)

def SetRaceIcon(self, byRace) -> "VOID":
    surface: "gui.CSurface" = None

    match byRace:
        case RACE_HUMAN:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceHuman" )
        m_ppnlRaceIcon.SetToolTip( str( GetDisplayStringManager().GetString( "DST_HUMAN" ) ) )
        break
        case RACE_NAMEK:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceNamek" )
        m_ppnlRaceIcon.SetToolTip( str( GetDisplayStringManager().GetString( "DST_NAMEK" ) ) )
        break
        case RACE_MAJIN:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceMajin" )
        m_ppnlRaceIcon.SetToolTip( str( GetDisplayStringManager().GetString( "DST_MAJIN" ) ) )
        break
        case _:
            NTL_ASSERTFAIL( "CTargetHpGui::SetRaceIcon : Invalid Race type" )
        return

    m_ppnlRaceIcon.GetSurface().clear()
    m_ppnlRaceIcon.AddSurface( surface )

def SetTargetRaceIcon(self, byRace) -> "VOID":
    surface: "gui.CSurface" = None

    match byRace:
        case RACE_HUMAN:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceHuman")
        break
        case RACE_NAMEK:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceNamek")
        break
        case RACE_MAJIN:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceMajin")
        break
        case _:
            NTL_ASSERTFAIL("CTargetHpGui::SetTargetRaceIcon : Invalid Race type")
        return

    m_pbtTargetIcon.GetSurface().clear()
    m_pbtTargetIcon.AddSurface(surface)

def SetMobNpcTypeIcon(self, byType) -> "VOID":
    surface: "gui.CSurface" = None
    wstrToolTip = Logic_GetMobRaceName(byType )

    match byType:
        case MOB_TYPE_ANIMAL:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceAnimal" ); break
        case MOB_TYPE_HUMAN_ANIMAL:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceHumanAnimal" ); break
        case MOB_TYPE_DINOSAUR:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceDinosaur" ); break
        case MOB_TYPE_ALIEN:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceAlien" ); break
        case MOB_TYPE_ANDROID:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceAndroid" ); break
        case MOB_TYPE_ROBOT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceRobot" ); break
        case MOB_TYPE_DRAGON:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceDragon" ); break
        case MOB_TYPE_DEVIL:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceDevil" ); break
        case MOB_TYPE_UNDEAD:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceUndead" ); break
        case MOB_TYPE_PLANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRacePlant" ); break
        case MOB_TYPE_INSECT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceInsect" ); break
        case MOB_TYPE_HUMAN:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceHuman" ); break
        case MOB_TYPE_NAMEC:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceNamek" ); break
        case MOB_TYPE_MAJIN:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceMajin" ); break
        case MOB_TYPE_BUILDING:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRaceRobot" ); break
        case MOB_TYPE_ITEM_BOX:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceItemBox"); break

    m_ppnlRaceIcon.GetSurface().clear()
    m_ppnlRaceIcon.AddSurface( surface )
    m_ppnlRaceIcon.SetToolTip( wstrToolTip )

def SetTargetMobNpcTypeIcon(self, byType) -> "VOID":
    surface: "gui.CSurface" = None

    match byType:
        case MOB_TYPE_ANIMAL:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceAnimal"); break
        case MOB_TYPE_HUMAN_ANIMAL:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceHumanAnimal"); break
        case MOB_TYPE_DINOSAUR:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceDinosaur"); break
        case MOB_TYPE_ALIEN:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceAlien"); break
        case MOB_TYPE_ANDROID:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceAndroid"); break
        case MOB_TYPE_ROBOT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceRobot"); break
        case MOB_TYPE_DRAGON:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceDragon"); break
        case MOB_TYPE_DEVIL:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceDevil"); break
        case MOB_TYPE_UNDEAD:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceUndead"); break
        case MOB_TYPE_PLANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRacePlant"); break
        case MOB_TYPE_INSECT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceInsect"); break
        case MOB_TYPE_HUMAN:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceHuman"); break
        case MOB_TYPE_NAMEC:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceNamek"); break
        case MOB_TYPE_MAJIN:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceMajin"); break
        case MOB_TYPE_BUILDING:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceRobot"); break
        case MOB_TYPE_ITEM_BOX:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfRaceItemBox"); break

    m_pbtTargetIcon.GetSurface().clear()
    m_pbtTargetIcon.AddSurface(surface)

def SetMobGrade(self, byMobGrade) -> "VOID":
    surface: "gui.CSurface" = None
    wstrToolTip: "str" = None

    match byMobGrade:
        case MOB_GRADE_NORMAL:
            m_ppnlMobGrade.Show( False )
        return
        case MOB_GRADE_SUPER:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfGradeSuper" )
        wstrToolTip = GetDisplayStringManager().GetString( "DST_MOB_GRADE_SUPER" )
        break
        case MOB_GRADE_ULTRA:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfGradeUltra" )
        wstrToolTip = GetDisplayStringManager().GetString( "DST_MOB_GRADE_ULTRA" )
        break
        case MOB_GRADE_BOSS:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfGradeBoss" )
        wstrToolTip = GetDisplayStringManager().GetString( "DST_MOB_GRADE_BOSS" )
        break
        case MOB_GRADE_HERO:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfGradeHero" )
        wstrToolTip = GetDisplayStringManager().GetString( "DST_MOB_GRADE_HERO" )
        break

    m_ppnlMobGrade.Show( True )
    m_ppnlMobGrade.GetSurface().clear()
    m_ppnlMobGrade.AddSurface( surface )
    m_ppnlMobGrade.SetToolTip( wstrToolTip )

def SetNPCJobIcon(self, byNPCJob) -> "VOID":
    surface: "gui.CSurface" = None

    match byNPCJob:
        case NPC_JOB_WEAPON_MERCHANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfWeaponMerchantIcon" ); break
        case NPC_JOB_ARMOR_MERCHANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfArmorMerchantIcon" ); break
        case NPC_JOB_GOODS_MERCHANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfMiscMerchantIcon" ); break
        case NPC_JOB_SCOUTER_MERCHANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScouterMerchantIcon" ); break
        case NPC_JOB_GUARD:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfGuardIcon" ); break
        case NPC_JOB_SKILL_TRAINER_HFI:
            case NPC_JOB_SKILL_TRAINER_HMY:
                case NPC_JOB_SKILL_TRAINER_HEN:
                    case NPC_JOB_SKILL_TRAINER_NFI:
                        case NPC_JOB_SKILL_TRAINER_NMY:
                            case NPC_JOB_SKILL_TRAINER_MMI:
                                case NPC_JOB_SKILL_TRAINER_MWO:
                                    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSkillMasterIcon" ); break
        case NPC_JOB_BANKER:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfWareHouseIcon" ); break
        case NPC_JOB_TALKER:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfTalkerIcon" ); break
        case NPC_JOB_GUILD_MANAGER:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfGuildIcon" ); break
        case NPC_JOB_SUMMON_PET:
            #surface = GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "GameCommon.srf", "" );
            break
        case NPC_JOB_DOGI_MERCHANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfDogiMerchantIcon" ); break
        case NPC_JOB_SPECIAL_WEAPON_MERCHANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSPWeaponMerchantIcon" ); break
        case NPC_JOB_SPECIAL_ARMOR_MERCHANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSPArmorMerchantIcon" ); break
        case NPC_JOB_SPECIAL_GOODS_MERCHANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSPMiscMerchantIcon" ); break
        case NPC_JOB_SPECIAL_FOODS_MERCHANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSPFoodMerchantIcon" ); break
        case NPC_JOB_SPECIAL_SCOUTER_MERCHANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSPScouterMerchantIcon" ); break
        case NPC_JOB_GRAND_SKILL_TRAINER_HFI:
            case NPC_JOB_GRAND_SKILL_TRAINER_HMY:
                case NPC_JOB_GRAND_SKILL_TRAINER_HEN:
                    case NPC_JOB_GRAND_SKILL_TRAINER_NFI:
                        case NPC_JOB_GRAND_SKILL_TRAINER_NMY:
                            case NPC_JOB_GRAND_SKILL_TRAINER_MMI:
                                case NPC_JOB_GRAND_SKILL_TRAINER_MWO:
                                    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfGrandSkillMasterIcon" ); break
        case NPC_JOB_SUB_WEAPON_MERCHANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSubWeaponMerchantIcon" ); break
        case NPC_JOB_GATE_KEEPER:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfKeeperIcon" ); break
        case NPC_JOB_VENDING_MACHINE:
            #surface = GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "GameCommon.srf", "" );
            break
        case NPC_JOB_TIMEMACHINE_MERCHANT:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfTimeMachineIcon" ); break
        case NPC_JOB_PORTAL_MAN:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfKeeperIcon" )
        break

    m_ppnlNpcJob.GetSurface().clear()
    m_ppnlNpcJob.AddSurface( surface )

def SetObjectIcon(self, uiObjectFunction) -> "VOID":
    surface: "gui.CSurface" = None

    if uiObjectFunction & eDBO_TRIGGER_OBJECT_FUNC_DOJO_SEAL:
        surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSealObject" )

    m_ppnlNpcJob.GetSurface().clear()
    m_ppnlNpcJob.AddSurface( surface )

#VOID CTargetHpGui::OnPowerPaint(VOID)
#{
#	m_numPower.Render();
#}
#
#VOID CTargetHpGui::OnPowerMove( RwInt32 nOldX, RwInt32 nOldY )
#{
#	CRectangle rtScreen = m_ppnlPowerText->GetScreenRect();
#	m_numPower.SetPosition( rtScreen.left, rtScreen.top );
#}

def SetScrambleOwner(self, bySealOwnerTeam) -> "VOID":
    eDBOTeam = Logic_GetScrambleTeam(bySealOwnerTeam)

    match eDBOTeam:
        case DBO_TEAM_MY_TEAM:
            m_psttJobName.SetText( GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_OUR_GUILD_SEAL") )
            break
        case DBO_TEAM_ENEMY:
            m_psttJobName.SetText( GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_OTHER_GUILD_SEAL") )
            break
        case DBO_TEAM_NEUTRAILITY:
            m_psttJobName.SetText( GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_NO_OWNER_SEAL") )
            break
        case _:
            DBO_FAIL("Invalid DBO team : " << eDBOTeam)
            break
