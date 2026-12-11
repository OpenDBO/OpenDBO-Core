# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MsgBoxManager.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/MsgBoxManager.cpp` (1710 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)

# Shared
from NtlTeleport import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

from NtlSobItemAttr import *  # noqa: F403 (it is fine)

# Dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from MsgBoxGui import *  # noqa: F403 (it is fine)
from LogInStageState import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)
from CommunityGui import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from ChannelChangeGui import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from CharStageState import *  # noqa: F403 (it is fine)
from LobbyManager import *  # noqa: F403 (it is fine)

from CommercialExtendGui import *  # noqa: F403 (it is fine)

MSGBOXMGR_DEFAULT_ALPHA = 255
MSGBOXMGR_BEHIND_POPUP_ALPHA = 100

CMsgBoxManager* CMsgBoxManager.m_pInstance = None

def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CMsgBoxManager::CreateInstance" )

    if not m_pInstance:
        m_pInstance = NTL_NEW CMsgBoxManager
        NTL_ASSERT( m_pInstance, "CMsgBoxManager::CreateInstance : Instance Allocate Fail" )
        m_pInstance.LinkEvent()

    NTL_RETURN( True )

def DeleteInstance(self, arg1) -> "VOID":
    if m_pInstance:
        m_pInstance.UnLinkEvent()
        m_pInstance.DeleteAllMsgBox()
        NTL_DELETE( m_pInstance )

def GetInstance(self, arg1) -> "CMsgBoxManager":
    return m_pInstance

def DeleteMsgBox(self, strStringID) -> "VOID":
    iter: "LIST_MSGBOX_ITER" = None

    while True:  # was: for(iter = m_listMsgBox.begin() ; iter != m_listMsgBox.end() ;)  TODO(snake): figure out what this loop does
        pMsgBox = (*iter)

        if pMsgBox.IsMsgBoxStringID(strStringID):
            CNtlPLGuiManager.GetInstance().RemoveGui( pMsgBox )
            pMsgBox.Destroy()
            NTL_DELETE( pMsgBox )
            iter = m_listMsgBox.erase( iter )
        else:
            iter += 1

    while True:  # was: for(iter = m_listPopupMsgBox.begin() ; iter != m_listPopupMsgBox.end() ;)  TODO(snake): figure out what this loop does
        pMsgBox = (*iter)

        if pMsgBox.IsMsgBoxStringID( strStringID ):
            bPassPopupToNextMsgBox = False

            if iter == m_listPopupMsgBox.begin():
                bPassPopupToNextMsgBox = True

            CNtlPLGuiManager.GetInstance().RemoveGui( pMsgBox )
            pMsgBox.Destroy()
            NTL_DELETE( pMsgBox )
            iter = m_listPopupMsgBox.erase( iter )

            if bPassPopupToNextMsgBox:
                # 아직 Popup이 남아있을떄
                if iter != m_listPopupMsgBox.end():
                    pMsgBox = (*iter)
                    pMsgBox.SetAlpha( MSGBOXMGR_DEFAULT_ALPHA )
                    pMsgBox.Popup( True )
                # Popup Msg가 없음.
                else:
                    SetMsgBoxAlpha( MSGBOXMGR_DEFAULT_ALPHA )
        else:
            iter += 1

def DeleteAllMsgBoxExceptNetConnectBox(self, arg1) -> "VOID":
    iter: "LIST_MSGBOX_ITER" = None

    while True:  # was: for(iter = m_listMsgBox.begin() ; iter != m_listMsgBox.end() ;)  TODO(snake): figure out what this loop does
        pMsgBox = (*iter)

        #if( !pMsgBox->IsNetConnectBox() )
        if True:  # scoped block (python does not have those, so here is an if)
            CNtlPLGuiManager.GetInstance().RemoveGui( pMsgBox )
            pMsgBox.Destroy()
            NTL_DELETE( pMsgBox )
            iter = m_listMsgBox.erase( iter )
        #else
        #	++iter;

    while True:  # was: for(iter = m_listPopupMsgBox.begin() ; iter != m_listPopupMsgBox.end() ;)  TODO(snake): figure out what this loop does
        pMsgBox = (*iter)

        #if( !pMsgBox->IsNetConnectBox() )
        if True:  # scoped block (python does not have those, so here is an if)
            bPassPopupToNextMsgBox = False

            if iter == m_listPopupMsgBox.begin():
                bPassPopupToNextMsgBox = True

            CNtlPLGuiManager.GetInstance().RemoveGui( pMsgBox )
            pMsgBox.Destroy()
            NTL_DELETE( pMsgBox )
            iter = m_listPopupMsgBox.erase( iter )

            if bPassPopupToNextMsgBox:
                # 아직 Popup이 남아있을떄
                if iter != m_listPopupMsgBox.end():
                    pMsgBox = (*iter)
                    pMsgBox.SetAlpha( MSGBOXMGR_DEFAULT_ALPHA )
                    pMsgBox.Popup( True )
                # Popup Msg가 없음.
                else:
                    SetMsgBoxAlpha( MSGBOXMGR_DEFAULT_ALPHA )
        #else
        #	++iter;

def DeleteNetConnectBox(self, arg1) -> "VOID":
    iter: "LIST_MSGBOX_ITER" = None

    while True:  # was: for(iter = m_listMsgBox.begin() ; iter != m_listMsgBox.end() ;)  TODO(snake): figure out what this loop does
        pMsgBox = (*iter)

        #if( pMsgBox->IsNetConnectBox() )
        if True:  # scoped block (python does not have those, so here is an if)
            CNtlPLGuiManager.GetInstance().RemoveGui( pMsgBox )
            pMsgBox.Destroy()
            NTL_DELETE( pMsgBox )
            iter = m_listMsgBox.erase( iter )
        #else
        #	++iter;

    while True:  # was: for(iter = m_listPopupMsgBox.begin() ; iter != m_listPopupMsgBox.end() ;)  TODO(snake): figure out what this loop does
        pMsgBox = (*iter)

        #if( pMsgBox->IsNetConnectBox() )
        if True:  # scoped block (python does not have those, so here is an if)
            bPassPopupToNextMsgBox = False

            if iter == m_listPopupMsgBox.begin():
                bPassPopupToNextMsgBox = True

            CNtlPLGuiManager.GetInstance().RemoveGui( pMsgBox )
            pMsgBox.Destroy()
            NTL_DELETE( pMsgBox )
            iter = m_listPopupMsgBox.erase( iter )

            if bPassPopupToNextMsgBox:
                # 아직 Popup이 남아있을떄
                if iter != m_listPopupMsgBox.end():
                    pMsgBox = (*iter)
                    pMsgBox.SetAlpha( MSGBOXMGR_DEFAULT_ALPHA )
                    pMsgBox.Popup( True )
                # Popup Msg가 없음.
                else:
                    SetMsgBoxAlpha( MSGBOXMGR_DEFAULT_ALPHA )
        #else
        #	++iter;

def GetMsgBox(self, strStringID, pList=None */) -> "CMsgBoxGui":
    pSearchMsgBox = None
    iter: "LIST_MSGBOX_ITER" = None

    for iter in range(m_listMsgBox.begin(), m_listMsgBox.end()):
        pMsgBox = (*iter)

        if pMsgBox.IsMsgBoxStringID( strStringID ):
            pSearchMsgBox = pMsgBox
            if pList:
                pList.push_back( pMsgBox )

    for iter in range(m_listPopupMsgBox.begin(), m_listPopupMsgBox.end()):
        pMsgBox = (*iter)

        if pMsgBox.IsMsgBoxStringID( strStringID ):
            pSearchMsgBox = pMsgBox
            if pList:
                pList.push_back( pMsgBox )

    return pSearchMsgBox

