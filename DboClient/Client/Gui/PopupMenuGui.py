# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PopupMenuGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/PopupMenuGui.cpp` (1062 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from PopupMenuGui import *  # noqa: F403 (it is fine)

# Shared and Table
from NtlStringUtil import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Simulation
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobItemIcon import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)

# Dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from CursorManager import *  # noqa: F403 (it is fine)



ICONPOPUP_MENU_START_X = 0
ICONPOPUP_MENU_START_Y = 0
ICONPOPUP_ITEM_WIDTH = 167
ICONPOPUP_ITEM_HEIGHT = 22
ICONPOPUP_MARGIN_X = 10
ICONPOPUP_MARGIN_Y = 10
ICONPOPUP_SPACE = 1

ICONPOPUP_POINT_MARGIN_X = 5
ICONPOPUP_POINT_MARGIN_Y = 5

#//////////////////////////////////////////////////////////////////////////////
def CaptureMouseDown(self, key) -> "VOID":
    if not IsShow():
        return

    if m_pThis.PosInRect( key.m_fX, key.m_fY ) != gui.CComponent.INRECT:
        Show( False )

#//////////////////////////////////////////////////////////////////////////////

def __init__(self, pIconPopup, pButton, eWork):
    m_pIconPopup = pIconPopup
    m_pButton = pButton
    m_eWork = eWork

    m_slotClick = m_pButton.SigClicked().Connect( self, CIconPopupItem.OnClick )
    m_pButton.Show( False )

def __del__(self, arg1):
    NTL_DELETE( m_pButton )

def SetPosition(self, nX, nY) -> "VOID":
    m_pButton.SetPosition( nX, nY )

def SetColor(self, dwColorUp, dwColorDown, dwColorFoc, dwColorDis) -> "VOID":
    m_pButton.SetTextUpColor( dwColorUp )
    m_pButton.SetTextDownColor( dwColorDown )
    m_pButton.SetTextFocusColor( dwColorFoc )
    m_pButton.SetTextDisableColor( dwColorDis )
    m_pButton.ApplyText()

def Show(self, bShow) -> "VOID":
    m_pButton.Show( bShow )

def OnClick(self, pComponent) -> "VOID":
    m_pIconPopup.Show( False )

    if m_eWork == PMW_CANCEL:
        return

    if m_eWork == PMW_DELETE:
        Logic_ItemDropConfirmProc()
    elif m_eWork == PMW_DIVIDE:
        pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( m_pIconPopup.GetSerial() ) )
        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
        rtScreen = m_pIconPopup.GetScreenRect()
        CDboEventGenerator.CalcPopupShow( True, m_pIconPopup.GetSerial(), m_pIconPopup.GetPlace(), rtScreen.left, rtScreen.top, pItemAttr.GetStackNum() )
    elif m_eWork >= PMW_SET_SHARETARGET_1 and m_eWork <= PMW_UNSET_SHARETARGET_5:
        bySlot: "RwInt32" = None

        if m_eWork < PMW_UNSET_SHARETARGET_1:
            bySlot = m_eWork - PMW_SET_SHARETARGET_1
        else:
            bySlot = m_eWork - PMW_UNSET_SHARETARGET_1

        GetDboGlobal().GetGamePacketGenerator().SendPartyShareTargetReq( bySlot, m_pIconPopup.GetSerial() )
    elif m_eWork == PMW_ITEM_SORT:
        # tw: confirm first, the bank menu passes the bank npc as serial
        sData: "sMsgBoxData" = None
        bBank = m_pIconPopup.GetPlace() == PLACE_SUB_WAREHOUSE_MENU

        sData.hHandle = bBank ? m_pIconPopup.GetSerial() : INVALID_SERIAL_ID
        sData.byIndex = bBank ? 2 : 0

        GetAlarmManager().FormattedAlarmMessage("DST_INVENTORY_SORT_MSGBOX", False, sData, GetDisplayStringManager().GetString(bBank ? "DST_WAREHOUSE_NAME" : "DST_MAINMENU_INVEN"))
    elif m_eWork == PMW_HELP:
        CDboEventGenerator.OpenHelpContent(DIALOG_BAGSLOT)
    elif m_eWork == PMW_SCOUTER_CHECK_MENU_EQUIPMENT:
        GetDboGlobal().GetGamePacketGenerator().SendPCInfoView(Logic_GetAvatarTargetHandle())
    elif m_eWork == PMW_WAGU_ITEM_BUNCH:
        Info = GetNtlSobManager().GetSobObject(m_pIconPopup.GetSerial()).GetWaguInfo()
        CDboEventGenerator.WaguMachinesExcute(5, Info.MachineIndex, Info.Type, Info.NeedCoin)
    elif m_eWork == PMW_WAGU_ITEM_BUNCH2:
        Info = GetNtlSobManager().GetSobObject(m_pIconPopup.GetSerial()).GetWaguInfo()
        CDboEventGenerator.WaguMachinesExcute(10, Info.MachineIndex, Info.Type, Info.NeedCoin)
    else:
        CDboEventGenerator.IconPopupResult( m_pIconPopup.GetSerial(), m_pIconPopup.GetPlace(), m_pIconPopup.GetSlotIdx(), m_eWork )

#//////////////////////////////////////////////////////////////////////////////

def __init__(self, arg1):
    Init()

def __init__(self, szName):
    super().__init__()  # was a C++ initializer list: CPopupGui( szName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    memset( m_apMenu, 0, len( CIconPopupItem* ) * NUM_PMW )
    m_ePlace = PLACE_NONE
    m_hSerial = INVALID_SERIAL_ID

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CIconPopupGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\IconPopup.srf", "gui\\IconPopup.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    m_pThis.SetPriority(dDIALOGPRIORITY_HLSHOP)

    rect: "CRectangle" = None
    pButton = None
    pSurfaceMgr = GetNtlGuiManager().GetSurfaceManager()
    rect.SetRectWH( 0, 0, ICONPOPUP_ITEM_WIDTH, ICONPOPUP_ITEM_HEIGHT )

    for i in range(0, NUM_PMW):
        pButton = NTL_NEW gui.CButton( rect, GetPopupMenuName( i ), m_pThis, pSurfaceMgr )
        pButton.AddSurfaceDown( pSurfaceMgr.GetSurface( "IconPopup.srf", "srfBtnDown" ) )
        pButton.AddSurfaceFocus( pSurfaceMgr.GetSurface( "IconPopup.srf", "srfBtnFocus" ) )
        pButton.SetTextUpColor( NTL_BUTTON_UP_COLOR )
        pButton.SetTextDownColor( NTL_BUTTON_DOWN_COLOR )
        pButton.SetTextFocusColor( NTL_BUTTON_FOCUS_COLOR )
        pButton.SetTextDisableColor( NTL_BUTTON_DISABLE_COLOR )
        pButton.SetTextDownCoordDiff( NTL_BUTTON_CLICK_DIFFX, NTL_BUTTON_CLICK_DIFFY )
        pButton.ApplyText()
        pButton.SetToolTip(GetPopupMenuTooltip(i))

        m_apMenu[i] = NTL_NEW CIconPopupItem( self, pButton, i )

    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CIconPopupGui.OnCaptureMouseDown )
    m_slotCaptureKeyUp = GetNtlGuiManager().GetGuiManager().SigCaptureKeyUp().Connect( self, CIconPopupGui.OnCaptureKeyUp )

    Show( False )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    for i in range(0, NUM_PMW):
        if m_apMenu[i]:
            NTL_DELETE( m_apMenu[i] )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def ShowEvent(self, msg) -> "VOID":
    pData = SDboEventIconPopupShow( msg.pData )

    m_hSerial = pData.uiSerial
    m_ePlace = pData.nSrcPlace
    m_nSlotIdx = pData.nSrcSlotIdx

    ResetItem()

    # Items in a bag
    if pData.nSrcPlace == PLACE_BAG:
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hSerial) )
        pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )

        if pSobItem.IsStackable():
            # If you have items in the bag that overlap in the slots
            if GetDialogManager().IsOpenDialog(DIALOG_NPCSHOP):
                if pSobItemAttr.IsNeedToIdentify():
                    # 미확인 아이템
                    SelectItem( m_apMenu[PMW_PICKUP] )
                else:
                    if pData.nSrcPlace == PLACE_BAG:
                        SelectItem( m_apMenu[PMW_SELL] )

                    SelectItem( m_apMenu[PMW_PICKUP] )
                    SelectItem( m_apMenu[PMW_DIVIDE] )
            else:
                if pSobItemAttr.IsNeedToIdentify():
                    # 미확인 아이템
                    SelectItem( m_apMenu[PMW_PICKUP] )
                    SelectItem( m_apMenu[PMW_DELETE] )
                else:
                    # 일반적인 경우
                    if CNtlSobItemIcon( pSobItem.GetIcon() ).IsUsePossible():
                        SelectItem( m_apMenu[PMW_USE] )

                    SelectItem( m_apMenu[PMW_PICKUP] )
                    SelectItem( m_apMenu[PMW_DIVIDE] )
                    SelectItem( m_apMenu[PMW_DELETE] )
        else:
            # If the items in the bag can not be placed in the slot in duplicate
            if GetDialogManager().IsOpenDialog(DIALOG_NPCSHOP):
                # NPC 상점을 열었다면
                if pSobItemAttr.IsNeedToIdentify():
                    # 미확인 아이템
                    SelectItem( m_apMenu[PMW_PICKUP] )
                else:
                    if pData.nSrcPlace == PLACE_BAG:
                        SelectItem( m_apMenu[PMW_SELL] )

                    SelectItem( m_apMenu[PMW_EQUIP] )
                    SelectItem( m_apMenu[PMW_PICKUP] )
            else:
                if pSobItemAttr.IsNeedToIdentify():
                    # 미확인 아이템
                    SelectItem( m_apMenu[PMW_PICKUP] )
                else:
                    # 일반적인 경우
                    SelectItem( m_apMenu[PMW_EQUIP] )
                    SelectItem( m_apMenu[PMW_PICKUP] )
                    SelectItem( m_apMenu[PMW_DELETE] )
    elif pData.nSrcPlace == PLACE_SKILL:
        SelectItem( m_apMenu[PMW_USE] )
        SelectItem( m_apMenu[PMW_PICKUP] )
    elif pData.nSrcPlace == PLACE_QUICKSLOT:
        SelectItem( m_apMenu[PMW_USE] )
        SelectItem( m_apMenu[PMW_PULLOUT] )
    elif pData.nSrcPlace == PLACE_EQUIP:
        # 장비창인 아이템인 경우
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hSerial ) )

        if pSobItem.IsScouterItem():
            # 장비창의 스카우터 슬롯인 경우
            SelectItem( m_apMenu[PMW_VIEW] )

        SelectItem( m_apMenu[PMW_PICKUP] )
        SelectItem( m_apMenu[PMW_DELETE] )
    elif pData.nSrcPlace == PLACE_SCOUTER_SLOT:
        # 스카우터 슬롯인 경우
        SelectItem( m_apMenu[PMW_VIEW] )
        SelectItem( m_apMenu[PMW_PICKUP] )
        SelectItem( m_apMenu[PMW_DELETE] )
    elif pData.nSrcPlace == PLACE_BAGSLOT:
        if pData.nSrcSlotIdx == 0:
            SelectItem( m_apMenu[PMW_OPEN] )
        else:
            SelectItem( m_apMenu[PMW_OPEN] )
            SelectItem( m_apMenu[PMW_PICKUP] )
            #SelectItem( m_apMenu[PMW_DELETE], 2 );
    elif pData.nSrcPlace == PLACE_WAREHOUSE:
        SelectItem( m_apMenu[PMW_PICKUP] )
        SelectItem( m_apMenu[PMW_DIVIDE] )
        SelectItem( m_apMenu[PMW_DELETE] )
    elif pData.nSrcPlace == PLACE_SUB_TARGETUI:
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        pParty = pAvatar.GetParty()
        pGuild = pAvatar.GetGuild()
        pTarget = GetNtlSobManager().GetSobObject( m_hSerial )

        if pData.nSrcSlotIdx == 0:
            if pTarget.GetClassID() == SLCLASS_PLAYER:
                pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
                pWorldTable = API_GetTableContainer().GetWorldTable()
                pWorldTblData = sWORLD_TBLDAT( pWorldTable.FindData(pAvatarInfo.sWorldInfo.tblidx) )
                NTL_ASSERT(pWorldTblData, "CIconPopupGui::ShowEvent, invalid world table index : " << pAvatarInfo.sWorldInfo.tblidx )
                bIamPartyLearder = Logic_I_am_PartyLeader()
                bCanPartyInvite = Logic_CanPartyInvite()

                # 파티
                if bIamPartyLearder:
                    if pParty.IsMember(m_hSerial):
                        SelectItem( m_apMenu[PMW_PARTY_LEADER_CHANGE] )

                        if bCanPartyInvite:
                            SelectItem( m_apMenu[PMW_PARTY_KICK_OUT] )
                    else:
                        if bCanPartyInvite:
                            SelectItem( m_apMenu[PMW_PARTY_INVITE] )
                elif pParty.IsHaveGroup() == False:
                    if bCanPartyInvite:
                        SelectItem( m_apMenu[PMW_PARTY_INVITE] )


                # 길드장이거나 부길드장일 경우의 메뉴
                if pGuild.IsGuildMaster( pAvatar.GetCharID() ) or pGuild.IsSecondGuildMaster( pAvatar.GetCharID() ):
                    SelectItem( m_apMenu[PMW_GUILD_INVITE] )

                if Logic_CanRequestTrade():
                    SelectItem( m_apMenu[PMW_USER_TRADE] )

                SelectItem( m_apMenu[PMW_FRIEND_ADD] )

                # 일반 월드에서
                if pWorldTblData.byWorldRuleType == GAMERULE_NORMAL:
                    if Logic_CanRequestFreeBattle():
                        SelectItem(m_apMenu[PMW_PVP_REQUEST_FIGHT])

                SelectItem( m_apMenu[PMW_FOLLOW] )

                SelectItem(m_apMenu[PMW_SEND_WHISPER])
                SelectItem(m_apMenu[PMW_USER_BLOCK])

                if Logic_ExistScouterEffect(ACTIVE_SCOUTER_CHECK_EQUIPMENT):
                    SelectItem(m_apMenu[PMW_SCOUTER_CHECK_MENU_EQUIPMENT])
        elif pData.nSrcSlotIdx == 1:
            #If you are a party leader, show shared targets.
            if pAvatar.GetSerialID() == pParty.GetLeaderHandle():
                pShareTargetInfos = pAvatar.GetParty().GetShareTargetInfos()

                for i in range(0, NTL_MAX_SHARETARGET_COUNT):
                    if pShareTargetInfos[i].hTarget != INVALID_SERIAL_ID:
                        SelectItem( m_apMenu[PMW_UNSET_SHARETARGET_1+i] )
                    else:
                        SelectItem( m_apMenu[PMW_SET_SHARETARGET_1+i] )
    elif pData.nSrcPlace == PLACE_SUB_PARTYMEMBERUI:
        pAvater = GetNtlSLGlobal().GetSobAvatar()
        hLeaderHandle = pAvater.GetParty().GetLeaderHandle()

        # 파티장일 경우의 메뉴
        if pAvater.GetSerialID() == hLeaderHandle:
            SelectItem( m_apMenu[PMW_PARTY_LEADER_CHANGE] )

            if Logic_CanPartyInvite():
                SelectItem( m_apMenu[PMW_PARTY_KICK_OUT] )
    elif pData.nSrcPlace == PLACE_QUESTBAG:
        SelectItem( m_apMenu[PMW_DELETE] )
    elif pData.nSrcPlace == PLACE_SUB_GUILD_DIALOG:
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        pGuild = pAvatar.GetGuild()

        if m_hSerial != pAvatar.GetCharID():
            if Logic_I_am_GuildLeader():
                SelectItem( m_apMenu[PMW_GUILD_CHANGE_MASTER] )

                if pGuild.IsSecondGuildMaster(m_hSerial):
                    SelectItem( m_apMenu[PMW_GUILD_DISAPPOINT_SECOND_MASTER] )
                else:
                    SelectItem( m_apMenu[PMW_GUILD_APPOINT_SECOND_MASTER] )

                SelectItem( m_apMenu[PMW_GUILD_KICK_OUT] )

            SelectItem( m_apMenu[PMW_GUILD_POST] )
    elif pData.nSrcPlace == PLACE_SUB_PARTY_MENU_MEMBER:
        pParty = GetNtlSLGlobal().GetSobAvatar().GetParty()
        bHaveParty = pParty.IsHaveGroup()
        bPartyLeader = Logic_I_am_PartyLeader()

        if not bHaveParty:
            SelectItem( m_apMenu[PMW_PARTY_CREATE] )

        if bPartyLeader:
            SelectItem( m_apMenu[PMW_PARTY_INVITE] )

        if bHaveParty:
            SelectItem( m_apMenu[PMW_PARTY_LEAVE] )
    elif pData.nSrcPlace == PLACE_SUB_PARTY_MENU_DIVIDE_ZENNY:
        pParty = GetNtlSLGlobal().GetSobAvatar().GetParty()
        byZennyLootingMethod = pParty.GetZennyLootingMethod()

        # 현재 선택된 제니 분배 방식은 다른 색으로 보여준다
        match byZennyLootingMethod:
            case NTL_PARTY_ZENNY_LOOTING_GREEDILY:
                SetColor( m_apMenu[PMW_PARTY_DIVIDE_PICKUP_PERSON], NTL_PARTY_BUTTON_UP_COLOR, NTL_PARTY_BUTTON_DOWN_COLOR, NTL_PARTY_BUTTON_FOCUS_COLOR, NTL_PARTY_BUTTON_DISABLE_COLOR )
                SetColor( m_apMenu[PMW_PARTY_DIVIDE_EQUAL], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR )
                break
            case NTL_PARTY_ZENNY_LOOTING_SHARED:
                SetColor( m_apMenu[PMW_PARTY_DIVIDE_PICKUP_PERSON], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR )
                SetColor( m_apMenu[PMW_PARTY_DIVIDE_EQUAL], NTL_PARTY_BUTTON_UP_COLOR, NTL_PARTY_BUTTON_DOWN_COLOR, NTL_PARTY_BUTTON_FOCUS_COLOR, NTL_PARTY_BUTTON_DISABLE_COLOR )
                break

        SelectItem( m_apMenu[PMW_PARTY_DIVIDE_PICKUP_PERSON] )
        SelectItem( m_apMenu[PMW_PARTY_DIVIDE_EQUAL] )
    elif pData.nSrcPlace == PLACE_SUB_PARTY_MENU_DIVIDE_ITEM:
        pParty = GetNtlSLGlobal().GetSobAvatar().GetParty()
        byItemLootingMethod = pParty.GetItemLootingMethod()

        # 현재 선택된 아이템 분배 방식은 다른 색으로 보여준다
        match byItemLootingMethod:
            case NTL_PARTY_ITEM_LOOTING_GREEDILY:
                SetColor( m_apMenu[PMW_PARTY_DIVIDE_PICKUP_PERSON], NTL_PARTY_BUTTON_UP_COLOR, NTL_PARTY_BUTTON_DOWN_COLOR, NTL_PARTY_BUTTON_FOCUS_COLOR, NTL_PARTY_BUTTON_DISABLE_COLOR )
                SetColor( m_apMenu[PMW_PARTY_DIVIDE_ORDER], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR )
                SetColor( m_apMenu[PMW_PARTY_GRADE_ITEM], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR )
                #SetColor( m_apMenu[PMW_PARTY_USE_INVEN], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR );
                break
            case NTL_PARTY_ITEM_LOOTING_IN_ORDER:
                SetColor( m_apMenu[PMW_PARTY_DIVIDE_PICKUP_PERSON], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR )
                SetColor( m_apMenu[PMW_PARTY_DIVIDE_ORDER], NTL_PARTY_BUTTON_UP_COLOR, NTL_PARTY_BUTTON_DOWN_COLOR, NTL_PARTY_BUTTON_FOCUS_COLOR, NTL_PARTY_BUTTON_DISABLE_COLOR )
                SetColor( m_apMenu[PMW_PARTY_GRADE_ITEM], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR )
                #SetColor( m_apMenu[PMW_PARTY_USE_INVEN], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR );
                break
            case NTL_PARTY_ITEM_LOOTING_IN_ORDER_SEPERATELY:
                SetColor( m_apMenu[PMW_PARTY_DIVIDE_PICKUP_PERSON], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR )
                SetColor( m_apMenu[PMW_PARTY_DIVIDE_ORDER], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR )
                SetColor( m_apMenu[PMW_PARTY_GRADE_ITEM], NTL_PARTY_BUTTON_UP_COLOR, NTL_PARTY_BUTTON_DOWN_COLOR, NTL_PARTY_BUTTON_FOCUS_COLOR, NTL_PARTY_BUTTON_DISABLE_COLOR )
                #SetColor( m_apMenu[PMW_PARTY_USE_INVEN], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR );
                break
            case NTL_PARTY_ITEM_LOOTING_IN_LEADER:
                case NTL_PARTY_ITEM_LOOTING_BY_ZENNY:
                    case NTL_PARTY_ITEM_LOOTING_DICE:
                        SetColor( m_apMenu[PMW_PARTY_DIVIDE_PICKUP_PERSON], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR )
                        SetColor( m_apMenu[PMW_PARTY_DIVIDE_ORDER], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR )
                        SetColor( m_apMenu[PMW_PARTY_GRADE_ITEM], NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_DISABLE_COLOR )
                        #SetColor( m_apMenu[PMW_PARTY_USE_INVEN], NTL_PARTY_BUTTON_UP_COLOR, NTL_PARTY_BUTTON_DOWN_COLOR, NTL_PARTY_BUTTON_FOCUS_COLOR, NTL_PARTY_BUTTON_DISABLE_COLOR );
                        break

        SelectItem( m_apMenu[PMW_PARTY_DIVIDE_PICKUP_PERSON] )
        SelectItem( m_apMenu[PMW_PARTY_DIVIDE_ORDER] )
        SelectItem( m_apMenu[PMW_PARTY_GRADE_ITEM] )
        #SelectItem( m_apMenu[PMW_PARTY_USE_INVEN] );
    elif pData.nSrcPlace == PLACE_SUB_PARTY_MENU_SWITCH:
        SelectItem( m_apMenu[PMW_PARTY_MENU_SWITCH_MEMBER] )
        SelectItem( m_apMenu[PMW_PARTY_MENU_SWITCH_MEMBER_BUFF] )
    elif pData.nSrcPlace == PLACE_SUB_PARTY_MENU_DUNGEON:
        SelectItem( m_apMenu[PMW_PARTY_DUNGEON_INIT] )
        SelectItem( m_apMenu[PMW_PARTY_DUNGEON_NORMAL] )
        SelectItem( m_apMenu[PMW_PARTY_DUNGEON_HARD] )
    elif pData.nSrcPlace == PLACE_SUB_BAG:
        SelectItem(m_apMenu[PMW_HELP])
        SelectItem(m_apMenu[PMW_ITEM_SORT])
    elif pData.nSrcPlace == PLACE_SUB_WAREHOUSE_MENU:
        SelectItem(m_apMenu[PMW_ITEM_SORT])
    elif pData.nSrcPlace == PLACE_WAGU_ITEM_BUNCH:
        SelectItem(m_apMenu[PMW_WAGU_ITEM_BUNCH])
        SelectItem(m_apMenu[PMW_WAGU_ITEM_BUNCH2])
    else:
        # Oh my goodness!
        #NTL_ASSERTFAIL( "CIconPopupGui::CalcFormatEvent : Wrong Place" );
        return

    if m_nSeletecItemCount == 0:
        Show(False)
        return

    # Cancel is in all windows
    SelectItem( m_apMenu[PMW_CANCEL] )

    RaiseTop()
    CalcRect( pData.nXPos, pData.nYPos )