def ShowAllMsgBox(self, bShow) -> "VOID":
    iter: "LIST_MSGBOX_ITER" = None

    for iter in range(m_listMsgBox.begin(), m_listMsgBox.end()):
        pMsgBox = (*iter)
        pMsgBox.Show( bShow )

    for iter in range(m_listPopupMsgBox.begin(), m_listPopupMsgBox.end()):
        pMsgBox = (*iter)
        pMsgBox.Show( bShow )

def IsShowMsgBox(self, arg1) -> "RwBool":
    iter: "LIST_MSGBOX_ITER" = None

    for iter in range(m_listMsgBox.begin(), m_listMsgBox.end()):
        pMsgBox = (*iter)
        if pMsgBox.IsShow():
            return True

    for iter in range(m_listPopupMsgBox.begin(), m_listPopupMsgBox.end()):
        pMsgBox = (*iter)
        if pMsgBox.IsShow():
            return True

    return False

def IsShowPopupMsgBox(self, arg1) -> "RwBool":
    iter: "LIST_MSGBOX_ITER" = None

    for iter in range(m_listPopupMsgBox.begin(), m_listPopupMsgBox.end()):
        pMsgBox = (*iter)
        if pMsgBox.IsShow():
            return True

    return False

def DeleteMsgBox(self, pDeletedMsgBox) -> "VOID":
    iter: "LIST_MSGBOX_ITER" = None

    for iter in range(m_listMsgBox.begin(), m_listMsgBox.end()):
        pMsgBox = (*iter)

        if pMsgBox == pDeletedMsgBox:
            CNtlPLGuiManager.GetInstance().RemoveGui( pMsgBox )
            pMsgBox.Destroy()
            NTL_DELETE( pMsgBox )
            m_listMsgBox.erase( iter )
            return

    for iter in range(m_listPopupMsgBox.begin(), m_listPopupMsgBox.end()):
        pMsgBox = (*iter)

        if pMsgBox == pDeletedMsgBox:
            bPassPopupToNextMsgBox = False

            if iter == m_listPopupMsgBox.begin():
                bPassPopupToNextMsgBox = True

            CNtlPLGuiManager.GetInstance().RemoveGui( pMsgBox )
            pMsgBox.Destroy()
            NTL_DELETE( pMsgBox )
            iter = m_listPopupMsgBox.erase( iter )

            if bPassPopupToNextMsgBox:
                # 아직 Popup이 남아있을떄
                if iter != m_listPopupMsgBox.end():
                    pMsgBox = (*iter)
                    pMsgBox.SetAlpha( MSGBOXMGR_DEFAULT_ALPHA )
                    pMsgBox.Popup( True )
                # Popup Msg가 없음.
                else:
                    SetMsgBoxAlpha( MSGBOXMGR_DEFAULT_ALPHA )

            return

def CreateMsgBox(self, bPopup, StringID) -> "CMsgBoxGui":
    pMsgBox = NTL_NEW CMsgBoxGui( "MsgBoxGui" )
    NTL_ASSERT( pMsgBox, "CMsgBoxManager::CreateInstance : MsgBox Allocate Fail" )
    if not pMsgBox.Create(StringID):
        pMsgBox.Destroy()
        NTL_DELETE( pMsgBox )
        return None
    GetNtlGuiManager().AddGui( pMsgBox )

    if bPopup:
        SetMsgBoxAlpha( MSGBOXMGR_BEHIND_POPUP_ALPHA )

        if not m_listPopupMsgBox.empty():
            m_listPopupMsgBox.front().Popup( False )

        pMsgBox.Popup( True )
        m_listPopupMsgBox.push_front( pMsgBox )
    else:
        m_listMsgBox.push_back( pMsgBox )

    return pMsgBox

def DeleteAllMsgBox(self, arg1) -> "VOID":
    iter: "LIST_MSGBOX_ITER" = None

    for iter in range(m_listMsgBox.begin(), m_listMsgBox.end()):
        pMsgBox = (*iter)

        if pMsgBox:
            CNtlPLGuiManager.GetInstance().RemoveGui( pMsgBox )
            pMsgBox.Destroy()
            NTL_DELETE( pMsgBox )

    m_listMsgBox.clear()

    for iter in range(m_listPopupMsgBox.begin(), m_listPopupMsgBox.end()):
        pMsgBox = (*iter)

        if pMsgBox:
            CNtlPLGuiManager.GetInstance().RemoveGui( pMsgBox )
            pMsgBox.Destroy()
            NTL_DELETE( pMsgBox )

    m_listPopupMsgBox.clear()

def MsgBoxShowProc(self, bPopup, bHasInput, plistCustomBtn, szText, StringID, pData, fShowTime, bDuplicate, bUpdate) -> "VOID":
    pConnectData = GetDboGlobal().GetConnectData()
    if pConnectData.sGameCon.bBanishment:
        return

    if not StringID:
        NTL_ASSERT(False, "StringID is null")

    if strlen(StringID) == 0:
        NTL_ASSERT(False, "StringID's length is zero")

    if not szText:
        NTL_ASSERT(False, "Text is null")

    if wcslen(szText) == 0:
        NTL_ASSERT(False, "Text's length is zero")

    # if (pData == NULL)
    # {
    # DBO_WARNING_MESSAGE("Alarm data is null, string ID : " << StringID);
    # }

    pMsgBox = GetMsgBox(StringID)
    bCreateMsgBox = True

    if pMsgBox:
        if not bDuplicate:
            if bUpdate:
                pMsgBox.UpdateMsgBox( szText, pData )
            else:
                CDboEventGenerator.MsgBoxResult( False, StringID, pData )

            bCreateMsgBox = False

    if bCreateMsgBox:
        pMsgBox = CreateMsgBox( bPopup, StringID)

        pMsgBox.SetBoxData( bPopup, bHasInput, plistCustomBtn, szText, StringID, pData, fShowTime )

        Logic_PlayGUISound(GSD_SYSTEM_MESSAGEBOX)