def SelectItem(self, pItem) -> "VOID":
    pItem.SetPosition( ICONPOPUP_MENU_START_X + ICONPOPUP_MARGIN_X, ICONPOPUP_MENU_START_Y + ICONPOPUP_MARGIN_Y + ( ICONPOPUP_ITEM_HEIGHT + ICONPOPUP_SPACE ) * m_nSeletecItemCount )
    pItem.Show( True )

    m_nSeletecItemCount += 1

def SetColor(self, pItem, dwColorUp, dwColorDown, dwColorFoc, dwColorDis) -> "VOID":
    pItem.SetColor( dwColorUp, dwColorDown, dwColorFoc, dwColorDis )

def ResetItem(self, arg1) -> None:
    for i in range(0, NUM_PMW):
        m_apMenu[i].Show( False )

    m_nSeletecItemCount = 0

def GetPopupMenuName(self, num) -> "WCHAR":
    match num:
        case PMW_USE:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_USE")
        case PMW_OPEN:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_OPEN")
        case PMW_EQUIP:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_EQUIP")
        case PMW_CANCEL_EQUIP:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_CANCEL_EQUIP")
        case PMW_VIEW:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_VIEW")
        case PMW_PICKUP:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PICKUP")
        case PMW_STOP_USE:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_STOP_USE")
        case PMW_PULLOUT:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PULLOUT")
        case PMW_SELL:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_SELL")
        case PMW_DIVIDE:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_DIVIDE")
        case PMW_CLEAR:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_CLEAR")
        case PMW_DELETE:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_DELETE")
        case PMW_PARTY_CREATE:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_CREATE")
        case PMW_PARTY_INVITE:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_INVITE")
        case PMW_PARTY_LEADER_CHANGE:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_LEADER_CHANGE")
        case PMW_PARTY_KICK_OUT:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_KICK_OUT")
        case PMW_PARTY_LEAVE:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_LEAVE")
        case PMW_PVP_REQUEST_FIGHT:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PVP_REQUEST_FIGHT")
        case PMW_USER_TRADE:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_USER_TRADE")
        case PMW_GUILD_INVITE:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_GUILD_INVITE")
        case PMW_GUILD_CHANGE_MASTER:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_GUILD_CHANGE_MASTER")
        case PMW_GUILD_APPOINT_SECOND_MASTER:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_GUILD_APPOINT_SECOND_MASTER")
        case PMW_GUILD_DISAPPOINT_SECOND_MASTER:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_GUILD_DISAPPOINT_SECOND_MASTER")
        case PMW_GUILD_KICK_OUT:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_GUILD_KICK_OUT")
        case PMW_GUILD_POST:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_GUILD_POST")
        case PMW_FRIEND_ADD:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_FRIEND_ADD")
        case PMW_FOLLOW:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_FOLLOW")
        case PMW_SEND_WHISPER:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_SEND_WHISPER")
        case PMW_CANCEL:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_CANCEL")
        case PMW_SET_SHARETARGET_1:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_SET_SHARETARGET_1")
        case PMW_SET_SHARETARGET_2:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_SET_SHARETARGET_2")
        case PMW_SET_SHARETARGET_3:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_SET_SHARETARGET_3")
        case PMW_SET_SHARETARGET_4:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_SET_SHARETARGET_4")
        case PMW_SET_SHARETARGET_5:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_SET_SHARETARGET_5")
        case PMW_UNSET_SHARETARGET_1:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_UNSET_SHARETARGET_1")
        case PMW_UNSET_SHARETARGET_2:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_UNSET_SHARETARGET_2")
        case PMW_UNSET_SHARETARGET_3:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_UNSET_SHARETARGET_3")
        case PMW_UNSET_SHARETARGET_4:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_UNSET_SHARETARGET_4")
        case PMW_UNSET_SHARETARGET_5:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_UNSET_SHARETARGET_5")
        case PMW_PARTY_MENU_SWITCH_MEMBER:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_MENU_SWITCH_MEMBER")
        case PMW_PARTY_MENU_SWITCH_MEMBER_BUFF:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_MENU_SWITCH_MEMBER_BUFF")
        case PMW_PARTY_DUNGEON_INIT:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_DUNGEON_INIT")
        case PMW_PARTY_DUNGEON_NORMAL:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_DUNGEON_NORMAL")
        case PMW_PARTY_DUNGEON_HARD:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_DUNGEON_HARD")
        case PMW_PARTY_DUNGEON_LEGENDARY:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_DUNGEON_LEGENDARY")
        case PMW_PARTY_DIVIDE_PICKUP_PERSON:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_DIVIDE_PICKUP_PERSON")
        case PMW_PARTY_DIVIDE_EQUAL:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_DIVIDE_EQUAL")
        case PMW_PARTY_DIVIDE_ORDER:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_DIVIDE_ORDER")
        case PMW_PARTY_GRADE_ITEM:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_GRADE_ITEM")
        case PMW_PARTY_LOOTING_BY_DICE:
            return GetDisplayStringManager().GetString("DST_PARTYGUI_ITEM_LOOTING_BY_DICE")
        case PMW_PARTY_LOOTING_BY_DICE_BY_EQUIPPED:
            return GetDisplayStringManager().GetString("DST_PARTYGUI_ITEM_LOOTING_BY_DICE_BY_EQUIPPED")
        case PMW_PARTY_GRADE_NORMAL:
            return GetDisplayStringManager().GetString("DST_ITEM_GRADE_NORMAL")
        case PMW_PARTY_GRADE_SUPERIOR:
            return GetDisplayStringManager().GetString("DST_ITEM_GRADE_SUPERIOR")
        case PMW_PARTY_GRADE_EXCELLENT:
            return GetDisplayStringManager().GetString("DST_ITEM_GRADE_EXCELLENT")
        case PMW_PARTY_GRADE_RARE:
            return GetDisplayStringManager().GetString("DST_ITEM_GRADE_RARE")
        case PMW_PARTY_GRADE_LEGENDARY:
            return GetDisplayStringManager().GetString("DST_ITEM_GRADE_LEGENDARY")
        case PMW_PARTY_USE_INVEN:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_PARTY_USE_INVEN")
        case PMW_USER_BLOCK:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_USER_BLOCK")
        case PMW_ITEM_SORT:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_ITEM_SORT")
        case PMW_HELP:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_HELP")
        case PMW_SCOUTER_CHECK_MENU_EQUIPMENT:
            return GetDisplayStringManager().GetString("DST_SCOUTER_CHECK_MENU_EQUIPMENT")
        case PMW_WAGU_ITEM_BUNCH:
            Buff = [None] * 256  # was WCHAR[256]
            swprintf_s(Buff, 256, GetDisplayStringManager().GetString("DST_WAGU_ITEM_BUNCH"), 5)
            return Buff
        case PMW_WAGU_ITEM_BUNCH2:
            Buff = [None] * 256  # was WCHAR[256]
            swprintf_s(Buff, 256, GetDisplayStringManager().GetString("DST_WAGU_ITEM_BUNCH"), 10)
            return Buff

        case _:
            break


    DBO_ASSERT(True, "Not defined popup menu string : " << num)

    return L""

def GetPopupMenuTooltip(self, num) -> "WCHAR":
    match num:
        case PMW_ITEM_SORT:
            return GetDisplayStringManager().GetString("DST_POPUPMENU_ITEM_SORT_TOOLTIP")

        case _:
            break


    return L""

def CalcRect(self, nXPos, nYPos) -> "VOID":
    nScreenWidth = m_pThis.GetGuiManager().GetWidth()
    nScreenHeight = m_pThis.GetGuiManager().GetHeight()

    nWidth = ICONPOPUP_ITEM_WIDTH + 2 * ICONPOPUP_MARGIN_X
    nHeight = ICONPOPUP_ITEM_HEIGHT * m_nSeletecItemCount + ICONPOPUP_SPACE * ( m_nSeletecItemCount - 1 ) + 2 * ICONPOPUP_MARGIN_Y

    # 기본위치는 Right Bottom
    nX = nXPos + NTL_ITEM_ICON_SIZE + ICONPOPUP_POINT_MARGIN_X
    nY = nYPos + NTL_ITEM_ICON_SIZE + ICONPOPUP_POINT_MARGIN_Y

    if nX + nWidth > nScreenWidth:
        nX = nXPos - nWidth - ICONPOPUP_POINT_MARGIN_X
    if nY + nHeight > nScreenHeight:
        nY = nYPos - nHeight - ICONPOPUP_POINT_MARGIN_Y

    SetPosition( CRectangle( nX, nY, nX + nWidth, nY + nHeight ) )