def SetMsgBoxAlpha(self, byAlpha) -> "VOID":
    iter: "LIST_MSGBOX_ITER" = None

    for iter in range(m_listMsgBox.begin(), m_listMsgBox.end()):
        pMsgBox = (*iter)

        if pMsgBox:
            pMsgBox.SetAlpha( byAlpha )

    for iter in range(m_listPopupMsgBox.begin(), m_listPopupMsgBox.end()):
        pMsgBox = (*iter)

        if pMsgBox:
            pMsgBox.SetAlpha( byAlpha )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventMsgBoxShow:
        #this wont work for some because strKey is NULL
        pMsgBoxShow = SDboEventMsgBoxShow( msg.pData )

        MsgBoxShowProc( pMsgBoxShow.bPopup, pMsgBoxShow.bHasInput, pMsgBoxShow.plistCustomBtn, pMsgBoxShow.wstrString.c_str(), pMsgBoxShow.strKey.c_str(), pMsgBoxShow.pData, pMsgBoxShow.fShowTime, pMsgBoxShow.bAcceptDuplicate, pMsgBoxShow.bUpdate )
    elif msg.Id == g_EventMsgBoxResult:
        # // TO DO
        #by daneos
        pMsgBoxResult = SDboEventMsgBoxResult( msg.pData )

        DBO_WARNING_MESSAGE("pMsgBoxResult: " << pMsgBoxResult.strID.c_str())

        #case MBW_NET_CONNECT_FAIL:
        #case MBW_NET_DISCONNECT:
        #case MBW_GAME_EXIT:
        #case MBW_LOGIN_CONNECT_FAIL:
        #case MBW_AUTHKEY_FAIL:
        #case MBW_CHARACTRE_CONNECT_FAIL:
        #case MBW_POST_QUIT_MESSAGE:
        #	{
        #		if( pMsgBoxResult->eResult == MBR_OK )
        #			PostQuitMessage(0);
        #	}
        #	break;
        if pMsgBoxResult.strID == "DST_SERVER_DISCONNECT" or pMsgBoxResult.strID == "DST_GAME_EXIT" or pMsgBoxResult.strID == "DST_LOBBY_NO_RELPY_SERVER":
            if pMsgBoxResult.eResult == MBR_OK:
                PostQuitMessage(0)

        #case MBW_CAHR_SERVER_EXIT
        elif pMsgBoxResult.strID == "DST_CHAR_SERVER_EXIT":
            if pMsgBoxResult.eResult == MBR_OK:
                #	GetNtlWorldConcept()->EnableAction(FALSE);
                #	GetNtlGuiManager()->GetGuiManager()->DisableInput();
                #	CNtlPLEventGenerator::CinematicFadeOut(CINEMATIC_FADEINOUT_SCREEN_PANEL, 0.5f, 1, 1, 1, 220);
                GetDboGlobal().GetGamePacketGenerator().SendCharServerExitReq()

        elif pMsgBoxResult.strID == "DST_REGEN_PLAYER_MAINWORLD_WITH_POPO":
            if pMsgBoxResult.eResult == MBR_OK:
                if _wcsicmp(pMsgBoxResult.pData.pwcText, L"DST_REGEN_MB_MAINWORLD_MOVE_TO_POPOSTONE_BTN") == 0:
                    GetDboGlobal().GetGamePacketGenerator().SendCharRevivalReq(DBO_REVIVAL_REQUEST_TYPE_TELEPORT_SOMEWHERE)
                else:  # DST_REGEN_MB_MAINWORLD_USE_POPOSTONE_CHUNK_BTN
                    byPlace = INVALID_BYTE
                    byPos = INVALID_BYTE

                    if Logic_FindInventoryItemByItemType(ITEM_TYPE_CRESCENT_POPO, byPlace, byPos):
                        GetDboGlobal().GetGamePacketGenerator().SendCharCrescentPopoRevivalReq(Logic_ConvertBagIdxToContainerType(byPlace), byPos)
                    else:
                        GetAlarmManager().AlarmMessage("DST_COMMERCIAL_HAVE_NOT_CRESCENT_POPO")

        elif pMsgBoxResult.strID == "DST_ITEM_OPTION_RESTRUCTURE_CONFIRM_MESSAGE":
            if pMsgBoxResult.eResult == MBR_OK:
                CDboEventGenerator.ItemChangeOptionConfirmation()
        elif pMsgBoxResult.strID == "DST_REGEN_PLAYER_CCBD" or pMsgBoxResult.strID == "DST_REGEN_PLAYER_DOJO" or pMsgBoxResult.strID == "DST_REGEN_PLAYER_MAINWORLD" or pMsgBoxResult.strID == "DST_REGEN_PLAYER_PARTY_DUNGEON" or pMsgBoxResult.strID == "DST_REGEN_PLAYER_TMQ":
            if pMsgBoxResult.eResult == MBR_OK:
                GetDboGlobal().GetGamePacketGenerator().SendCharRevivalReq( DBO_REVIVAL_REQUEST_TYPE_TELEPORT_SOMEWHERE )
        elif pMsgBoxResult.strID == "DST_REGEN_PLAYER_TLQ":
            if pMsgBoxResult.eResult == MBR_OK:
                GetDboGlobal().GetGamePacketGenerator().SendCharRevivalReq( DBO_REVIVAL_REQUEST_TYPE_CURRENT_POSITION )
            else:
                GetDboGlobal().GetGamePacketGenerator().SendCharRevivalReq(DBO_REVIVAL_REQUEST_TYPE_TELEPORT_SOMEWHERE)
        elif pMsgBoxResult.strID == "DST_PARTY_PARTY_INVITE":
            if pMsgBoxResult.eResult == MBR_OK:
                GetDboGlobal().GetGamePacketGenerator().SendPartyResponseInvite(NTL_INVITATION_RESPONSE_ACCEPT)
            elif pMsgBoxResult.eResult == MBR_CANCEL:
                GetDboGlobal().GetGamePacketGenerator().SendPartyResponseInvite(NTL_INVITATION_RESPONSE_DECLINE)

        elif pMsgBoxResult.strID == "DST_WAREHOUSE_WANT_YOU_BUY":
            if pMsgBoxResult.eResult == MBR_OK:
                # 창고 NPC Serial
                hNPCHandle = pMsgBoxResult.pData.hHandle

                # The Merchant Tabe index in the first index of the NPC table
                GetDboGlobal().GetGamePacketGenerator().SendBankBuy(hNPCHandle, 0, pMsgBoxResult.pData.byIndex)

                Logic_CancelNpcFacing()
            elif pMsgBoxResult.eResult == MBR_CANCEL:
                Logic_CancelNpcFacing()
        elif pMsgBoxResult.strID == "DST_WAREHOUSE_WANT_YOU_BUY_COMMON":
            if pMsgBoxResult.eResult == MBR_OK:
                # 창고 NPC Serial
                hNPCHandle = pMsgBoxResult.pData.hHandle

                # The Merchant Tabe index in the first index of the NPC table
                GetDboGlobal().GetGamePacketGenerator().SendBankBuy(hNPCHandle, 0, 3)

                Logic_CancelNpcFacing()
            elif pMsgBoxResult.eResult == MBR_CANCEL:
                Logic_CancelNpcFacing()
        elif pMsgBoxResult.strID == "DST_FREEPVP_CHALLENGE":
            if pMsgBoxResult.eResult == MBR_OK:
                if GetNtlWorldConcept().IsEnableAction(E_ACTION_CAN_COMMUNICATION):
                    GetDboGlobal().GetGamePacketGenerator().SendFreeBattleAcceptRes(ACCEPT_RES_TYPE_OK)
                else:
                    Logic_WarnningWorldConceptActionMessage( WORLD_CONCEPT_SECOND_GRADE )
            elif pMsgBoxResult.eResult == MBR_CANCEL:
                GetDboGlobal().GetGamePacketGenerator().SendFreeBattleAcceptRes(ACCEPT_RES_TYPE_DENY)
            else:
                GetDboGlobal().GetGamePacketGenerator().SendFreeBattleAcceptRes(ACCEPT_RES_TYPE_CANCEL)

        elif pMsgBoxResult.strID == "DST_PARTY_CREATE":
            if pMsgBoxResult.eResult == MBR_OK:
                if not pMsgBoxResult.pData.pwcText:
                    return

                iLength = wcslen(pMsgBoxResult.pData.pwcText)

                if iLength < NTL_MIN_SIZE_PARTY_NAME or iLength > NTL_MAX_SIZE_PARTY_NAME:
                    GetAlarmManager().AlarmMessage("DST_PARTY_NAME_RULE")
                    return

                if GetChattingFilter().IsAnyInvalidText(pMsgBoxResult.pData.pwcText):
                    GetAlarmManager().AlarmMessage("DST_LOBBY_CAN_NOT_USE_THE_WORD")
                    return

                GetDboGlobal().GetGamePacketGenerator().SendPartyCreate(pMsgBoxResult.pData.pwcText)

        elif pMsgBoxResult.strID == "DST_PARTY_LEAVE_ASK":
            if pMsgBoxResult.eResult == MBR_OK:
                GetDboGlobal().GetGamePacketGenerator().SendPartyLeave()


        #case MBW_PARTY_RELEASE_CHARM:
        #	{
        #		if( pMsgBoxResult->eResult == MBR_OK )
        #		{
        #			sMsgBoxData* pMsgBoxData = reinterpret_cast<sMsgBoxData*>( pMsgBoxResult->pData );
        #			GetDboGlobal()->GetGamePacketGenerator()->SendPartyDeActivateCharm((RwUInt8)pMsgBoxData->uiParam);
        #		}
        #	}
        #	break;

        elif pMsgBoxResult.strID == "DST_STACKITEM_CONFIRM_DROP" or pMsgBoxResult.strID == "DST_ITEM_CONFIRM_DROP":
            if pMsgBoxResult.eResult == MBR_OK:
                bPacketLock = False

                if not Logic_ItemDeleteProc( pMsgBoxResult.pData.sItemInfo, bPacketLock ):
                    CDboEventGenerator.EnableItemIcon( True, pMsgBoxResult.pData.sItemInfo.ePlace, pMsgBoxResult.pData.sItemInfo.nSlotIdx, pMsgBoxResult.pData.sItemInfo.nPlaceIdx )
                elif bPacketLock:
                    listDropConfirmMsg: "LIST_MSGBOX" = None
                    iter: "LIST_MSGBOX_ITER" = None
                    GetMsgBox(pMsgBoxResult.strID.c_str(), listDropConfirmMsg )

                    for iter in range(listDropConfirmMsg.begin(), listDropConfirmMsg.end()):
                        pMsgBox = (*iter)

                        if pMsgBoxResult.pData.sItemInfo.hSerial == pMsgBox.GetMsgBoxData().sItemInfo.hSerial:
                            pMsgBox.DoNotHide()
                            break
            else:
                CDboEventGenerator.EnableItemIcon(True, pMsgBoxResult.pData.sItemInfo.ePlace, pMsgBoxResult.pData.sItemInfo.nSlotIdx, pMsgBoxResult.pData.sItemInfo.nPlaceIdx)
        elif pMsgBoxResult.strID == "DST_COMMERCIAL_MB_DELETE_TERM_LIMETED_ITEM_MSG":
            if pMsgBoxResult.eResult == MBR_OK:
                if pMsgBoxResult.pData.pwcText and wcscmp(pMsgBoxResult.pData.pwcText, L"DST_COMMERCIAL_MB_UPDATE_TERM_LIMETED_ITEM_BTN") == 0:
                    CDboEventGenerator.EnableItemIcon(True, pMsgBoxResult.pData.sItemInfo.ePlace, pMsgBoxResult.pData.sItemInfo.nSlotIdx, pMsgBoxResult.pData.sItemInfo.nPlaceIdx)

                    pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(pMsgBoxResult.pData.sItemInfo.hSerial))
                    if pItem:
                        pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
                        if pItemAttr:
                            pITEM_TBLDAT = pItemAttr.GetItemTbl()
                            if pITEM_TBLDAT:
                                CDboEventGenerator.OpenCommercialExtendGui( Logic_ItemGetGUI_EXTEND_MODEByCommonPointType(pITEM_TBLDAT.byCommonPointType), pITEM_TBLDAT.tblidx)
                else:  # DST_MSG_BTN_OK
                    bPacketLock = False

                    if not Logic_ItemDeleteProc(pMsgBoxResult.pData.sItemInfo, bPacketLock):
                        CDboEventGenerator.EnableItemIcon(True, pMsgBoxResult.pData.sItemInfo.ePlace, pMsgBoxResult.pData.sItemInfo.nSlotIdx, pMsgBoxResult.pData.sItemInfo.nPlaceIdx)
                    elif bPacketLock:
                        listDropConfirmMsg: "LIST_MSGBOX" = None
                        iter: "LIST_MSGBOX_ITER" = None
                        GetMsgBox(pMsgBoxResult.strID.c_str(), listDropConfirmMsg)

                        for iter in range(listDropConfirmMsg.begin(), listDropConfirmMsg.end()):
                            pMsgBox = (*iter)

                            if pMsgBoxResult.pData.sItemInfo.hSerial == pMsgBox.GetMsgBoxData().sItemInfo.hSerial:
                                pMsgBox.DoNotHide()
                                break
            else:
                CDboEventGenerator.EnableItemIcon(True, pMsgBoxResult.pData.sItemInfo.ePlace, pMsgBoxResult.pData.sItemInfo.nSlotIdx, pMsgBoxResult.pData.sItemInfo.nPlaceIdx)

        elif pMsgBoxResult.strID == "DST_STACKITEM_CONFIRM_DROP_ON_REMOTE_SELL":  # to do


        elif pMsgBoxResult.strID == "DST_TRADE_ACCEPT_TRADE":
            if pMsgBoxResult.eResult == MBR_OK:
                GetDboGlobal().GetGamePacketGenerator().SendTradeOkReq(GetDboGlobal().GetAskedPCSerial(), ACCEPT_RES_TYPE_OK)
            elif pMsgBoxResult.eResult == MBR_CANCEL:
                GetDboGlobal().GetGamePacketGenerator().SendTradeOkReq(GetDboGlobal().GetAskedPCSerial(), ACCEPT_RES_TYPE_DENY)
            else:
                GetDboGlobal().GetGamePacketGenerator().SendTradeOkReq(GetDboGlobal().GetAskedPCSerial(), ACCEPT_RES_TYPE_CANCEL)

        elif pMsgBoxResult.strID == "DST_GUILD_DO_MAKE":
            Logic_CancelNpcFacing()

            if pMsgBoxResult.eResult == MBR_OK:
                pwcText = pMsgBoxResult.pData.pwcText

                if not pwcText:
                    return

                iLength = wcslen(pwcText)

                if iLength < NTL_MIN_SIZE_GUILD_NAME or iLength > NTL_MAX_SIZE_GUILD_NAME:
                    GetAlarmManager().AlarmMessage("DST_GUILD_NAME_RULE")
                    return

                if GetChattingFilter().IsAnyInvalidText(pwcText):
                    GetAlarmManager().AlarmMessage("DST_LOBBY_CAN_NOT_USE_THE_WORD")
                    return

                GetDboGlobal().GetGamePacketGenerator().SendGuildCreateReq(Logic_GetAvatarTargetHandle(), pwcText)

        elif pMsgBoxResult.strID == "DST_GUILD_DO_DISSOLVE":
            Logic_CancelNpcFacing()

            if pMsgBoxResult.eResult == MBR_OK:
                GetDboGlobal().GetChatPacketGenerator().SendGuild_Disband_Req()
        elif pMsgBoxResult.strID == "DST_GUILD_INVITE_REQ":
            if pMsgBoxResult.eResult == MBR_OK:
                GetDboGlobal().GetChatPacketGenerator().SendGuild_Response_Invitation(NTL_INVITATION_RESPONSE_ACCEPT)
            elif pMsgBoxResult.eResult == MBR_CANCEL:
                GetDboGlobal().GetChatPacketGenerator().SendGuild_Response_Invitation(NTL_INVITATION_RESPONSE_DECLINE)
            # PeessiMsgBoxOpenCancel
        elif pMsgBoxResult.strID == "DST_GUILD_ENTRUST_MASTER":
            if pMsgBoxResult.eResult == MBR_OK:
                pCommunityGui = CCommunityGui(GetDialogManager().GetDialog(DIALOG_COMMUNITY))
                charID = pCommunityGui.GetGuildSelectedID()

                GetDboGlobal().GetChatPacketGenerator().SendGuild_Change_Guild_Master_Req(charID)
        elif pMsgBoxResult.strID == "DST_GUILD_APPOINT_SECOND_MASTER":
            if pMsgBoxResult.eResult == MBR_OK:
                pCommunityGui = CCommunityGui(GetDialogManager().GetDialog(DIALOG_COMMUNITY))
                charID = pCommunityGui.GetGuildSelectedID()

                GetDboGlobal().GetChatPacketGenerator().SendGuild_Appoint_Second_Master_Req(charID)
        elif pMsgBoxResult.strID == "DST_GUILD_DISMISS_SECOND_MASTER_REQ":
            if pMsgBoxResult.eResult == MBR_OK:
                pCommunityGui = CCommunityGui(GetDialogManager().GetDialog(DIALOG_COMMUNITY))
                charID = pCommunityGui.GetGuildSelectedID()

                GetDboGlobal().GetChatPacketGenerator().SendGuild_DIsmiss_Second_Master_Req(charID)
        elif pMsgBoxResult.strID == "DST_GUILD_KICK_OUT":
            if pMsgBoxResult.eResult == MBR_OK:
                pCommunityGui = CCommunityGui(GetDialogManager().GetDialog(DIALOG_COMMUNITY))
                charID = pCommunityGui.GetGuildSelectedID()

                GetDboGlobal().GetChatPacketGenerator().SendGuild_Kick_Out_Req(charID)
        elif pMsgBoxResult.strID == "DST_GUILD_LEAVE_ASK":
            if pMsgBoxResult.eResult == MBR_OK:
                GetDboGlobal().GetChatPacketGenerator().SendGuild_Leave_Req()
        elif pMsgBoxResult.strID == "DST_GUILD_ADD_FUNCTION":
            if pMsgBoxResult.eResult == MBR_OK:
                pMsgBoxData = sMsgBoxData( pMsgBoxResult.pData )
                GetDboGlobal().GetGamePacketGenerator().SendGuildFunctionAddReq(Logic_GetAvatarTargetHandle(), pMsgBoxData.byIndex)
            elif pMsgBoxResult.eResult == MBR_CANCEL:
                Logic_CancelNpcFacing()
        elif pMsgBoxResult.strID == "DST_GUILD_CONTRIBUTION_ZENNY":
            if pMsgBoxResult.eResult == MBR_OK:
                pMsgBoxData = sMsgBoxData( pMsgBoxResult.pData )
                GetDboGlobal().GetGamePacketGenerator().SendGuildGiveZenny(Logic_GetAvatarTargetHandle(), pMsgBoxData.uiParam)
            elif pMsgBoxResult.eResult == MBR_CANCEL:
                Logic_CancelNpcFacing()
        elif pMsgBoxResult.strID == "DST_GUILD_CHANGE_GUILD_NAME":
            if pMsgBoxResult.eResult == MBR_OK:
                pMsgBoxData = sMsgBoxData( pMsgBoxResult.pData )

                if not pMsgBoxData.pwcText:
                    return

                iLength = wcslen(pMsgBoxData.pwcText)

                if iLength < NTL_MIN_SIZE_GUILD_NAME or iLength > NTL_MAX_SIZE_GUILD_NAME:
                    GetAlarmManager().AlarmMessage("DST_GUILD_NAME_RULE")
                    return

                if GetChattingFilter().IsAnyInvalidText(pMsgBoxData.pwcText):
                    GetAlarmManager().AlarmMessage("DST_LOBBY_CAN_NOT_USE_THE_WORD")
                    return

                GetDboGlobal().GetGamePacketGenerator().SendGuildChangeNameReq(pMsgBoxData.pwcText, pMsgBoxData.sItemInfo.nPlaceIdx, pMsgBoxData.sItemInfo.nSlotIdx)
            elif pMsgBoxResult.eResult == MBR_CANCEL:
                Logic_CancelNpcFacing()
        elif pMsgBoxResult.strID == "DST_RENAME_MB_CHARAC_RENAME":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)

            if not pMsgBoxData.pwcText:
                return

            iLength = wcslen(pMsgBoxData.pwcText)

            if iLength < NTL_MIN_SIZE_CHAR_NAME or iLength > NTL_MAX_SIZE_CHAR_NAME:
                GetAlarmManager().AlarmMessage("DST_CHARACTER_NAME_RULE")
                return

            if GetChattingFilter().IsAnyInvalidText(pMsgBoxData.pwcText):
                GetAlarmManager().AlarmMessage("DST_LOBBY_CAN_NOT_USE_THE_WORD")
                return

            GetDboGlobal().GetGamePacketGenerator().SendCharRenameReq(pMsgBoxData.pwcText, pMsgBoxData.sItemInfo.nPlaceIdx, pMsgBoxData.sItemInfo.nSlotIdx)

        elif pMsgBoxResult.strID == "DST_TUTORIAL_ASK_END":
            if pMsgBoxResult.eResult == MBR_OK:
                GetDboGlobal().GetGamePacketGenerator().SendTutorialPlayQuitReq()


        elif pMsgBoxResult.strID == "DST_BUS_ASK_GET_ON":
            if pMsgBoxResult.eResult == MBR_OK:
                pMsgBoxData = sMsgBoxData( pMsgBoxResult.pData )
                pActor = CNtlSobActor( pMsgBoxData.pData )
                API_GetSLPacketGenerator().SendRideOnBus(pActor.GetSerialID())
        elif pMsgBoxResult.strID == "DST_BUS_ASK_GET_OFF":
            if pMsgBoxResult.eResult == MBR_OK:
                API_GetSLPacketGenerator().SendRideOffBus()

        elif pMsgBoxResult.strID == "DST_ASK_CHANGE_CHANNEL":
            if pMsgBoxResult.eResult == MBR_OK:
                hServer = GetLobbyManager().GetSelectedServerHandle()
                pLobby = GetLobbyManager().GetLobby(hServer)
                if not pLobby:
                    DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                    return

                pGui = CChannelChangeGui( GetDialogManager().GetDialog(DIALOG_CHANNGEL_CHANGE) )

                if pGui.GetSelectedChannelIndex() == pLobby.GetSelectedChannelIndex():
                    GetAlarmManager().AlarmMessage("DST_ALREADY_SAME_CHANNEL")
                    return

                pMsgBoxData = sMsgBoxData( pMsgBoxResult.pData )

                GetDboGlobal().GetGamePacketGenerator().SendChannelChangeReq(pMsgBoxData.byIndex)

        #/*case MBW_HOIPOIMIX_SET_FARE:
        #	{
        #		if( pMsgBoxResult->eResult == MBR_OK )
        #		{
        #			sMsgBoxData* pData = (sMsgBoxData*)pMsgBoxResult->pData;

        #			RwUInt8 bySetFare = (RwUInt8)_wtoi( pData->pwcText );

        #			if( bySetFare < 50 || bySetFare > 200 )
        #			{
        #				GetAlarmManager()->AlarmMessage( DST_HOIPOIMIX_GUIDE_FARERATE_ERROR );
        #				break;
        #			}

        #			GetDboGlobal()->GetGamePacketGenerator()->SendHoipoiMixItemMachineFare(
        #				pData->hExtendHandle, bySetFare );
        #		}
        #	}
        #	break;*/
        elif pMsgBoxResult.strID == "DST_VEHICLE_ASK_GET_OFF":
            if pMsgBoxResult.eResult == MBR_OK:
                API_GetSLPacketGenerator().SendVehicle_EndReq()

        elif pMsgBoxResult.strID == "DST_CCBD_LEAVE_CCBD":
            if pMsgBoxResult.eResult == MBR_OK:
                GetDboGlobal().GetGamePacketGenerator().SendBattleDungeonLeaveReq()

        elif pMsgBoxResult.strID == "DST_TUTORIAL_ASK_BEGIN":
            if MBR_OK == pMsgBoxResult.eResult:
                GetDboGlobal().SetEnterTutorial(True)
            elif pMsgBoxResult.eResult == MBR_CANCEL:
                GetDboGlobal().SetEnterTutorial(False)

            CDboEventGenerator.LobbyEvent(LMT_GAME_SERVER_WAIT_CHECK_REQ)
        elif pMsgBoxResult.strID == "DST_LOBBY_ADD_CHARACTER":
            if pMsgBoxResult.eResult == MBR_OK:
                CDboEventGenerator.LobbyEvent(LMT_CREATE_CHARACTER)
        elif pMsgBoxResult.strID == "DST_LOBBY_DEL_CHARACTER":
            DBO_WARNING_MESSAGE("ABC")

            if MBR_OK == pMsgBoxResult.eResult:
                pwcText = pMsgBoxResult.pData.pwcText

                if not pwcText:
                    return

                if wcslen(pwcText) == 0:
                    GetAlarmManager().AlarmMessage("DST_LOBBY_EMPTYNAME")
                    return

                # 캐릭터 삭제
                hServer = GetLobbyManager().GetSelectedServerHandle()
                pLobby = GetLobbyManager().GetLobby(hServer)
                if not pLobby:
                    DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                    return

                pLOBBY_CHARACTER = pLobby.GetCharacter( pLobby.GetSelectedCharacterIndex() )
                if not pLOBBY_CHARACTER:
                    DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
                    return


                charID = pLOBBY_CHARACTER.tSummary.charId

                GetDboGlobal().GetLobbyPacketGenerator().SendCharDelReq(charID, pwcText)
                GetCharStageState().ChangeState(CHAR_STATE_SELECT_DEL_CHAR)

        elif pMsgBoxResult.strID == "DST_LOBBY_RECOVERY_CHAR":
            if MBR_OK == pMsgBoxResult.eResult:
                pwcText = pMsgBoxResult.pData.pwcText

                if not pwcText:
                    return

                if wcslen(pwcText) == 0:
                    GetAlarmManager().AlarmMessage("DST_LOBBY_EMPTYNAME")
                    return

                # 캐릭터 복구
                hServer = GetLobbyManager().GetSelectedServerHandle()
                pLobby = GetLobbyManager().GetLobby(hServer)
                if not pLobby:
                    DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                    return

                pLOBBY_CHARACTER = pLobby.GetCharacter( pLobby.GetSelectedCharacterIndex() )
                if not pLOBBY_CHARACTER:
                    DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
                    return


                GetDboGlobal().GetLobbyPacketGenerator().SendCharDelCancelReq(pLOBBY_CHARACTER.tSummary.charId, pwcText)
                GetCharStageState().ChangeState(CHAR_STATE_SELECT_RECOVERY_CHAR)

        elif pMsgBoxResult.strID == "DST_LOBBY_WAIT_GAME_SERVER_CONNECT":
            if MBR_CANCEL == pMsgBoxResult.eResult:
                GetDboGlobal().GetLobbyPacketGenerator().SendCharConnectGameServer_WaitCancelReq( GetCharStageState().GetSelectedChannelIndex() )
                GetCharStageState().ChangeState(CHAR_STATE_CANCEL_WAIT_GAME_SERVER_CONNECT)
        elif pMsgBoxResult.strID == "DST_DOJO_ASK_ESTABLISHMENT":
            if MBR_OK == pMsgBoxResult.eResult:
                hNPC = Logic_GetAvatarTargetHandle()
                pNPC_TBLDAT = Logic_GetNPCDataFromSob(hNPC)
                if pNPC_TBLDAT:
                    GetDboGlobal().GetGamePacketGenerator().SendDojo_CreateReq(hNPC)
                else:
                    DBO_WARNING_MESSAGE("Not exist NPC table of handle : " << hNPC)

                    Logic_CancelNpcFacing()
            else:
                Logic_CancelNpcFacing()

        elif pMsgBoxResult.strID == "DST_DOJO_ASK_UPGRAGE_WITH_ZENNY_AND_HOIPOI":
            if MBR_OK == pMsgBoxResult.eResult:
                pMsgBoxData = sMsgBoxData( pMsgBoxResult.pData )
                GetDboGlobal().GetGamePacketGenerator().SendDojo_FunctionAddReq(Logic_GetAvatarTargetHandle(), pMsgBoxData.ucData[0], pMsgBoxData.ucData[1], pMsgBoxData.ucData[2])
            else:
                CDboEventGenerator.EnableItemIcon(True, PLACE_DOJO_UPRAGE, 0)
        elif pMsgBoxResult.strID == "DST_DOJO_ADD_FUNCTION":
            if pMsgBoxResult.eResult == MBR_OK:
                pMsgBoxData = sMsgBoxData( pMsgBoxResult.pData )
                GetDboGlobal().GetGamePacketGenerator().SendDojo_FunctionAddReq(Logic_GetAvatarTargetHandle(), pMsgBoxData.byIndex, INVALID_BYTE, INVALID_BYTE)
            elif pMsgBoxResult.eResult == MBR_CANCEL:
                Logic_CancelNpcFacing()
        elif pMsgBoxResult.strID == "DST_DOJO_ASK_UPGRAGE_WITH_ZENNY":
            if MBR_OK == pMsgBoxResult.eResult:
                pMsgBoxData = sMsgBoxData( pMsgBoxResult.pData )
                GetDboGlobal().GetGamePacketGenerator().SendDojo_FunctionAddReq(Logic_GetAvatarTargetHandle(), pMsgBoxData.ucData[0], INVALID_BYTE, INVALID_BYTE)
            else:
                CDboEventGenerator.EnableItemIcon(True, PLACE_DOJO_UPRAGE, 0)
        elif pMsgBoxResult.strID == "DST_DRAGONBALL_SCRAMBLE_JOIN_CONFIRM_MSGBOX":
            if MBR_OK == pMsgBoxResult.eResult:
                GetDboGlobal().GetGamePacketGenerator().SendDragonballScrambleJoinReq()
        elif pMsgBoxResult.strID == "DST_DOJO_ADD_TENKAI_SEED":
            if MBR_OK == pMsgBoxResult.eResult:
                pwcName = pMsgBoxResult.pData.pwcText

                if not pwcName:
                    GetAlarmManager().AlarmMessage("DST_LOBBY_EMPTYNAME")
                    return

                iLength = wcslen(pwcName)

                if iLength < NTL_MIN_SIZE_CHAR_NAME or iLength > NTL_MAX_SIZE_CHAR_NAME:
                    GetAlarmManager().AlarmMessage("DST_CHARACTER_NAME_RULE")
                    return

                if GetChattingFilter().IsAnyInvalidText(pwcName):
                    GetAlarmManager().AlarmMessage("DST_LOBBY_CAN_NOT_USE_THE_WORD")
                    return

                GetDboGlobal().GetChatPacketGenerator().SendDojo_BudokaiSeedAddReq(pwcName)
        #case MBW_DOGI_ASK_APPLY_CHANGE:
        #	{
        #		if( MBR_OK == pMsgBoxResult->eResult )
        #		{
        #			CNtlSobAvatar*	pAvatar	= GetNtlSLGlobal()->GetSobAvatar();
        #			CNtlGuild*		pGuild	= pAvatar->GetGuild();
        #			sDBO_DOGI_DATA	tDogiData;

        #			tDogiData.guildId		= pGuild->GetGuildID();
        #			tDogiData.byType		= INVALID_BYTE;
        #			tDogiData.byGuildColor	= pMsgBoxResult->pData->byIndex;
        #			tDogiData.byDojoColor	= pGuild->GetDojoDogiColorIndex();

        #			if( pGuild->IsChangedGuildDogiColor() )
        #			{
        #				GetDboGlobal()->GetGamePacketGenerator()->SendGuildDogi_ChagneReq(pMsgBoxResult->pData->hHandle, &tDogiData);
        #			}
        #			else
        #			{
        #				GetDboGlobal()->GetGamePacketGenerator()->SendGuildDogi_CreateReq(pMsgBoxResult->pData->hHandle, &tDogiData);
        #			}
        #		}
        #		else
        #		{
        #			CDboEventGenerator::EnableItemIcon(TRUE, PLACE_DOGI, 0);
        #		}
        #		break;
        #	}
        #case MBW_DOJO_DOGI_ASK_APPLY_CHANGE:
        #	{
        #		if( MBR_OK == pMsgBoxResult->eResult )
        #		{
        #			CNtlSobAvatar*	pAvatar	= GetNtlSLGlobal()->GetSobAvatar();
        #			CNtlGuild*		pGuild	= pAvatar->GetGuild();
        #			sDBO_DOGI_DATA	tDogiData;

        #			tDogiData.guildId		= pGuild->GetGuildID();
        #			tDogiData.byType		= INVALID_BYTE;
        #			tDogiData.byGuildColor	= pGuild->GetGuildDogiColorIndex();
        #			tDogiData.byDojoColor	= pMsgBoxResult->pData->byIndex;

        #			if( pGuild->IsChangedDojoDogiColor() )
        #			{
        #				GetDboGlobal()->GetGamePacketGenerator()->SendDogi_ChagneReq(pMsgBoxResult->pData->hHandle, &tDogiData);
        #			}
        #			else
        #			{
        #				GetDboGlobal()->GetGamePacketGenerator()->SendDogi_CreateReq(pMsgBoxResult->pData->hHandle, &tDogiData);
        #			}
        #		}
        #		else
        #		{
        #			CDboEventGenerator::EnableItemIcon(TRUE, PLACE_DOGI, 0);
        #		}
        #		break;
        #	}
        elif pMsgBoxResult.strID == "DST_DOJO_SCRAMBLE_ACCEPT_CHALLENGE":
            if MBR_OK == pMsgBoxResult.eResult:
                GetDboGlobal().GetGamePacketGenerator().SendDojo_ScrambleResponseReq(True)
            else:
                GetDboGlobal().GetGamePacketGenerator().SendDojo_ScrambleResponseReq(False)
        elif pMsgBoxResult.strID == "DST_DOJO_SCRAMBLE_ASK_CHALLENGE":
            if MBR_OK == pMsgBoxResult.eResult:
                hTarget = Logic_GetAvatarTargetHandle()
                GetDboGlobal().GetGamePacketGenerator().SendDojo_ScrambleReq(hTarget)
        elif pMsgBoxResult.strID == "DST_DOJO_SCRAMBLE_ASK_TELEPORT":
            if MBR_OK == pMsgBoxResult.eResult:
                pAvatar = GetNtlSLGlobal().GetSobAvatar()
                if not pAvatar:
                    DBO_FAIL("Not exist avatar instance")
                    return

                pDojo = pAvatar.GetDojo()
                pSCRAMBLE_INFO = pDojo.GetScramble()

                if TELEPORT_TYPE_INVALID == pSCRAMBLE_INFO.byTeleportProposalIndex:
                    DBO_WARNING_MESSAGE("byTeleportProposalIndex is INVALID")
                    return

                GetDboGlobal().GetGamePacketGenerator().SendTeleportConfirmReq( True, pSCRAMBLE_INFO.byTeleportProposalIndex )
        #case MBW_HOIPOIMIX_SKILL_SET_MSGBOX:
        #	{
        #		if( pMsgBoxResult->eResult == MBR_OK )
        #		{
        #			GetDboGlobal()->GetGamePacketGenerator()->SendHoipoiMixJobSetReq( pMsgBoxResult->pData->hExtendHandle, pMsgBoxResult->pData->byIndex );
        #		}
        #	}
        #	break;
        #case MBW_HOIPOIMIX_SKILL_RESET_MSGBOX:
        #	{
        #		 if( pMsgBoxResult->eResult == MBR_OK )
        #		 {
        #			GetDboGlobal()->GetGamePacketGenerator()->SendHoipoiMixJobResetReq( pMsgBoxResult->pData->hExtendHandle, pMsgBoxResult->pData->byIndex );
        #		 }
        #	}
        elif pMsgBoxResult.strID == "DST_LOBBY_ASK_RENAME":
            if MBR_OK != pMsgBoxResult.eResult:
                return

            pwcText = pMsgBoxResult.pData.pwcText

            if False == Logic_IsUsableCharacterName_with_WarningMessage(pwcText):
                return

            hServer = GetLobbyManager().GetSelectedServerHandle()
            pLobby = GetLobbyManager().GetLobby(hServer)
            if not pLobby:
                DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
                return

            pLOBBY_CHARACTER = pLobby.GetCharacter( pLobby.GetSelectedCharacterIndex() )
            if not pLOBBY_CHARACTER:
                DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
                return


            charID = pLOBBY_CHARACTER.tSummary.charId

            GetDboGlobal().GetLobbyPacketGenerator().SendCharRenameReq(charID, GetACP(), pwcText)
            GetCharStageState().ChangeState(CHAR_STATE_SELECT_RENAME_REQ)
            GetLobbyManager().SetReservedRename(pwcText)
        elif pMsgBoxResult.strID == "DST_SEALING_EXTRACT_CONFIRM_BOX":
            if pMsgBoxResult.eResult == MBR_OK:
                GetDboGlobal().GetGamePacketGenerator().SendItemSealExtractReq(pMsgBoxResult.pData.sItemInfo.nPlaceIdx, pMsgBoxResult.pData.sItemInfo.nSlotIdx)
        elif pMsgBoxResult.strID == "DST_REVERTED_MB_CONFIRM_ACTIVATE":
            if pMsgBoxResult.eResult == MBR_OK:
                pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)

                if pMsgBoxData.sMoveEquipInfo.bBank:  # move item from bank to equipment
                    if GetDboGlobal().GetGamePacketGenerator().SendBankMove(pMsgBoxData.sMoveEquipInfo.hNPCHandle, pMsgBoxData.sMoveEquipInfo.bySrcPlace, pMsgBoxData.sMoveEquipInfo.bySrcPos, CONTAINER_TYPE_EQUIP, pMsgBoxData.sMoveEquipInfo.byDestPos) == False:
                        GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")
                elif pMsgBoxData.sMoveEquipInfo.bGuildBank:  # move item from guild bank to equipment
                    if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseMoveReq(pMsgBoxData.sMoveEquipInfo.hNPCHandle, pMsgBoxData.sMoveEquipInfo.bySrcPlace, pMsgBoxData.sMoveEquipInfo.bySrcPos, CONTAINER_TYPE_EQUIP, pMsgBoxData.sMoveEquipInfo.byDestPos) == False:
                        GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")
                else:  # move item from inventory to equipment
                    if GetDboGlobal().GetGamePacketGenerator().SendItemMoveReq(pMsgBoxData.sMoveEquipInfo.bySrcPlace, pMsgBoxData.sMoveEquipInfo.bySrcPos, CONTAINER_TYPE_EQUIP, pMsgBoxData.sMoveEquipInfo.byDestPos) == False:
                        GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")
        elif pMsgBoxResult.strID == "DST_INVENTORY_SORT_MSGBOX":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)

            # a picked icon would point at a slot the sort moves
            if GetIconMoveManager().IsActive():
                GetIconMoveManager().IconMoveEnd()

            # byIndex: inventory type (0 bag, 2 private bank), hHandle: bank npc
            GetDboGlobal().GetGamePacketGenerator().SendInventorySortReq(pMsgBoxData.byIndex, pMsgBoxData.hHandle)
        elif pMsgBoxResult.strID == "DST_DWC_ENTER_QUESTION":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)
            GetDboGlobal().GetGamePacketGenerator().SendDwcEnterReq(pMsgBoxData.sDwcEnter.hNpc, pMsgBoxData.sDwcEnter.dwcTblidx)
        elif pMsgBoxResult.strID == "DST_REWARD_SENT_CHARACTER":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            # tw: an account reward goes to the character that takes it
            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)
            GetDboGlobal().GetGamePacketGenerator().SendEventRewardSelectReq(pMsgBoxData.sEventReward.hNpc, pMsgBoxData.sEventReward.eventTblidx)
        elif pMsgBoxResult.strID == "DST_DWC_ENTER_CONFIRM":
            # the timeout answers no as well
            GetDboGlobal().GetGamePacketGenerator().SendDwcEnterConfirmReq(pMsgBoxResult.eResult == MBR_OK)
        elif pMsgBoxResult.strID == "DST_DISASSEMBLE_GRADE_ALRAM":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            # hSerial: smithy npc, nPlaceIdx/nSlotIdx: upgraded item (see Logic_ItemDisassembleProc)
            pInfo = &sMsgBoxData(pMsgBoxResult.pData).sItemInfo
            GetDboGlobal().GetGamePacketGenerator().SendItemDisassembleReq(pInfo.hSerial, RwUInt8(pInfo.nPlaceIdx), RwUInt8(pInfo.nSlotIdx))
        elif pMsgBoxResult.strID == "DST_BUFF_MB_DELETE_SUB_BUFF_MSG":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)

            # the server switches auto pots on/off and removes other sub buffs
            GetDboGlobal().GetGamePacketGenerator().SendBuffDropReq(pMsgBoxData.sBuffInfo.byBuffIndex, pMsgBoxData.sBuffInfo.byBuffSourceType, pMsgBoxData.sBuffInfo.buffSourceTblidx)
        elif pMsgBoxResult.strID == "DST_NPC_SKILL_POINT_RESET_MSG":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)

            if GetDboGlobal().GetGamePacketGenerator().SendSkillInitReq(pMsgBoxData.hHandle) == False:
                GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")
        elif pMsgBoxResult.strID == "DST_COMMERCIAL_SKILL_POINT_RESET_PLUS_MSG":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)

            if GetDboGlobal().GetGamePacketGenerator().SendSkillResetPlusReq(pMsgBoxData.sItemInfo.nPlaceIdx, pMsgBoxData.sItemInfo.nSlotIdx) == False:
                GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")
        elif pMsgBoxResult.strID == "DST_ITEM_BEAD_DESTROY_CONFIR_MESSAGE":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)

            if GetDboGlobal().GetGamePacketGenerator().SendItemSocketDestroyBeadReq(pMsgBoxData.sItemInfo.nPlaceIdx, pMsgBoxData.sItemInfo.nSlotIdx) == False:
                GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")
        elif pMsgBoxResult.strID == "DST_NPCSHOP_ITEMSWAP_BUY_CONFIRM":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)

            if GetDboGlobal().GetGamePacketGenerator().SendItemExchangeReq(pMsgBoxData.hExtendHandle, pMsgBoxData.sShopBuy.byItemPos, pMsgBoxData.sShopBuy.byMerchantTab, pMsgBoxData.sShopBuy.byStack) == False:
                GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")
        elif pMsgBoxResult.strID == "DST_NPCSHOP_FREE_ITEMSWAP_BUY_CONFIRM":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)

            if GetDboGlobal().GetGamePacketGenerator().SendItemExchangeReq(pMsgBoxData.hExtendHandle, pMsgBoxData.sShopBuy.byItemPos, pMsgBoxData.sShopBuy.byMerchantTab, pMsgBoxData.sShopBuy.byStack) == False:
                GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")
        elif pMsgBoxResult.strID == "DST_PORTAL_CONFIRM":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)

            if GetDboGlobal().GetGamePacketGenerator().SendPortalReq(pMsgBoxData.hHandle, pMsgBoxData.byIndex) == False:
                GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")
        elif pMsgBoxResult.strID == "DST_YADRAT_MB_GET_ITEM":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)

            GetDboGlobal().GetGamePacketGenerator().SendCashItemMoveReq(pMsgBoxData.uiParam)
        elif pMsgBoxResult.strID == "DST_YADRAT_MB_ITEM_USE_HLS_ITEM_TYPE_DEFAULT":
            if pMsgBoxResult.eResult != MBR_OK:
                return

            pMsgBoxData = sMsgBoxData(pMsgBoxResult.pData)

            GetDboGlobal().GetGamePacketGenerator().SendCashItemUseReq(pMsgBoxData.uiParam)
    elif msg.Id == g_EventChangeWorldConceptState:
        pData = SNtlEventWorldConceptState( msg.pData )

        if pData.uiState == WORLD_STATE_EXIT:
            match pData.eWorldConcept:
                case WORLD_PLAY_TUTORIAL:
                    case WORLD_PLAY_PARTY_DUNGEON:
                        case WORLD_PLAY_TLQ:
                            DeleteMsgBox("DST_NPC_SERVER_MSG_SHUTDOWN_NOTICE")
                break

                case WORLD_PLAY_TIME_MACHINE:
                    DeleteMsgBox("DST_REGEN_PLAYER_TMQ")
                break

                case WORLD_PLAY_CCBD:
                    DeleteMsgBox("DST_CCBD_LEAVE_CCBD")
                break

                case WORLD_PLAY_DWC:
                    DeleteMsgBox("DST_REGEN_PLAYER_PARTY_DUNGEON")
                break
    elif msg.Id == g_EventGameServerChangeOut:
        DeleteAllMsgBoxExceptNetConnectBox()
    elif msg.Id == g_EventSobRevivalNotify:
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_MAINWORLD_WITH_POPO")
        GetMsgBoxManager().DeleteMsgBox( "DST_REGEN_PLAYER_MAINWORLD" )
        GetMsgBoxManager().DeleteMsgBox( "DST_REGEN_PLAYER_TLQ" )
        GetMsgBoxManager().DeleteMsgBox( "DST_REGEN_PLAYER_TMQ" )
        GetMsgBoxManager().DeleteMsgBox( "DST_REGEN_PLAYER_PARTY_DUNGEON" )
        GetMsgBoxManager().DeleteMsgBox( "DST_REGEN_PLAYER_DOJO" )
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_CCBD")
    elif msg.Id == g_EventResize:
        pPacket = SNtlPLEventResize( msg.pData )

        iter: "LIST_MSGBOX_ITER" = None

        for iter in range(m_listMsgBox.begin(), m_listMsgBox.end()):
            pMsgBox = (*iter)
            pMsgBox.PositionAlign( pPacket.iWidht, pPacket.iHeight )

        for iter in range(m_listPopupMsgBox.begin(), m_listPopupMsgBox.end()):
            pMsgBox = (*iter)
            pMsgBox.PositionAlign( pPacket.iWidht, pPacket.iHeight )

def LinkEvent(self, arg1) -> "VOID":
    # Event Link
    LinkMsg( g_EventMsgBoxShow )
    LinkMsg( g_EventMsgBoxResult )
    LinkMsg( g_EventChangeWorldConceptState )
    LinkMsg( g_EventSobRevivalNotify )
    LinkMsg( g_EventGameServerChangeOut )
    LinkMsg( g_EventResize )

def UnLinkEvent(self, arg1) -> "VOID":
    # Event Unlink
    UnLinkMsg( g_EventMsgBoxShow )
    UnLinkMsg( g_EventMsgBoxResult )
    UnLinkMsg( g_EventChangeWorldConceptState )
    UnLinkMsg( g_EventSobRevivalNotify )
    UnLinkMsg( g_EventGameServerChangeOut )
    UnLinkMsg( g_EventResize )