def OnCaptureMouseDown(self, key) -> "VOID":
    CaptureMouseDown( key )

def OnCaptureKeyUp(self, pComponent, pInputDevice, key) -> "VOID":
    if IsShow():
        if key.m_dwVKey == VK_ESCAPE:
            Show( False )

            Logic_PlayGUISound(GSD_SYSTEM_BUTTON_CANCEL)

#//////////////////////////////////////////////////////////////////////////////

def __init__(self, arg1):
    Init()

def __init__(self, szName):
    super().__init__()  # was a C++ initializer list: CPopupGui( szName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    memset( m_apButton, 0, len( m_apButton ) )
    m_pStaticBox = None
    m_uiValue = 0
    m_uiMaxValue = 0
    m_bAllowNull = False

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CPopupMenuGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\CalcPopup.srf", "gui\\CalcPopup.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    m_pThis.SetPriority( dDIALOGPRIORITY_CALC_POPUP )  # 계산기 우선 순위 추가

    m_apButton[0] = (gui.CButton*)GetComponent( "btn0" )
    m_apButton[1] = (gui.CButton*)GetComponent( "btn1" )
    m_apButton[2] = (gui.CButton*)GetComponent( "btn2" )
    m_apButton[3] = (gui.CButton*)GetComponent( "btn3" )
    m_apButton[4] = (gui.CButton*)GetComponent( "btn4" )
    m_apButton[5] = (gui.CButton*)GetComponent( "btn5" )
    m_apButton[6] = (gui.CButton*)GetComponent( "btn6" )
    m_apButton[7] = (gui.CButton*)GetComponent( "btn7" )
    m_apButton[8] = (gui.CButton*)GetComponent( "btn8" )
    m_apButton[9] = (gui.CButton*)GetComponent( "btn9" )
    m_apButton[BUTTON_CLEAR] = (gui.CButton*)GetComponent( "btnClear" )
    m_apButton[BUTTON_OK] = (gui.CButton*)GetComponent( "btnOk" )
    m_pStaticBox = (gui.CStaticBox*)GetComponent( "stbPanel" )

    for i in range(0, 10):
        m_slotButton[i] = m_apButton[i].SigClicked().Connect( self, CCalcPopupGui.OnButtonClick )

    m_slotButton[BUTTON_CLEAR] = m_apButton[BUTTON_CLEAR].SigClicked().Connect( self, CCalcPopupGui.OnButtonClearClick )
    m_slotButton[BUTTON_OK] = m_apButton[BUTTON_OK].SigClicked().Connect( self, CCalcPopupGui.OnButtonOkClick )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CCalcPopupGui.OnCaptureMouseDown )
    m_slotCaptureKeyDown = GetNtlGuiManager().GetGuiManager().SigCaptureKeyDown().Connect( self, CCalcPopupGui.OnCaptureKeyDown )
    m_slotCaptureKeyUp = GetNtlGuiManager().GetGuiManager().SigCaptureKeyUp().Connect( self, CCalcPopupGui.OnCaptureKeyUp )

    Show( False )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Show(self, bShow) -> "VOID":
    CNtlPLGui.Show( bShow )

    if bShow:
        GetDboGlobal().GetGameData().bChatMode = True
        GetInputActionMap().Reset()
        GetInputActionMap().SetActive(False)
        GetIconMoveManager().IconMoveEnd()

        for i in range(0, NUM_BUTTON):
            m_apButton[i].SetDown( False )
    else:
        GetDboGlobal().GetGameData().bChatMode = False
        GetInputActionMap().SetActive(True)

def ShowEvent(self, msg) -> "VOID":
    pData = SDboEventCalcPopupShow( msg.pData )

    m_uiValue = 0
    m_uiMaxValue = pData.uiMaxValue
    m_hSerial = pData.uiSerial
    m_ePlace = pData.nSrcPlace
    m_bAllowNull = pData.bAllowNull

    RaiseTop()

    nScreenWidth = m_pThis.GetGuiManager().GetWidth()
    nScreenHeight = m_pThis.GetGuiManager().GetHeight()
    rtBox = m_pThis.GetClientRect()

    # 기본위치는 Right Bottom
    nX = pData.nXPos + ICONPOPUP_MARGIN_X
    nY = pData.nYPos + ICONPOPUP_MARGIN_Y
    nWidth = rtBox.GetWidth()
    nHeight = rtBox.GetHeight()

    if nX + nWidth > nScreenWidth:
        nX = pData.nXPos - nWidth - ICONPOPUP_MARGIN_X
    if nY + nHeight > nScreenHeight:
        nY = pData.nYPos - nHeight - ICONPOPUP_MARGIN_Y

    SetPosition( nX, nY )

    m_pStaticBox.SetText( m_uiValue )

def OnButtonClick(self, pComponent) -> "VOID":
    # RwUInt32 범위를 넘기는 것을 방지하기 위해
    ui64Temp = m_uiValue

    ui64Temp *= 10

    if pComponent == m_apButton[1]:
        ui64Temp += 1
    elif pComponent == m_apButton[2]:
        ui64Temp += 2
    elif pComponent == m_apButton[3]:
        ui64Temp += 3
    elif pComponent == m_apButton[4]:
        ui64Temp += 4
    elif pComponent == m_apButton[5]:
        ui64Temp += 5
    elif pComponent == m_apButton[6]:
        ui64Temp += 6
    elif pComponent == m_apButton[7]:
        ui64Temp += 7
    elif pComponent == m_apButton[8]:
        ui64Temp += 8
    elif pComponent == m_apButton[9]:
        ui64Temp += 9


    if ui64Temp >= 0xffffffff or ui64Temp > m_uiMaxValue:
        m_uiValue = m_uiMaxValue
    else:
        m_uiValue = ui64Temp


    m_pStaticBox.SetText(Logic_FormatZeni(m_uiValue))

def OnCaptureKeyDown(self, pComponent, pInputDevice, key) -> "VOID":
    if IsShow():
        if key.m_dwVKey >= '0' and key.m_dwVKey <= '9':
            m_apButton[key.m_dwVKey-'0'].SetDown()
        elif key.m_dwVKey >= VK_NUMPAD0 and key.m_dwVKey <= VK_NUMPAD9:
            m_apButton[key.m_dwVKey-VK_NUMPAD0].SetDown()
        elif key.m_dwVKey == VK_RETURN:
            m_apButton[BUTTON_OK].SetDown()
        elif key.m_dwVKey == VK_ESCAPE or key.m_dwVKey == VK_DELETE:
            m_apButton[BUTTON_CLEAR].SetDown()

def OnCaptureKeyUp(self, pComponent, pInputDevice, key) -> "VOID":
    if IsShow():
        if key.m_dwVKey >= '0' and key.m_dwVKey <= '9':
            Logic_PlayGUISound(GSD_SYSTEM_BUTTON_CLICK)

            m_apButton[key.m_dwVKey-'0'].SetDown( False )

            OnButtonClick( m_apButton[key.m_dwVKey-'0'] )
        elif key.m_dwVKey >= VK_NUMPAD0 and key.m_dwVKey <= VK_NUMPAD9:
            Logic_PlayGUISound(GSD_SYSTEM_BUTTON_CLICK)

            m_apButton[key.m_dwVKey-VK_NUMPAD0].SetDown( False )

            OnButtonClick( m_apButton[key.m_dwVKey-VK_NUMPAD0] )
        elif key.m_dwVKey == VK_RETURN:
            OnButtonOkClick( None )
            m_apButton[BUTTON_OK].SetDown( False )
        elif key.m_dwVKey == VK_DELETE:
            OnButtonClearClick( None )
            m_apButton[BUTTON_CLEAR].SetDown( False )
        elif key.m_dwVKey == VK_ESCAPE:
            Logic_PlayGUISound(GSD_SYSTEM_BUTTON_CANCEL)

            Show( False )

def OnButtonClearClick(self, pComponent) -> "VOID":
    m_uiValue = 0

    m_pStaticBox.SetText( m_uiValue )

def OnButtonOkClick(self, pComponent) -> "VOID":
    Show( False )

    if m_uiValue == 0 and m_bAllowNull == False:
        return

    # Message Event Send
    CDboEventGenerator.CalcPopupResult( m_hSerial, m_ePlace, m_uiValue )

def OnCaptureMouseDown(self, key) -> "VOID":
    CaptureMouseDown( key )
