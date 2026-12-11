# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/BagGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/BagGui.cpp` (3719 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)

# shared
from NtlItem import *  # noqa: F403 (it is fine)

# core
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSlLogic import *  # noqa: F403 (it is fine)
from NtlWorldConceptTrade import *  # noqa: F403 (it is fine)

# Table
from ItemTable import *  # noqa: F403 (it is fine)

# DBO
from DboGlobal import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from PopupManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from SideDialogManager import *  # noqa: F403 (it is fine)
from MascotSkillReMake import *  # noqa: F403 (it is fine)
from MascotFusion import *  # noqa: F403 (it is fine)
from MascotGui import *  # noqa: F403 (it is fine)
from ItemBindSealingGui import *  # noqa: F403 (it is fine)

# Self
from BagGui import *  # noqa: F403 (it is fine)

dFLASH_BOOM_EFFECT = "Tenkaichi_Boom.swf"
dFLASH_BOOM_WIDTH = 64
dFLASH_BOOM_MAX_TIME = 5.0 // a boom effect that never reports its end stops blocking its slot after self
dFLASH_BOOM_HEIGHT = 64
BAG_CALC_OFFSET_X = 104


#//////////////////////////////////////////////////////////////////////////////
# BagBaseGui

def __init__(self, arg1):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    m_hBagSerial = INVALID_SERIAL_ID
    m_ppstbStackNum = None
    m_pCloseButton = None

    m_cBagPos = -1

    m_prtSlots = None
    m_psurIcons = None
    m_psurFritzSlot = None
    m_psurDisableSlot = None
    m_nNumSlot = 0
    m_nLSelectedSlotIdx = -1
    m_nRSelectedSlotIdx = -1
    m_nMouseOnIndex = -1
    m_nPushDownIndex = -1
    m_nCapsuleLockSlotIdx = -1

    m_nShowPickedUp = -1

    m_pCoolTimeEffect = None

    # Gamble
    m_ppGambleBoomEffect = None
    m_pbIsGambleEffect = None
    m_pfGambleEffectTime = None

    m_pPBox = None

    m_bCEnable = True

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CBagBaseGui::Create" )

    m_surFocusSlot.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )
    m_surPickedUp.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )
    m_surFocusSlot.Show( False )

    if m_nNumSlot <= 0:
        NTL_RETURN( False )

    m_prtSlots = NTL_NEW CRectangle[m_nNumSlot]
    m_psurIcons= NTL_NEW CSurfaceGui[m_nNumSlot]
    m_ppstbStackNum = NTL_NEW gui.CStaticBox*[m_nNumSlot]
    m_psurDisableSlot = NTL_NEW CSurfaceGui[m_nNumSlot]
    m_psurFritzSlot = NTL_NEW CSurfaceGui[m_nNumSlot]
    m_pCoolTimeEffect = NTL_NEW gui.CRadarEffect[m_nNumSlot]

    # Gamble Effect
    m_ppGambleBoomEffect = NTL_NEW gui.CFlash*[m_nNumSlot]  #/< 겜블 붐 효과
    m_pSlotBoomEffectEnd = NTL_NEW gui.CSlot[m_nNumSlot]
    m_pbIsGambleEffect = NTL_NEW RwBool[m_nNumSlot]
    m_pfGambleEffectTime = NTL_NEW RwReal[m_nNumSlot]
    for i in range(0, m_nNumSlot):
        m_ppGambleBoomEffect[i] = NTL_NEW gui.CFlash(m_pThis, GetNtlGuiManager().GetSurfaceManager() )
        m_ppGambleBoomEffect[i].SetSize( dFLASH_BOOM_WIDTH, dFLASH_BOOM_HEIGHT )
        m_ppGambleBoomEffect[i].SetResizeType(gui.CFlash.EXACTFIT)
        m_ppGambleBoomEffect[i].Enable( False )
        m_ppGambleBoomEffect[i].Show( False )

        # Link
        m_pSlotBoomEffectEnd[i] = m_ppGambleBoomEffect[i].SigMovieEnd().Connect( self, CBagBaseGui.OnMovieEnd )

        # 플레이 안되고 있다고 초기화
        m_pbIsGambleEffect[i] = False
        m_pfGambleEffectTime[i] = 0.0

    # Item Identify Particle
    m_pPBox = NTL_NEW gui.CParticleBox( m_pThis, GetNtlGuiManager().GetSurfaceManager() )
    # Test
    m_pPBox.Load( "ItemEffect" )

    surDisable = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotDisableEffect" )

    for i in range(0, m_nNumSlot):
        m_ppstbStackNum[i] = None
        m_psurDisableSlot[i].SetSurface( surDisable )
        m_psurDisableSlot[i].Show( False )
        m_psurIcons[i].Show( False )
        m_psurFritzSlot[i].Show( False )

    m_pstbTitle = (gui.CStaticBox*)GetComponent( "stbTitle" )

    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CBagBaseGui.OnCaptureMouseDown )

    LinkMsg( g_EventCalcPopupResult, 0 )
    LinkMsg( g_EventIconPopupResult, 0 )
    LinkMsg( g_EventPickedUpHide, 0 )
    LinkMsg( g_EventDialog, 0 )
    LinkMsg( g_EventSobCooling, 0 )
    LinkMsg( g_EventEnableItemIcon, 0 )
    LinkMsg( g_EventCapsuleLockItem, 0 )
    LinkMsg( g_EventGambleUseEffect, 0 )
    LinkMsg( g_EventGameServerChangeOut )
    LinkMsg( g_EventItemIdentifyEffect, 0 )
    LinkMsg( g_EventResize, 0 )

    # Update 연결
    GetNtlGuiManager().AddUpdateFunc( self )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "CBagBaseGui::Destroy" )

    ClearInventory()

    GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg( g_EventCalcPopupResult )
    UnLinkMsg( g_EventIconPopupResult )
    UnLinkMsg( g_EventPickedUpHide )
    UnLinkMsg( g_EventDialog )
    UnLinkMsg( g_EventSobCooling )
    UnLinkMsg( g_EventEnableItemIcon )
    UnLinkMsg( g_EventCapsuleLockItem )
    UnLinkMsg( g_EventGambleUseEffect )
    UnLinkMsg( g_EventGameServerChangeOut )
    UnLinkMsg( g_EventItemIdentifyEffect )
    UnLinkMsg( g_EventResize )

    NTL_ARRAY_DELETE( m_prtSlots )
    NTL_ARRAY_DELETE( m_psurIcons )
    NTL_ARRAY_DELETE( m_psurDisableSlot )
    NTL_ARRAY_DELETE( m_pCoolTimeEffect )
    NTL_ARRAY_DELETE( m_psurFritzSlot )

    # Gamble
    if m_ppGambleBoomEffect:
        for i in range(0, m_nNumSlot):
            NTL_DELETE( m_ppGambleBoomEffect[i] )

        NTL_ARRAY_DELETE( m_ppGambleBoomEffect )

    NTL_ARRAY_DELETE( m_pSlotBoomEffectEnd )
    NTL_ARRAY_DELETE( m_pbIsGambleEffect )
    NTL_ARRAY_DELETE( m_pfGambleEffectTime )

    if m_ppstbStackNum:
        for i in range(0, m_nNumSlot):
            DestroyStackNumber( i )
        NTL_ARRAY_DELETE( m_ppstbStackNum )

    NTL_DELETE( m_pPBox )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )
    if not pBag:
        return

    m_pPBox.Update( fElapsed )

    for i in range(0, m_nNumSlot):
        if m_pCoolTimeEffect[i].IsWork():
            fCurrentTime: "RwReal" = None
            pItem = pBag.GetChildItem( i )

            fCurrentTime = pItem.GetIcon().GetCoolingTime()

            m_pCoolTimeEffect[i].Update( fCurrentTime )

        # Flash가 연출중이라면 Update를 시켜준다.
        if m_ppGambleBoomEffect[i].IsPlayMovie():
            m_ppGambleBoomEffect[i].Update( fElapsed )

        # the slot ignores input while its effect plays, never leave it blocked if the end is missed
        if m_pbIsGambleEffect[i]:
            m_pfGambleEffectTime[i] += fElapsed

            if not m_ppGambleBoomEffect[i].IsPlayMovie() or m_pfGambleEffectTime[i] >= dFLASH_BOOM_MAX_TIME:
                EndBoomEffect( i )

def SetBagSerial(self, hSerial) -> "VOID":
    m_hBagSerial = hSerial
    SetBagName()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventSobInfoUpdate:
        pUpdate = SNtlEventSobInfoUpdate( msg.pData )

        if pUpdate.hSerialId != GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            return

        if pUpdate.uiUpdateType & EVENT_AIUT_ITEM:
            UpdateData()
    elif msg.Id == g_EventCalcPopupResult:
        pData = SDboEventCalcPopupResult( msg.pData )

        if pData.nSrcPlace == PLACE_BAG:
            if pData.uiValue == 0:
                return

            pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pData.uiSerial ) )
            if pItem:
                if pItem.GetParentItemSerial() != m_hBagSerial:
                    return

                pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
                if GetIconMoveManager().IconMovePickUp( pItem.GetSerialID(), PLACE_BAG, pItem.GetItemSlotIdx(), pData.uiValue, pItem.GetIcon().GetImage() ):
                    ShowPickedUp( True, pItem.GetItemSlotIdx() )
    elif msg.Id == g_EventItemIdentifyEffect:
        pData = SDboEventItemIdentifyEffect( msg.pData )

        if pData.bHandle:
            pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )

            # Handle 제어
            for i in range(0, m_nNumSlot):
                if pData.hItemHandle == pBag.GetChildSerial( i ):
                    m_pPBox.SetPosition( m_prtSlots[i].left + (m_prtSlots[i].GetWidth()/2), m_prtSlots[i].top + (m_prtSlots[i].GetHeight()/2))
                    m_pPBox.Play( False )

                    return
        else:
            # Place and Pos 제어
            byBagIdx = Logic_ConvertContainerTypeToBagIdx( pData.byPlace )

            pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
            hBag = pInventory.GetBagItem(byBagIdx)

            # not this bag
            if hBag != m_hBagSerial:
                return

            pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( hBag ) )

            hItem = pBag.GetChildSerial( pData.byPos )

            for i in range(0, m_nNumSlot):
                if hItem == pBag.GetChildSerial( i ):
                    # CRectangle rect = m_pThis->GetScreenRect();
                    # int nMoveX = m_prtSlots[i].top + rect.top;
                    # int nMoveY = m_prtSlots[i].left + rect.left;

                    m_pPBox.SetPosition( m_prtSlots[i].left + (m_prtSlots[i].GetWidth()/2), m_prtSlots[i].top + (m_prtSlots[i].GetHeight()/2))
                    m_pPBox.Play( False )

                    return
    #else if( msg.Id == g_EventIconPopupResult )
    #{
    #	SDboEventIconPopupResult* pData = reinterpret_cast<SDboEventIconPopupResult*>( msg.pData );
    #	if( pData->nSrcPlace != PLACE_BAG )
    #		return;
    #	CNtlSobItem* pItem = reinterpret_cast<CNtlSobItem*>( GetNtlSobManager()->GetSobObject( pData->uiSerial ) );
    #	if( pItem->GetParentItemSerial() != m_hBagSerial )
    #		return;

    #	if( pData->nWorkId == PMW_PICKUP )
    #	{
    #		if( IsEnableBagChildDragDrop( pData->nSrcSlotIdx ) )
    #		{
    #			CNtlSobItemAttr* pItemAttr = reinterpret_cast<CNtlSobItemAttr*>( pItem->GetSobAttr() );
    #			if( GetIconMoveManager()->IconMovePickUp( pData->uiSerial, PLACE_BAG, pData->nSrcSlotIdx, pItemAttr->GetStackNum(), pItem->GetIcon()->GetImage() ) )
    #				ShowPickedUp( TRUE, pData->nSrcSlotIdx );
    #		}
    #	}
    #	else if( pData->nWorkId == PMW_EQUIP )
    #	{
    #		Logic_ItemDirectEquipProc( pData->uiSerial, PLACE_BAG, (RwUInt8)pData->nSrcSlotIdx );
    #	}
    #	else if( pData->nWorkId == PMW_USE )
    #	{
    #		Logic_UseProc( pData->uiSerial );
    #	}
    #	else if( pData->nWorkId == PMW_VIEW )
    #	{
    #		// 미정

    #	}
    #	else if( pData->nWorkId == PMW_SELL )
    #	{
    #		CNtlSobItemAttr* pItemAttr = reinterpret_cast<CNtlSobItemAttr*>( pItem->GetSobAttr() );
    #		CDboEventGenerator::ShopEvent(TRM_REG_ITEM_BY_BAG, pData->uiSerial, 0, NULL,
    #										pData->nSrcPlace, pData->nSrcSlotIdx, pItemAttr->GetStackNum() );
    #	}
    #	else
    #	{
    #		NTL_ASSERTFAIL( "CBagBaseGui::HandleEvents : Invalid Popup Work id" );
    #	}
    #}
    elif msg.Id == g_EventPickedUpHide:
        nPlace = msg.pData
        if nPlace != PLACE_BAG:
            return

        ShowPickedUp( False )
    elif msg.Id == g_EventDialog:
        pData = SDboEventDialog( msg.pData )

        if pData.iType == DIALOGEVENT_BEGIN_TRADING_ITEM_IN_BAG or pData.iType == DIALOGEVENT_BEGIN_UPGRADE_ITEM_IN_BAG or pData.iType == DIALOGEVENT_BEGIN_ITEM_IN_OPTIONRECONSTRUCTION:
            if pData.iUserData != m_cBagPos:
                return

            CDboEventGenerator.EnableItemIcon( False, PLACE_BAG, pData.iUserData2, m_cBagPos )
        elif pData.iType == DIALOGEVENT_END_TRADING_ITEM_IN_BAG or pData.iType == DIALOGEVENT_END_UPGRADE_ITEM_IN_BAG or pData.iType == DIALOGEVENT_END_ITEM_IN_OPTIONRECONSTRUCTION:
            if pData.iUserData != m_cBagPos:
                return

            CDboEventGenerator.EnableItemIcon( True, PLACE_BAG, pData.iUserData2, m_cBagPos )
    elif msg.Id == g_EventSobCooling:
        pData = SNtlEventSobCooling( msg.pData )

        CoolingEffectProc( pData.hSerialId, pData.bStartOrEnd )
    elif msg.Id == g_EventEnableItemIcon:
        pData = SDboEventEnableItemIcon( msg.pData )

        if pData.ePlace != PLACE_BAG:
            return

        if pData.nPlaceIdx != m_cBagPos:
            return

        ShowDisableSlot( not pData.bEnable, pData.uiSlotIdx )
    elif msg.Id == g_EventCapsuleLockItem:
        # 현재 가방의 지정된 Slot에 캡슐 Lock을 걸고 유효한 아이템의 Serial로 가방이 아닌 공간에 있는 아이콘들을 제어한다.

        pData = SDboEventCapsuleLockItem( msg.pData )

        if pData.ePlace != PLACE_BAG:
            return

        if pData.bEnable:
            if pData.nPlaceIdx != m_cBagPos:
                return

            CapsuleLockSlot( True, pData.uiSlotidx )
        else:
            pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )

            CapsuleLockSlot( False, -1 )
    elif msg.Id == g_EventGambleUseEffect:
        pData = SDboEventGambleUseEffect(msg.pData)

        # Gamble Effect start
        BoomEffectProc( pData.hCreateSerial, pData.szEffectFile )
    elif msg.Id == g_EventGameServerChangeOut:
        ClearInventory()
    elif msg.Id == g_EventResize:
        Logic_LocateDialog_in_CleintRect(self)

def ClearInventory(self, arg1) -> "VOID":
    for i in range(0, m_nNumSlot):
        ClearInventorySlot( i )

def ClearInventorySlot(self, nSlotIdx) -> "VOID":
    NTL_ASSERT( nSlotIdx >= 0 and nSlotIdx < m_nNumSlot, "CBagBaseGui::ClearInventorySlot : Invalid SlotIndex" )

    m_psurIcons[nSlotIdx].Show( False )
    DestroyStackNumber( nSlotIdx )
    m_pCoolTimeEffect[nSlotIdx].EndProc()
    ShowDisableSlot( False, nSlotIdx )
    FritzEffect( FRITZ_NONE, nSlotIdx )

def GetChildSlotIdx(self, nX, nY) -> "RwInt32":
    for i in range(0, m_nNumSlot):
        if m_prtSlots[i].PtInRect( CPos( nX, nY ) ):
            return i

    return -1

def GetChildSlotRect(self, nSlotIdx) -> "CRectangle":
    if nSlotIdx < 0 or nSlotIdx >= m_nNumSlot:
        return CRectangle( 0, 0, 0, 0 )

    return m_prtSlots[nSlotIdx]

def IsEnableBagChildPickUp(self, nSlotIdx) -> "RwBool":
    # 1. Does the item exist ?
    # 2. Is it possible to move?
    # 3. Disabled.

    if nSlotIdx < 0:
        return False

    if not GetIconMoveManager().IsEnable():
        return False

    pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )
    pChildItem = pSobItem.GetChildItem( nSlotIdx )

    if not pChildItem:
        return False

    pChildIcon = pChildItem.GetIcon()
    if not pChildIcon.IsDragAndDropPossible():
        return False

    if IsDisableSlot( nSlotIdx ):
        return False

    return True

def IsEnableBagChildPutDown(self, nSlotIdx) -> "RwBool":
    if nSlotIdx < 0:
        return False

    if IsDisableSlot( nSlotIdx ):
        return False

    return True

#RwBool CBagBaseGui::IsEnableBagChildPopup( RwInt32 nSlotIdx )
#{
#	if( nSlotIdx < 0 )
#		return FALSE;
#
#	CNtlSobItem* pSobItem = reinterpret_cast<CNtlSobItem*>( GetNtlSobManager()->GetSobObject( m_hBagSerial ) );
#	CNtlSobItem* pChildItem = pSobItem->GetChildItem( nSlotIdx );
#
#	if( !pChildItem )
#		return FALSE;
#
#	if( m_psurDisable[nSlotIdx].IsShow() )
#		return FALSE;
#
#	return TRUE;
#}

def UpdateData(self, arg1) -> "VOID":
    pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )
    if not pBag:
        return

    for i in range(0, m_nNumSlot):
        pItem = pBag.GetChildItem( i )
        if pItem:
            m_psurIcons[i].SetTexture( (gui.CTexture*)pItem.GetIcon().GetImage() )
            m_psurIcons[i].Show( True )

            pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
            nStackNumber = pItemAttr.GetStackNum()
            if pItem.IsStackable() and nStackNumber > 0:
                if m_ppstbStackNum[i]:
                    m_ppstbStackNum[i].SetText( nStackNumber )
                else:
                    CreateStackNumber( i, nStackNumber )
            else:
                if m_ppstbStackNum[i]:
                    DestroyStackNumber( i )

            pIcon = CNtlSobIcon( pItem.GetIcon() )
            if pIcon.GetIconState() == CNtlSobIcon.ICON_STATE_COOLING:
                m_pCoolTimeEffect[i].StartProc( pIcon.GetMaxCoolingTime() )
            else:
                m_pCoolTimeEffect[i].EndProc()

            if pItemAttr.IsExpired() or pItemAttr.GetDur() == 0:
                FritzEffect( FRITZ_ABSOLUTE, i )
            elif pItemAttr.GetDur() / pItemAttr.GetMaxDur() <= ITEM_DURATION_WARNING:
                FritzEffect( FRITZ_HALF, i )
            else:
                FritzEffect( FRITZ_NONE, i )
        else:
            ClearInventorySlot( i )

    if m_nMouseOnIndex >= 0 and GetInfoWndManager().GetRequestGui() == DIALOG_CAPSULE_1 + GetBagPos():
        pItem = pBag.GetChildItem( m_nMouseOnIndex )
        if not pItem:
            GetInfoWndManager().ShowInfoWindow( False )
            return
        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
        rtScreen = m_pThis.GetScreenRect()
        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_ITEM, m_prtSlots[m_nMouseOnIndex].left + rtScreen.left, m_prtSlots[m_nMouseOnIndex].top + rtScreen.top, pItem, DIALOG_CAPSULE_1 + GetBagPos() )

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        if m_bCEnable:
            RaiseTop()
            Show( True )
            UpdateData()
            Logic_SendTutorialCondition(ETL_CONDITION_TYPE_CAPSULEKIT_OPEN)
            CDboEventGenerator.OpenBagGui()
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_CAPSULE_1 + GetBagPos():
            GetInfoWndManager().ShowInfoWindow( False )

        if GetPopupManager().IsVisiblePopupGui( PLACE_BAG ):
            GetPopupManager().AllPopupClose()

        if GetDialogManager().IsMode(DIALOGMODE_ITEM_DISASSEMBLE):
            GetDialogManager().OffMode()

        if GetDialogManager().IsMode(DIALOGMODE_ITEM_BEAD):
            GetDialogManager().OffMode()

        Show( False )
        Logic_SendTutorialCondition(ETL_CONDITION_TYPE_CAPSULEKIT_CLOSE)

    GetDialogManager().LocateBag( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )

    return 1

def SetBagEnable(self, bEnable) -> "VOID":
    m_bCEnable = bEnable

    if IsShow():
        GetDialogManager().CloseDialog( DIALOG_CAPSULE_1 + GetBagPos() )

def CreateStackNumber(self, nSlotIdx, nValue) -> "RwBool":
    NTL_FUNCTION( "CBagBaseGui::CreateStackNumber" )

    rect: "CRectangle" = None
    rect.SetRect( m_prtSlots[nSlotIdx].left, m_prtSlots[nSlotIdx].bottom - DBOGUI_STACKNUM_HEIGHT, m_prtSlots[nSlotIdx].left + DBOGUI_STACKNUM_WIDTH, m_prtSlots[nSlotIdx].bottom )
    m_ppstbStackNum[nSlotIdx] = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN )
    if not m_ppstbStackNum[nSlotIdx]:
        NTL_RETURN( False )

    m_ppstbStackNum[nSlotIdx].CreateFontStd( DBOGUI_STACKNUM_FONT, DBOGUI_STACKNUM_FONTHEIGHT, DBOGUI_STACKNUM_FONTATTR )
    m_ppstbStackNum[nSlotIdx].SetEffectMode( DBOGUI_STACKNUM_FONTEFFECTMODE )
    m_ppstbStackNum[nSlotIdx].SetText( nValue )
    m_ppstbStackNum[nSlotIdx].Enable( False )

    NTL_RETURN( True )

def DestroyStackNumber(self, nSlotIdx) -> "VOID":
    NTL_DELETE( m_ppstbStackNum[nSlotIdx] )

def ClickEffect(self, bPush, nSlotIdx=-1 */) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    if bPush:
        m_psurIcons[nSlotIdx].SetRect( rtScreen.left + m_prtSlots[nSlotIdx].left + ICONPUSH_SIZEDIFF, rtScreen.top + m_prtSlots[nSlotIdx].top + ICONPUSH_SIZEDIFF, rtScreen.left + m_prtSlots[nSlotIdx].right - ICONPUSH_SIZEDIFF, rtScreen.top + m_prtSlots[nSlotIdx].bottom - ICONPUSH_SIZEDIFF )
    elif m_nPushDownIndex >= 0:
        m_psurIcons[m_nPushDownIndex].SetRect( rtScreen.left + m_prtSlots[m_nPushDownIndex].left, rtScreen.top + m_prtSlots[m_nPushDownIndex].top, rtScreen.left + m_prtSlots[m_nPushDownIndex].right, rtScreen.top + m_prtSlots[m_nPushDownIndex].bottom )

    m_nPushDownIndex = nSlotIdx

def FritzEffect(self, eFritzState, nSlotIdx) -> "VOID":
    if nSlotIdx < 0 or nSlotIdx >= m_nNumSlot:
        return

    match eFritzState:
        case FRITZ_NONE:
            m_psurFritzSlot[nSlotIdx].Show( False )
        return
        case FRITZ_HALF:
            m_psurFritzSlot[nSlotIdx].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfHalfFritzSlotEffect" ) )
        break
        case FRITZ_ABSOLUTE:
            m_psurFritzSlot[nSlotIdx].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfFritzSlotEffect" ) )
        break

    rtScreen = m_pThis.GetScreenRect()

    m_psurFritzSlot[nSlotIdx].SetRect( rtScreen.left + m_prtSlots[nSlotIdx].left, rtScreen.top + m_prtSlots[nSlotIdx].top, rtScreen.left + m_prtSlots[nSlotIdx].right, rtScreen.top + m_prtSlots[nSlotIdx].bottom )

    m_psurFritzSlot[nSlotIdx].Show( True )

def ShowPickedUp(self, bShow, nSlotIdx=0 */) -> "VOID":
    if bShow:
        rtScreen = m_pThis.GetScreenRect()

        m_nShowPickedUp = nSlotIdx
        m_surPickedUp.SetPosition( m_prtSlots[nSlotIdx].left + rtScreen.left, m_prtSlots[nSlotIdx].top + rtScreen.top )
    else:
        m_nShowPickedUp = -1

def ShowDisableSlot(self, bShow, nSlotIdx) -> "VOID":
    m_psurDisableSlot[nSlotIdx].Show( bShow )

def CapsuleLockSlot(self, bLock, nSlotIdx) -> "VOID":
    if bLock:
        pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )

        hItem = pBag.GetChildSerial( nSlotIdx )
        if hItem == INVALID_SERIAL_ID:
            return

        CDboEventGenerator.CapsuleLockItemWithoutBag( True, hItem )

        m_nCapsuleLockSlotIdx = nSlotIdx
        m_psurDisableSlot[nSlotIdx].Show( True )
    else:
        if m_nCapsuleLockSlotIdx != -1:
            pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )

            hItem = pBag.GetChildSerial( m_nCapsuleLockSlotIdx )
            if hItem == INVALID_SERIAL_ID:
                return

            CDboEventGenerator.CapsuleLockItemWithoutBag( True, hItem )

            m_psurDisableSlot[m_nCapsuleLockSlotIdx].Show( False )
            m_nCapsuleLockSlotIdx = -1

            CDboEventGenerator.CapsuleLockItemWithoutBag( False, hItem )

def IsDisableSlot(self, nSlotIdx) -> "RwBool":
    if nSlotIdx < 0 or nSlotIdx >= m_nNumSlot:  # by daneos: changed && to ||
        return True

    return m_psurDisableSlot[nSlotIdx].IsShow() ? True : False

def CoolingEffectProc(self, hSerial, bStart) -> "VOID":
    pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )

    for i in range(0, m_nNumSlot):
        if hSerial == pBag.GetChildSerial( i ):
            if bStart:
                pItem = pBag.GetChildItem( i )
                pIcon = CNtlSobIcon( pItem.GetIcon() )
                m_pCoolTimeEffect[i].StartProc( pIcon.GetMaxCoolingTime() )
            else:
                m_pCoolTimeEffect[i].EndProc()

            return

def RightButtonProc(self, nSlotIdx) -> "VOID":
    pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )
    if not pBag:
        return

    pItem = pBag.GetChildItem( nSlotIdx )

    if GetIconMoveManager().IsActive():
        return

    if not pItem:
        return

    # a click during the capsule open effect finishes it, the item is already in the slot
    EndBoomEffect( nSlotIdx )

    hItemHandle = pItem.GetSerialID()
    pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
    bNeedToIdentifyItem = pItemAttr.IsNeedToIdentify()
    byRestrictState = pItemAttr.GetRestrictState()

    # Note: Unidentified items do not know the item table on the client
    pITEM_TBLDAT = pItemAttr.GetItemTbl()

    # Items that have expired are displayed with an extension message box.
    if pItemAttr.IsExpired() and pITEM_TBLDAT.bIsCanRenewal:
        pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

        data: "sMsgBoxData" = None
        data.sItemInfo.hSerial = hItemHandle
        data.sItemInfo.ePlace = PLACE_BAG
        data.sItemInfo.nPlaceIdx = pItem.GetParentItemSlotIdx()
        data.sItemInfo.nSlotIdx = pItem.GetItemSlotIdx()

        CDboEventGenerator.EnableItemIcon( False, data.sItemInfo.ePlace, data.sItemInfo.nSlotIdx, data.sItemInfo.nPlaceIdx )
        GetAlarmManager().FormattedAlarmMessage( "DST_COMMERCIAL_MB_USE_TERM_LIMETED_ITEM_MSG", False, data, pItemTextTable.GetText( pItemAttr.GetItemTbl().Name ).c_str() )
    # If the warehouse is open,
    elif GetDialogManager().IsOpenDialog(DIALOG_WAREHOUSEBAR):
        RwUInt8 byWarehouseIndex, bySlot_of_warehouse
        hWarehouse: "SERIAL_HANDLE" = None

        Logic_GetFirstEmptySlot_of_Warehouse(byWarehouseIndex, hWarehouse, bySlot_of_warehouse)

        if byWarehouseIndex != INVALID_BYTE:
            Logic_ItemMoveSubProcBagChildToWarehouse( hItemHandle, nSlotIdx, hWarehouse, bySlot_of_warehouse, pItemAttr.GetStackNum() )
        else:
            # Warehouse is full
            GetAlarmManager().AlarmMessage( "DST_WAREHOUSE_FULL" )
    # If the guild warehouse is open,
    elif GetDialogManager().IsOpenDialog(DIALOG_GUILD_WAREHOUSEBAR):
        RwUInt8 byGuildWarehouseIndex, bySlot_of_GuildWarehouse

        Logic_GetFirstEmptySlot_of_GuildWarehouse(byGuildWarehouseIndex, bySlot_of_GuildWarehouse)

        if bySlot_of_GuildWarehouse != INVALID_BYTE:
            Logic_ItemMoveSubProcBagChildToGuildWarehouse( hItemHandle, nSlotIdx, byGuildWarehouseIndex, bySlot_of_GuildWarehouse, pItemAttr.GetStackNum() )
        else:
            # 창고가 가득 찼습니다
            GetAlarmManager().AlarmMessage( "DST_WAREHOUSE_FULL" )
    elif GetDialogManager().IsOpenDialog(DIALOG_PRIVATESHOP):
        CDboEventGenerator.RegPrivateShopItem(PLACE_BAG, m_cBagPos, nSlotIdx)
    # If Mail window is open, go directly to Mail window
    elif GetDialogManager().IsOpenDialog(DIALOG_MAILSYSTEM):
        CDboEventGenerator.RegMailAttatchItem( pItem.GetSerialID(), PLACE_BAG, m_cBagPos, nSlotIdx )
    elif pITEM_TBLDAT and ITEM_TYPE_HOIPOIROCK == pITEM_TBLDAT.byItem_Type and GetDialogManager().IsOpenDialog( DIALOG_DOJO_UPGRADE ):
        CDboEventGenerator.DirectMoveIcon( hItemHandle, PLACE_BAG, PLACE_DOJO_UPRAGE, nSlotIdx, pItemAttr.GetStackNum() )
    # If the auction house is open
    elif GetDialogManager().IsOpenDialog(DIALOG_AUCTION_HOUSE):
        CDboEventGenerator.RegAuctionHouseItem(pItem.GetSerialID(), PLACE_BAG, m_cBagPos, nSlotIdx)
    # If you are in a trade, you can trade-cart ...
    elif GetDialogManager().IsOpenDialog(DIALOG_TRADECART):
        pTradeConcept = CNtlWorldConceptTrade(GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TRADE))
        NTL_ASSERT(pTradeConcept, "CBagBaseGui::RightButtonProc, Not exist trade concept")

        GetDboGlobal().GetGamePacketGenerator().SendTradeAddReq(pTradeConcept.GetOtherPCHandler(), hItemHandle, pItemAttr.GetStackNum())
    # Other unidentified items are not applicable.
    elif bNeedToIdentifyItem:
        return
    # If the store is open, unconditional store line
    elif GetDialogManager().IsOpenDialog(DIALOG_NPCSHOP):
        CDboEventGenerator.ShopEvent(TRM_REG_ITEM_BY_BAG, hItemHandle, 0, None, PLACE_BAG, nSlotIdx, pItemAttr.GetStackNum())
    elif GetDialogManager().IsOpenDialog(DIALOG_ITEM_EXCHANGE_SHOP):
        CDboEventGenerator.ShopEvent(TRM_REG_ITEM_BY_BAG, hItemHandle, 0, None, PLACE_BAG, nSlotIdx, pItemAttr.GetStackNum())
    elif pITEM_TBLDAT and ITEM_TYPE_DOGI == pITEM_TBLDAT.byItem_Type and GetDialogManager().IsOpenDialog( DIALOG_DOGI ):
        CDboEventGenerator.DirectMoveIcon( hItemHandle, PLACE_BAG, PLACE_DOGI, nSlotIdx, pItemAttr.GetStackNum() )
    elif pITEM_TBLDAT and byRestrictState == ITEM_RESTRICT_STATE_TYPE_SEAL:
        # open dialog
        data: "sMsgBoxData" = None
        data.sItemInfo.hSerial = hItemHandle
        data.sItemInfo.ePlace = PLACE_BAG
        data.sItemInfo.nPlaceIdx = Logic_ConvertBagIdxToContainerType(GetBagPos())
        data.sItemInfo.nSlotIdx = nSlotIdx

        GetAlarmManager().AlarmMessage("DST_SEALING_EXTRACT_CONFIRM_BOX", False, data)
    elif pITEM_TBLDAT and pITEM_TBLDAT.byItem_Type == ITEM_TYPE_BEAD:
        GetDialogManager().OffMode()
        GetDialogManager().OnMode(DIALOGMODE_ITEM_BEAD)
        GetDialogManager().SetClickedItem(pItem)

        CDboEventGenerator.EnableItemIcon(False, PLACE_BAG, pItem.GetItemSlotIdx(), pItem.GetParentItemSlotIdx())
    elif pITEM_TBLDAT and pITEM_TBLDAT.byItem_Type == ITEM_TYPE_SKILL_ONE_POINT_RESET:
        GetDialogManager().OffMode()
        GetDialogManager().OnMode(DIALOGMODE_RESET_ONE_SKILL)
        GetDialogManager().SetClickedItem(pItem)

        CDboEventGenerator.EnableItemIcon(False, PLACE_BAG, pItem.GetItemSlotIdx(), pItem.GetParentItemSlotIdx())

        if not GetDialogManager().IsOpenDialog(DIALOG_SKILL):
            GetDialogManager().OpenDialog(DIALOG_SKILL)
    # If the upgrade window is open, navigate accordingly
    elif GetDialogManager().IsOpenDialog( DIALOG_ITEMUPGRADE ):
        CDboEventGenerator.RegistItemUpgrade( pItem.GetSerialID(), PLACE_BAG, nSlotIdx )
    # If the upgrade window is open, navigate accordingly
    elif GetDialogManager().IsOpenDialog(DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE):
        CDboEventGenerator.RegisterItemChangeBattleAttribute(pItem.GetSerialID(), PLACE_BAG, nSlotIdx)
    elif GetDialogManager().IsOpenDialog(DIALOG_VEHICLE) and pITEM_TBLDAT and pITEM_TBLDAT.byItem_Type == ITEM_TYPE_FUEL:
        # Fuel registration of vehicle
        CNtlSLEventGenerator.SobVehicleEngine(Logic_GetAvatarHandle(), VEHICLE_ENGINE_ASK_REG_FROM_BAG, hItemHandle)
    # If the seal bind item is open
    elif GetDialogManager().IsOpenDialog(DIALOG_BIND_SEALING):
        CDboEventGenerator.RegBindSealingItem(pItem.GetSerialID(), PLACE_BAG, m_cBagPos, nSlotIdx)
    # If the CRAFTING is open
    elif GetDialogManager().IsOpenDialog(DIALOG_HOIPOIMIX_CRAFT):
        CDboEventGenerator.RegHoiPoiMixMaterialItem(pItem.GetSerialID(), PLACE_BAG, m_cBagPos, nSlotIdx)
    # If the ccbd board is open
    elif GetDialogManager().IsOpenDialog(DIALOG_CCBD_BOARD):
        CDboEventGenerator.RegCCBDCouponItem(pItem.GetSerialID(), PLACE_BAG, m_cBagPos, nSlotIdx)
    # If the item option reconstruction is open
    elif GetDialogManager().IsOpenDialog(DIALOG_ITEM_OPTIONRESTRUCTURE) or (pITEM_TBLDAT and pITEM_TBLDAT.byItem_Type == ITEM_TYPE_CHANGE_OPTION_KIT):
        CDboEventGenerator.RegOptionReconstructItem(pItem.GetSerialID(), PLACE_BAG, m_cBagPos, nSlotIdx)
    # quick teleport gui
    elif GetDialogManager().IsOpenDialog(DIALOG_QUICK_TELEPORT) == False and (pITEM_TBLDAT and pITEM_TBLDAT.byItem_Type == ITEM_TYPE_QUICK_TELEPORT):
        CDboEventGenerator.EventOpenQuickTeleport(pItem.GetSerialID(), PLACE_BAG, m_cBagPos, nSlotIdx)
    # tw: a mascot seal kit opens the sealing window in mascot mode, the mascot is picked in the mascot window
    elif pITEM_TBLDAT and pITEM_TBLDAT.byItem_Type == ITEM_TYPE_EVENT_SEAL:
        pSealing = CItemBindSealingGui( GetDialogManager().GetDialog( DIALOG_BIND_SEALING ) )
        if pSealing:
            pSealing.OpenMascotSeal( hItemHandle )
    # tw: a sealed mascot asks to be released back into the mascot list
    elif pITEM_TBLDAT and pITEM_TBLDAT.byItem_Type == ITEM_TYPE_MASCOT_SEAL:
        RwUInt8 byPlace, byPos
        if Logic_GetItemContainerPosFromHandle( hItemHandle, byPlace, byPos ):
            sData: "sMsgBoxData" = None
            sData.uiParam = MASCOT_SEAL_CLEAR_FLAG | ( RwUInt64( byPlace ) << 8 ) | ( RwUInt64( byPos ) << 16 )
            GetAlarmManager().FormattedAlarmMessage( "DST_MASCOTEX_MASCOTSEAL_CONFIRM_BOX", False, sData )
    # mascot skill change item goes straight into the skill change window (after the trade, shop and storage windows, which take the item first)
    elif pITEM_TBLDAT and pITEM_TBLDAT.byItem_Type == ITEM_TYPE_EVENT_MASCOT_CHANGE_SKILL:
        pReMake = CMascotSkillReMake( GetDialogManager().GetDialog( DIALOG_MASCOT_SKILL_REMAKE ) )
        if pReMake:
            pReMake.OpenWithItem( hItemHandle )
    # mascot fusion item goes straight into the fusion window
    elif pITEM_TBLDAT and pITEM_TBLDAT.byItem_Type == ITEM_TYPE_EVENT_MASCOT_LEVELUP and GetDialogManager().IsOpenDialog( DIALOG_MASCOT_FUSION ):
        pFusion = CMascotFusion( GetDialogManager().GetDialog( DIALOG_MASCOT_FUSION ) )
        if pFusion:
            pFusion.SetItem( hItemHandle )
    # If the item is attached, the bag item is placed in the bag slot, and the item attached to the scout is attached to the scout.
    elif pItemAttr.IsEquipItem() or pItemAttr.IsBagItem():
        Logic_ItemDirectEquipProc(hItemHandle, PLACE_BAG, nSlotIdx)
    # Available items are used
    elif pItem.IsUsePossible():
        # If it is ITEM_TYPE_CAPSULE among the available items, it locks.
        # Unlock ItemUseRes among Locked Items, and release Lock if it fails.
        # If the lock is released, create it according to the situation in each contents.
        # This lock does not synchronize between client and server.
        #
        # HOIPOIMIX MACHINE = Object is destroyed
        # VEHICLE = Vechcle Gui If the object is terminated
        # by Kell (2009.2.9)
        Logic_UseProc( pItem.GetSerialID() )

def SetBagName(self, arg1) -> "VOID":
    pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )

    if pSobItem:
        pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )
        pItemTextTbl = API_GetTableContainer().GetTextAllTable().GetItemTbl()

        m_pstbTitle.SetText( pItemTextTbl.GetText( pSobItemAttr.GetItemTbl().Name ).c_str() )
    else:
        m_pstbTitle.SetText( GetDisplayStringManager().GetString( "DST_BAG_TITLE" ) )

#
# \brief 겜블 아이템 연출 시작
# \param hOldSerial	(RwUint32) 캡슐 아이템의 핸들
# \param hSerial	(RwUInt32) 캡슐에서 나온 아이템의 핸들
def BoomEffectProc(self, hCreateSerial, pcEffectFile) -> "VOID":
    pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )

    for i in range(0, m_nNumSlot):
        if hCreateSerial == pBag.GetChildSerial( i ):
            if m_ppGambleBoomEffect[i].Load( pcEffectFile ) == False:
                NTL_ASSERTFAIL( "CBagBaseGui::BoomEffectProc - not exist flash file" << pcEffectFile )
                return

            m_ppGambleBoomEffect[i].PlayMovie(True)
            m_ppGambleBoomEffect[i].RestartMovie()
            m_ppGambleBoomEffect[i].Show(True)
            m_pbIsGambleEffect[i] = True
            m_pfGambleEffectTime[i] = 0.0

            return

def OnMovieEnd(self, pComponent) -> "VOID":
    pFlash = gui.CFlash( pComponent )

    for i in range(0, m_nNumSlot):
        # the flash itself, the rectangle only as before when the signal carries another component
        if m_ppGambleBoomEffect[i] == pFlash or m_ppGambleBoomEffect[i].GetScreenRect() == pFlash.GetScreenRect():
            EndBoomEffect( i )
            return

    # 여기까지 알고리즘이 온다면 잘못된 정보의 플래쉬 객체가 있다는 뜻.
    NTL_ASSERTFAIL( "CBagBaseGui::OnMovieEnd - Invalid flash component" )

def EndBoomEffect(self, nSlotIdx) -> "VOID":
    if nSlotIdx < 0 or nSlotIdx >= m_nNumSlot or not m_pbIsGambleEffect[nSlotIdx]:
        return

    m_pbIsGambleEffect[nSlotIdx] = False
    m_pfGambleEffectTime[nSlotIdx] = 0.0

    # Item Create Effect
    pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )
    if pBag:
        CDboEventGenerator.ItemCreatedEffect( pBag.GetChildSerial( nSlotIdx ), GetBagPos(), nSlotIdx )

    # Flash Unload and Hide
    m_ppGambleBoomEffect[nSlotIdx].Show( False )
    m_ppGambleBoomEffect[nSlotIdx].Unload()

def MouseDown(self, key) -> "VOID":
    if GetIconMoveManager().IsActive():
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_CPASULE_KIT_WND_SLOTS_DROP_DOWN ):
            return
    else:
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_CPASULE_KIT_WND_SLOTS_PICK_UP ):
            return

    nClickIdx = GetChildSlotIdx( key.m_fX, key.m_fY )
    if nClickIdx >= 0 and not GetIconMoveManager().IsActive():
        ClickEffect( True, nClickIdx )

    if key.m_nID == UD_LEFT_BUTTON:
        # 1. Select Src or Dest.
        if not GetIconMoveManager().IsActive():
            # 2. Item validation.
            if IsEnableBagChildPickUp( nClickIdx ):
                m_nLSelectedSlotIdx = nClickIdx
        else:
            if IsEnableBagChildPutDown( nClickIdx ):
                m_nLSelectedSlotIdx = nClickIdx
    elif key.m_nID == UD_RIGHT_BUTTON:
        # 1. 아이콘 픽업상태인가 아닌가
        if not GetIconMoveManager().IsActive():
            if not IsDisableSlot( nClickIdx ):
                m_nRSelectedSlotIdx = nClickIdx
            #2. 아이템 유효성검사.
            #if( IsEnableBagChildPopup( nClickIdx ) )
            #{
            #	m_nRSelectedSlotIdx = nClickIdx;
            #}

    m_pThis.CaptureMouse()

    # 동시에 눌릴때 무효처리.
    if m_nLSelectedSlotIdx >= 0 and m_nRSelectedSlotIdx >= 0:
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        ClickEffect( False )
        m_pThis.ReleaseMouse()

def MouseUp(self, key) -> "VOID":
    # 1. Left버튼인가 Right버튼인가
    # 2. Src선택인가 Dest선택인가.

    nSlotIdx = GetChildSlotIdx( key.m_fX, key.m_fY )
    ClickEffect( False )

    m_pThis.ReleaseMouse()

    if nSlotIdx < 0 or not IsShow():
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        return

    # a click during the capsule open effect finishes it instead of being swallowed
    EndBoomEffect( nSlotIdx )

    if key.m_nID == UD_LEFT_BUTTON:
        if nSlotIdx == m_nLSelectedSlotIdx:
            if GetIconMoveManager().IsActive():
                GetIconMoveManager().IconMovePutDown( PLACE_BAG, m_hBagSerial, nSlotIdx )
            else:
                if GetDialogManager().IsMode( DIALOGMODE_ITEM_REPAIR ):
                    Logic_ItemRepairProc( Logic_ConvertBagIdxToContainerType( GetBagPos() ), nSlotIdx )
                elif GetDialogManager().IsMode( DIALOGMODE_ITEM_IDENTIFICATION ):
                    Logic_ItemIdentificationProc( GetBagPos(), nSlotIdx )
                elif GetDialogManager().IsMode( DIALOGMODE_NPCSHOP_ITEM_IDENTIFICATION ):
                    Logic_ItemIdentification_in_NPCShop_Proc( GetBagPos(), nSlotIdx)

                elif GetDialogManager().IsMode(DIALOGMODE_ITEM_DISASSEMBLE):
                    pBagItem = CNtlSobItem(GetNtlSobManager().GetSobObject(m_hBagSerial))
                    if pBagItem.GetChildItem(nSlotIdx):
                        Logic_ItemDisassembleProc(GetBagPos(), nSlotIdx)
                elif GetDialogManager().IsMode(DIALOGMODE_ITEM_BEAD):
                    Logic_ItemBeadProc(GetBagPos(), nSlotIdx)

                    GetDialogManager().OffMode()
                elif key.m_dwVKey & UD_MK_CONTROL:
                    rtScreen = m_pThis.GetScreenRect()
                    pBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )
                    pItem = pBagItem.GetChildItem( nSlotIdx )
                    if pItem:
                        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

                        if pItemAttr.GetStackNum() > 1:
                            CDboEventGenerator.CalcPopupShow( True, pItem.GetSerialID(), PLACE_BAG, rtScreen.left, rtScreen.top, pItemAttr.GetStackNum() )
                else:
                    pBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )
                    pItem = CNtlSobItem( pBagItem.GetChildItem( nSlotIdx ) )
                    if pItem:
                        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
                        if GetIconMoveManager().IconMovePickUp( pItem.GetSerialID(), PLACE_BAG, nSlotIdx, pItemAttr.GetStackNum(), pItem.GetIcon().GetImage() ):
                            ShowPickedUp( True, nSlotIdx )

        m_nLSelectedSlotIdx = -1
    elif key.m_nID == UD_RIGHT_BUTTON and key.m_dwVKey & UD_MK_SHIFT:
        if nSlotIdx == m_nRSelectedSlotIdx:
            Logic_ItemBeadDestroyProc(GetBagPos(), nSlotIdx)

        m_nRSelectedSlotIdx = -1
    elif key.m_nID == UD_RIGHT_BUTTON:
        if nSlotIdx == m_nRSelectedSlotIdx:
            RightButtonProc( nSlotIdx )
            #CRectangle rtScreen = m_pThis->GetScreenRect();
            #CNtlSobItem* pBagItem = reinterpret_cast<CNtlSobItem*>( GetNtlSobManager()->GetSobObject( m_hBagSerial ) );
            #SERIAL_HANDLE hSerial = pBagItem->GetChildSerial( nSlotIdx );
            #CDboEventGenerator::IconPopupShow( TRUE, hSerial, PLACE_BAG, nSlotIdx, m_prtSlots[nSlotIdx].left + rtScreen.left, m_prtSlots[nSlotIdx].top + rtScreen.top );

        m_nRSelectedSlotIdx = -1

def MouseOut(self, arg1) -> "VOID":
    m_surFocusSlot.Show( False )

    if m_nMouseOnIndex != -1:
        GetInfoWndManager().ShowInfoWindow( False )
        if m_nPushDownIndex >= 0:
            ClickEffect( False, m_nPushDownIndex )
        m_nMouseOnIndex = -1

def MouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    nMouseOnIdx = GetChildSlotIdx( nXPos, nYPos )

    if nMouseOnIdx >= 0:
        rtScreen = m_pThis.GetScreenRect()

        m_surFocusSlot.SetRect( m_prtSlots[nMouseOnIdx].left + rtScreen.left, m_prtSlots[nMouseOnIdx].top + rtScreen.top, m_prtSlots[nMouseOnIdx].right + rtScreen.left, m_prtSlots[nMouseOnIdx].bottom + rtScreen.top )
        m_surFocusSlot.Show( True )

        #
        if m_nMouseOnIndex != nMouseOnIdx:
            pBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial ) )
            pItem = pBagItem.GetChildItem( nMouseOnIdx )

            if pItem:
                GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_ITEM, m_prtSlots[nMouseOnIdx].left + rtScreen.left, m_prtSlots[nMouseOnIdx].top + rtScreen.top, pItem, DIALOG_CAPSULE_1 + GetBagPos() )

                m_nMouseOnIndex = nMouseOnIdx

            if nMouseOnIdx == m_nPushDownIndex:
                ClickEffect( True, nMouseOnIdx )
            elif m_nPushDownIndex >= 0:
                ClickEffect( False, m_nPushDownIndex )
    else:
        m_surFocusSlot.Show( False )

        if m_nMouseOnIndex != -1:
            GetInfoWndManager().ShowInfoWindow( False )
            if m_nPushDownIndex >= 0:
                ClickEffect( False, m_nPushDownIndex )
            m_nMouseOnIndex = -1

def Paint(self, arg1) -> "VOID":
    # Icon 출력
    for i in range(0, m_nNumSlot):
        m_psurIcons[i].Render()
        m_pCoolTimeEffect[i].Render()
        m_psurFritzSlot[i].Render()
        m_psurDisableSlot[i].Render()

    if m_nShowPickedUp >= 0:
        m_surPickedUp.Render()

    m_surFocusSlot.Render()

def Move(self, nX, nY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, m_nNumSlot):
        m_psurIcons[i].SetPosition( rtScreen.left + m_prtSlots[i].left, rtScreen.top + m_prtSlots[i].top )
        m_psurDisableSlot[i].SetPosition( rtScreen.left + m_prtSlots[i].left, rtScreen.top + m_prtSlots[i].top )
        m_psurFritzSlot[i].SetPosition( rtScreen.left + m_prtSlots[i].left, rtScreen.top + m_prtSlots[i].top )
        m_pCoolTimeEffect[i].SetPosition( rtScreen.left + m_prtSlots[i].left, rtScreen.top + m_prtSlots[i].top )
        m_ppGambleBoomEffect[i].SetPosition( m_prtSlots[i].left - ((m_ppGambleBoomEffect[i].GetWidth() - m_prtSlots[i].GetWidth())/2) , m_prtSlots[i].top - ((m_ppGambleBoomEffect[i].GetHeight() - m_prtSlots[i].GetHeight())/2) )

    if m_nShowPickedUp >= 0:
        m_surPickedUp.SetPosition( rtScreen.left + m_prtSlots[m_nShowPickedUp].left, rtScreen.top + m_prtSlots[m_nShowPickedUp].top )

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE( DIALOG_CAPSULE_1 + m_cBagPos, key.m_fX, key.m_fY )

def ExitButtonClick(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_CPASULE_KIT_WND_CLOSE_BTN ):
        return

    Logic_PlayGUISound(GSD_SYSTEM_WINDOW_CLOSE)

    GetDialogManager().SwitchDialog( m_cBagPos + DIALOG_CAPSULE_1 )

#//////////////////////////////////////////////////////////////////////////////
# BasicBagGui

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_pstbMoney( NULL )
    ,m_pMoneyIconTexture(None)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CBagBaseGui( pName )
    ,m_pstbMoney( None )
,m_pMoneyIconTexture(None)


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CBasicBagGui" )

    if not CNtlPLGui.Create( "", "gui\\BasicBag.srf", "gui\\BasicBag.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pCloseButton = (gui.CButton*)GetComponent( "btnBagExit" )
    m_pbtnPopupMenu = (gui.CButton*)GetComponent("btnPopupMenu")
    m_pstbMoney = (gui.CStaticBox*)GetComponent( "sttZenny" )
    m_pbtnZenny = (gui.CButton*)GetComponent( "btnZenny" )
    m_pbtnDiscard = (gui.CButton*)GetComponent( "btnDiscard" )
    m_ppnlZennyFocus = (gui.CPanel*)GetComponent( "pnlZennyFocus" )
    m_ppnlZennyFocus.Show( False )
    m_pstbMoney.Enable(False)

    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CBasicBagGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CBasicBagGui.OnMouseUp )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CBasicBagGui.OnMouseMove )
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect( self, CBasicBagGui.OnMouseOut )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CBasicBagGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CBasicBagGui.OnMove )
    m_slotClikedExit= m_pCloseButton.SigClicked().Connect( self, CBasicBagGui.OnExitButtonClick )
    m_slotClickZennyBtn = m_pbtnZenny.SigClicked().Connect( self, CBasicBagGui.OnClickZennyBtn )
    m_slotClickDiscardBtn = m_pbtnDiscard.SigClicked().Connect( self, CBasicBagGui.OnClickDiscardBtn )
    m_slotClickPopupMenuBtn = m_pbtnPopupMenu.SigClicked().Connect(self, CBasicBagGui.OnClickPopupMenuBtn)

    # 제니 아이콘
    m_pMoneyIconTexture = Logic_CreateTexture( MONEYICON_NAME )

    # ToolTIp
    m_pbtnZenny.SetToolTip( str( GetDisplayStringManager().GetString( "DST_ZENNY_BTN" ) ) )
    m_pbtnDiscard.SetToolTip( str( GetDisplayStringManager().GetString( "DST_DISCARD_BTN" ) ) )
    m_pbtnPopupMenu.SetToolTip(GetDisplayStringManager().GetString("DST_POPUPMENU_BUTTON_TOOLTIP"))

    m_nNumSlot = 16
    m_pstbMoney.SetText( 0 )
    if not CBagBaseGui.Create():
        NTL_RETURN( False )

    SetSlotRectHardCode()

    LinkMsg( g_EventIconMoveClick )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "CBasicBagGui::Destroy" )

    UnLinkMsg( g_EventIconMoveClick )

    # 가방에서 만들어진 제니 아이콘을 삭제한다
    Logic_DeleteTexture(m_pMoneyIconTexture)
    m_pMoneyIconTexture = None

    CBagBaseGui.Destroy()

    NTL_RETURNVOID()

def UpdateData(self, arg1) -> "VOID":
    CBagBaseGui.UpdateData()
    UpdateZenny()

def HandleEvents(self, msg) -> "VOID":
    CBagBaseGui.HandleEvents( msg )

    if msg.Id == g_EventSobInfoUpdate:
        pUpdate = SNtlEventSobInfoUpdate( msg.pData )

        if pUpdate.hSerialId != GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            return

        if pUpdate.uiUpdateType & EVENT_AIUT_ZENNY:
            UpdateZenny()
    elif msg.Id == g_EventIconMoveClick:
        bPickUpState = msg.pData

        if bPickUpState:
            if GetIconMoveManager().IsActiveZenny():
                m_ppnlZennyFocus.Show( True )
        else:
            m_ppnlZennyFocus.Show( False )
    elif msg.Id == g_EventCalcPopupResult:
        pData = SDboEventCalcPopupResult( msg.pData )

        if pData.nSrcPlace == PLACE_SUB_BAG_ZENNY:
            if pData.uiValue == 0:
                return

            GetIconMoveManager().IconMovePickUp( INVALID_SERIAL_ID, PLACE_SUB_BAG_ZENNY, INVALID_INDEX, pData.uiValue, m_pMoneyIconTexture)

def UpdateZenny(self, arg1) -> "VOID":
    m_pstbMoney.SetText(Logic_FormatZeni(Logic_GetZenny()) )

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, m_nNumSlot):
        j = i % 4
        k = i / 4
        m_prtSlots[i].left = j * 40 + 19
        m_prtSlots[i].top = k * 40 + 61
        m_prtSlots[i].right = m_prtSlots[i].left + 32
        m_prtSlots[i].bottom= m_prtSlots[i].top + 32

        nLeft = rtScreen.left + m_prtSlots[i].left
        nTop = rtScreen.top + m_prtSlots[i].top
        nRight = rtScreen.left + m_prtSlots[i].right
        nBottom = rtScreen.top + m_prtSlots[i].bottom

        m_psurIcons[i].SetRect( nLeft, nTop, nRight, nBottom )
        m_psurDisableSlot[i].SetRect( nLeft, nTop, nRight, nBottom )

        m_pCoolTimeEffect[i].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )
        m_pCoolTimeEffect[i].SetPosition( nLeft, nTop )

def OnMouseDown(self, key) -> "VOID":
    MouseDown( key )

def OnMouseUp(self, key) -> "VOID":
    MouseUp( key )

def OnMouseOut(self, pComponent) -> "VOID":
    MouseOut()

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    MouseMove( nKey, nXPos, nYPos )

def OnPaint(self) -> "VOID":
    Paint()

def OnMove(self, nX, nY) -> "VOID":
    Move( nX, nY )

def OnExitButtonClick(self, pComponent) -> "VOID":
    ExitButtonClick( pComponent )

def OnClickZennyBtn(self, pComponent) -> "VOID":
    if GetIconMoveManager().IsActive():
        GetIconMoveManager().IconMovePutDown( PLACE_SUB_BAG_ZENNY, INVALID_SERIAL_ID, INVALID_DWORD )
    else:
        rect = m_pbtnZenny.GetScreenRect()
        CDboEventGenerator.CalcPopupShow( True, INVALID_SERIAL_ID, PLACE_SUB_BAG_ZENNY, rect.left - BAG_CALC_OFFSET_X, rect.top, Logic_GetZenny() )

def OnClickDiscardBtn(self, pComponent) -> "VOID":
    Logic_ItemDropConfirmProc()

def OnClickPopupMenuBtn(self, pComponent) -> "VOID":
    rtRect = m_pThis.GetScreenRect()
    CDboEventGenerator.IconPopupShow(True, INVALID_SERIAL_ID, PLACE_SUB_BAG, 0, rtRect.left - 35, rtRect.top - 145)

#//////////////////////////////////////////////////////////////////////////////
# Bag4SpaceGui

def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CBagBaseGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CBag4SpaceGui" )

    if not CNtlPLGui.Create( "", "gui\\4Bag.srf", "gui\\4Bag.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pCloseButton = (gui.CButton*)GetComponent( "btnBagExit" )

    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CBag4SpaceGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CBag4SpaceGui.OnMouseUp )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CBag4SpaceGui.OnMouseMove )
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect( self, CBag4SpaceGui.OnMouseOut )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CBag4SpaceGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CBag4SpaceGui.OnMove )
    m_slotClikedExit= m_pCloseButton.SigClicked().Connect( self, CBag4SpaceGui.OnExitButtonClick )

    m_nNumSlot = 4
    if not CBagBaseGui.Create():
        NTL_RETURN( False )

    SetSlotRectHardCode()

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "CBasicBagGui::Destroy" )

    CBagBaseGui.Destroy()

    NTL_RETURNVOID()

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, m_nNumSlot):
        j = i % 4
        k = i / 4
        m_prtSlots[i].left = j * 40 + 19
        m_prtSlots[i].top = k * 40 + 31
        m_prtSlots[i].right = m_prtSlots[i].left + 32
        m_prtSlots[i].bottom= m_prtSlots[i].top + 32

        nLeft = rtScreen.left + m_prtSlots[i].left
        nTop = rtScreen.top + m_prtSlots[i].top
        nRight = rtScreen.left + m_prtSlots[i].right
        nBottom = rtScreen.top + m_prtSlots[i].bottom

        m_psurIcons[i].SetRect( nLeft, nTop, nRight, nBottom )
        m_psurDisableSlot[i].SetRect( nLeft, nTop, nRight, nBottom )

        m_pCoolTimeEffect[i].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )
        m_pCoolTimeEffect[i].SetPosition( nLeft, nTop )

        m_ppGambleBoomEffect[i].SetPosition( m_prtSlots[i].left - ((m_ppGambleBoomEffect[i].GetWidth() - m_prtSlots[i].GetWidth())/2) , m_prtSlots[i].top - ((m_ppGambleBoomEffect[i].GetHeight() - m_prtSlots[i].GetHeight())/2) )

def OnMouseDown(self, key) -> "VOID":
    MouseDown( key )

def OnMouseUp(self, key) -> "VOID":
    MouseUp( key )

def OnMouseOut(self, pComponent) -> "VOID":
    MouseOut()

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    MouseMove( nKey, nXPos, nYPos )

def OnPaint(self) -> "VOID":
    Paint()

def OnMove(self, nX, nY) -> "VOID":
    Move( nX, nY )

def OnExitButtonClick(self, pComponent) -> "VOID":
    ExitButtonClick( pComponent )

#//////////////////////////////////////////////////////////////////////////////
# Bag8SpaceGui

def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CBagBaseGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CBag8SpaceGui" )

    if not CNtlPLGui.Create( "", "gui\\8Bag.srf", "gui\\8Bag.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pCloseButton = (gui.CButton*)GetComponent( "btnBagExit" )

    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CBag8SpaceGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CBag8SpaceGui.OnMouseUp )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CBag8SpaceGui.OnMouseMove )
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect( self, CBag8SpaceGui.OnMouseOut )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CBag8SpaceGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CBag8SpaceGui.OnMove )
    m_slotClikedExit= m_pCloseButton.SigClicked().Connect( self, CBag8SpaceGui.OnExitButtonClick )

    m_nNumSlot = 8
    if not CBagBaseGui.Create():
        NTL_RETURN( False )

    SetSlotRectHardCode()

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "CBasicBagGui::Destroy" )

    CBagBaseGui.Destroy()

    NTL_RETURNVOID()

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, m_nNumSlot):
        j = i % 4
        k = i / 4
        m_prtSlots[i].left = j * 40 + 19
        m_prtSlots[i].top = k * 40 + 31
        m_prtSlots[i].right = m_prtSlots[i].left + 32
        m_prtSlots[i].bottom= m_prtSlots[i].top + 32

        nLeft = rtScreen.left + m_prtSlots[i].left
        nTop = rtScreen.top + m_prtSlots[i].top
        nRight = rtScreen.left + m_prtSlots[i].right
        nBottom = rtScreen.top + m_prtSlots[i].bottom

        m_psurIcons[i].SetRect( nLeft, nTop, nRight, nBottom )
        m_psurDisableSlot[i].SetRect( nLeft, nTop, nRight, nBottom )

        m_pCoolTimeEffect[i].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )
        m_pCoolTimeEffect[i].SetPosition( nLeft, nTop )

        m_ppGambleBoomEffect[i].SetPosition( m_prtSlots[i].left - ((m_ppGambleBoomEffect[i].GetWidth() - m_prtSlots[i].GetWidth())/2) , m_prtSlots[i].top - ((m_ppGambleBoomEffect[i].GetHeight() - m_prtSlots[i].GetHeight())/2) )

def OnMouseDown(self, key) -> "VOID":
    MouseDown( key )

def OnMouseUp(self, key) -> "VOID":
    MouseUp( key )

def OnMouseOut(self, pComponent) -> "VOID":
    MouseOut()

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    MouseMove( nKey, nXPos, nYPos )

def OnPaint(self) -> "VOID":
    Paint()

def OnMove(self, nX, nY) -> "VOID":
    Move( nX, nY )

def OnExitButtonClick(self, pComponent) -> "VOID":
    ExitButtonClick( pComponent )
#//////////////////////////////////////////////////////////////////////////////
# Bag12SpaceGui

def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CBagBaseGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CBag12SpaceGui" )

    if not CNtlPLGui.Create( "", "gui\\12Bag.srf", "gui\\12Bag.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pCloseButton = (gui.CButton*)GetComponent( "btnBagExit" )

    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CBag12SpaceGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CBag12SpaceGui.OnMouseUp )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CBag12SpaceGui.OnMouseMove )
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect( self, CBag12SpaceGui.OnMouseOut )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CBag12SpaceGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CBag12SpaceGui.OnMove )
    m_slotClikedExit= m_pCloseButton.SigClicked().Connect( self, CBag12SpaceGui.OnExitButtonClick )

    m_nNumSlot = 12
    if not CBagBaseGui.Create():
        NTL_RETURN( False )

    SetSlotRectHardCode()

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "CBasicBagGui::Destroy" )

    CBagBaseGui.Destroy()

    NTL_RETURNVOID()

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, m_nNumSlot):
        j = i % 4
        k = i / 4
        m_prtSlots[i].left = j * 40 + 19
        m_prtSlots[i].top = k * 40 + 31
        m_prtSlots[i].right = m_prtSlots[i].left + 32
        m_prtSlots[i].bottom= m_prtSlots[i].top + 32

        nLeft = rtScreen.left + m_prtSlots[i].left
        nTop = rtScreen.top + m_prtSlots[i].top
        nRight = rtScreen.left + m_prtSlots[i].right
        nBottom = rtScreen.top + m_prtSlots[i].bottom

        m_psurIcons[i].SetRect( nLeft, nTop, nRight, nBottom )
        m_psurDisableSlot[i].SetRect( nLeft, nTop, nRight, nBottom )

        m_pCoolTimeEffect[i].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )
        m_pCoolTimeEffect[i].SetPosition( nLeft, nTop )

        m_ppGambleBoomEffect[i].SetPosition( m_prtSlots[i].left - ((m_ppGambleBoomEffect[i].GetWidth() - m_prtSlots[i].GetWidth())/2) , m_prtSlots[i].top - ((m_ppGambleBoomEffect[i].GetHeight() - m_prtSlots[i].GetHeight())/2) )

def OnMouseDown(self, key) -> "VOID":
    MouseDown( key )

def OnMouseUp(self, key) -> "VOID":
    MouseUp( key )

def OnMouseOut(self, pComponent) -> "VOID":
    MouseOut()

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    MouseMove( nKey, nXPos, nYPos )

def OnPaint(self) -> "VOID":
    Paint()

def OnMove(self, nX, nY) -> "VOID":
    Move( nX, nY )

def OnExitButtonClick(self, pComponent) -> "VOID":
    ExitButtonClick( pComponent )

#//////////////////////////////////////////////////////////////////////////////
# Bag16SpaceGui

def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CBagBaseGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CBag16SpaceGui" )

    if not CNtlPLGui.Create( "", "gui\\16Bag.srf", "gui\\16Bag.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pCloseButton = (gui.CButton*)GetComponent( "btnBagExit" )

    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CBag16SpaceGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CBag16SpaceGui.OnMouseUp )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CBag16SpaceGui.OnMouseMove )
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect( self, CBag16SpaceGui.OnMouseOut )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CBag16SpaceGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CBag16SpaceGui.OnMove )
    m_slotClikedExit= m_pCloseButton.SigClicked().Connect( self, CBag16SpaceGui.OnExitButtonClick )

    m_nNumSlot = 16
    if not CBagBaseGui.Create():
        NTL_RETURN( False )

    SetSlotRectHardCode()

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "CBasicBagGui::Destroy" )

    CBagBaseGui.Destroy()

    NTL_RETURNVOID()

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, m_nNumSlot):
        j = i % 4
        k = i / 4
        m_prtSlots[i].left = j * 40 + 19
        m_prtSlots[i].top = k * 40 + 31
        m_prtSlots[i].right = m_prtSlots[i].left + 32
        m_prtSlots[i].bottom= m_prtSlots[i].top + 32

        nLeft = rtScreen.left + m_prtSlots[i].left
        nTop = rtScreen.top + m_prtSlots[i].top
        nRight = rtScreen.left + m_prtSlots[i].right
        nBottom = rtScreen.top + m_prtSlots[i].bottom

        m_psurIcons[i].SetRect( nLeft, nTop, nRight, nBottom )
        m_psurDisableSlot[i].SetRect( nLeft, nTop, nRight, nBottom )

        m_pCoolTimeEffect[i].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )
        m_pCoolTimeEffect[i].SetPosition( nLeft, nTop )

        m_ppGambleBoomEffect[i].SetPosition( m_prtSlots[i].left - ((m_ppGambleBoomEffect[i].GetWidth() - m_prtSlots[i].GetWidth())/2) , m_prtSlots[i].top - ((m_ppGambleBoomEffect[i].GetHeight() - m_prtSlots[i].GetHeight())/2) )

def OnMouseDown(self, key) -> "VOID":
    MouseDown( key )

def OnMouseUp(self, key) -> "VOID":
    MouseUp( key )

def OnMouseOut(self, pComponent) -> "VOID":
    MouseOut()

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    MouseMove( nKey, nXPos, nYPos )

def OnPaint(self) -> "VOID":
    Paint()

def OnMove(self, nX, nY) -> "VOID":
    Move( nX, nY )

def OnExitButtonClick(self, pComponent) -> "VOID":
    ExitButtonClick( pComponent )

#//////////////////////////////////////////////////////////////////////////////
# Bag20SpaceGui

def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CBagBaseGui(pName)


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CBag20SpaceGui")

    if not CNtlPLGui.Create("", "gui\\20Bag.srf", "gui\\20Bag.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pCloseButton = (gui.CButton*)GetComponent("btnBagExit")

    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CBag20SpaceGui.OnMouseDown)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CBag20SpaceGui.OnMouseUp)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CBag20SpaceGui.OnMouseMove)
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect(self, CBag20SpaceGui.OnMouseOut)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CBag20SpaceGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CBag20SpaceGui.OnMove)
    m_slotClikedExit = m_pCloseButton.SigClicked().Connect(self, CBag20SpaceGui.OnExitButtonClick)

    m_nNumSlot = 20
    if not CBagBaseGui.Create():
        NTL_RETURN(False)

    SetSlotRectHardCode()

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CBasicBagGui::Destroy")

    CBagBaseGui.Destroy()

    NTL_RETURNVOID()

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, m_nNumSlot):
        j = i % 4
        k = i / 4
        m_prtSlots[i].left = j * 40 + 19
        m_prtSlots[i].top = k * 40 + 31
        m_prtSlots[i].right = m_prtSlots[i].left + 32
        m_prtSlots[i].bottom = m_prtSlots[i].top + 32

        nLeft = rtScreen.left + m_prtSlots[i].left
        nTop = rtScreen.top + m_prtSlots[i].top
        nRight = rtScreen.left + m_prtSlots[i].right
        nBottom = rtScreen.top + m_prtSlots[i].bottom

        m_psurIcons[i].SetRect(nLeft, nTop, nRight, nBottom)
        m_psurDisableSlot[i].SetRect(nLeft, nTop, nRight, nBottom)

        m_pCoolTimeEffect[i].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotGrayedEffect"))
        m_pCoolTimeEffect[i].SetPosition(nLeft, nTop)

        m_ppGambleBoomEffect[i].SetPosition(m_prtSlots[i].left - ((m_ppGambleBoomEffect[i].GetWidth() - m_prtSlots[i].GetWidth()) / 2) , m_prtSlots[i].top - ((m_ppGambleBoomEffect[i].GetHeight() - m_prtSlots[i].GetHeight()) / 2))

def OnMouseDown(self, key) -> "VOID":
    MouseDown(key)

def OnMouseUp(self, key) -> "VOID":
    MouseUp(key)

def OnMouseOut(self, pComponent) -> "VOID":
    MouseOut()

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    MouseMove(nKey, nXPos, nYPos)

def OnPaint(self) -> "VOID":
    Paint()

def OnMove(self, nX, nY) -> "VOID":
    Move(nX, nY)

def OnExitButtonClick(self, pComponent) -> "VOID":
    ExitButtonClick(pComponent)

#//////////////////////////////////////////////////////////////////////////////
# Bag24SpaceGui

def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CBagBaseGui(pName)


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CBag24SpaceGui")

    if not CNtlPLGui.Create("", "gui\\24Bag.srf", "gui\\24Bag.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pCloseButton = (gui.CButton*)GetComponent("btnBagExit")

    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CBag24SpaceGui.OnMouseDown)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CBag24SpaceGui.OnMouseUp)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CBag24SpaceGui.OnMouseMove)
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect(self, CBag24SpaceGui.OnMouseOut)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CBag24SpaceGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CBag24SpaceGui.OnMove)
    m_slotClikedExit = m_pCloseButton.SigClicked().Connect(self, CBag24SpaceGui.OnExitButtonClick)

    m_nNumSlot = 24
    if not CBagBaseGui.Create():
        NTL_RETURN(False)

    SetSlotRectHardCode()

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CBag24SpaceGui::Destroy")

    CBagBaseGui.Destroy()

    NTL_RETURNVOID()

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, m_nNumSlot):
        j = i % 4
        k = i / 4
        m_prtSlots[i].left = j * 40 + 19
        m_prtSlots[i].top = k * 40 + 31
        m_prtSlots[i].right = m_prtSlots[i].left + 32
        m_prtSlots[i].bottom = m_prtSlots[i].top + 32

        nLeft = rtScreen.left + m_prtSlots[i].left
        nTop = rtScreen.top + m_prtSlots[i].top
        nRight = rtScreen.left + m_prtSlots[i].right
        nBottom = rtScreen.top + m_prtSlots[i].bottom

        m_psurIcons[i].SetRect(nLeft, nTop, nRight, nBottom)
        m_psurDisableSlot[i].SetRect(nLeft, nTop, nRight, nBottom)

        m_pCoolTimeEffect[i].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotGrayedEffect"))
        m_pCoolTimeEffect[i].SetPosition(nLeft, nTop)

        m_ppGambleBoomEffect[i].SetPosition(m_prtSlots[i].left - ((m_ppGambleBoomEffect[i].GetWidth() - m_prtSlots[i].GetWidth()) / 2) , m_prtSlots[i].top - ((m_ppGambleBoomEffect[i].GetHeight() - m_prtSlots[i].GetHeight()) / 2))

def OnMouseDown(self, key) -> "VOID":
    MouseDown(key)

def OnMouseUp(self, key) -> "VOID":
    MouseUp(key)

def OnMouseOut(self, pComponent) -> "VOID":
    MouseOut()

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    MouseMove(nKey, nXPos, nYPos)

def OnPaint(self) -> "VOID":
    Paint()

def OnMove(self, nX, nY) -> "VOID":
    Move(nX, nY)

def OnExitButtonClick(self, pComponent) -> "VOID":
    ExitButtonClick(pComponent)


#//////////////////////////////////////////////////////////////////////////////
# Bag28SpaceGui

def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CBagBaseGui(pName)


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CBag28SpaceGui")

    if not CNtlPLGui.Create("", "gui\\28Bag.srf", "gui\\28Bag.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pCloseButton = (gui.CButton*)GetComponent("btnBagExit")

    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CBag28SpaceGui.OnMouseDown)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CBag28SpaceGui.OnMouseUp)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CBag28SpaceGui.OnMouseMove)
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect(self, CBag28SpaceGui.OnMouseOut)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CBag28SpaceGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CBag28SpaceGui.OnMove)
    m_slotClikedExit = m_pCloseButton.SigClicked().Connect(self, CBag28SpaceGui.OnExitButtonClick)

    m_nNumSlot = 28
    if not CBagBaseGui.Create():
        NTL_RETURN(False)

    SetSlotRectHardCode()

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CBag28SpaceGui::Destroy")

    CBagBaseGui.Destroy()

    NTL_RETURNVOID()

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, m_nNumSlot):
        j = i % 4
        k = i / 4
        m_prtSlots[i].left = j * 40 + 19
        m_prtSlots[i].top = k * 40 + 31
        m_prtSlots[i].right = m_prtSlots[i].left + 32
        m_prtSlots[i].bottom = m_prtSlots[i].top + 32

        nLeft = rtScreen.left + m_prtSlots[i].left
        nTop = rtScreen.top + m_prtSlots[i].top
        nRight = rtScreen.left + m_prtSlots[i].right
        nBottom = rtScreen.top + m_prtSlots[i].bottom

        m_psurIcons[i].SetRect(nLeft, nTop, nRight, nBottom)
        m_psurDisableSlot[i].SetRect(nLeft, nTop, nRight, nBottom)

        m_pCoolTimeEffect[i].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotGrayedEffect"))
        m_pCoolTimeEffect[i].SetPosition(nLeft, nTop)

        m_ppGambleBoomEffect[i].SetPosition(m_prtSlots[i].left - ((m_ppGambleBoomEffect[i].GetWidth() - m_prtSlots[i].GetWidth()) / 2) , m_prtSlots[i].top - ((m_ppGambleBoomEffect[i].GetHeight() - m_prtSlots[i].GetHeight()) / 2))

def OnMouseDown(self, key) -> "VOID":
    MouseDown(key)

def OnMouseUp(self, key) -> "VOID":
    MouseUp(key)

def OnMouseOut(self, pComponent) -> "VOID":
    MouseOut()

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    MouseMove(nKey, nXPos, nYPos)

def OnPaint(self) -> "VOID":
    Paint()

def OnMove(self, nX, nY) -> "VOID":
    Move(nX, nY)

def OnExitButtonClick(self, pComponent) -> "VOID":
    ExitButtonClick(pComponent)


#//////////////////////////////////////////////////////////////////////////////
# Bag32SpaceGui

def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CBagBaseGui(pName)


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CBag32SpaceGui")

    if not CNtlPLGui.Create("", "gui\\32Bag.srf", "gui\\32Bag.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pCloseButton = (gui.CButton*)GetComponent("btnBagExit")

    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CBag32SpaceGui.OnMouseDown)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CBag32SpaceGui.OnMouseUp)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CBag32SpaceGui.OnMouseMove)
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect(self, CBag32SpaceGui.OnMouseOut)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CBag32SpaceGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CBag32SpaceGui.OnMove)
    m_slotClikedExit = m_pCloseButton.SigClicked().Connect(self, CBag32SpaceGui.OnExitButtonClick)

    m_nNumSlot = 32
    if not CBagBaseGui.Create():
        NTL_RETURN(False)

    SetSlotRectHardCode()

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CBag32SpaceGui::Destroy")

    CBagBaseGui.Destroy()

    NTL_RETURNVOID()

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, m_nNumSlot):
        j = i % 4
        k = i / 4
        m_prtSlots[i].left = j * 40 + 19
        m_prtSlots[i].top = k * 40 + 31
        m_prtSlots[i].right = m_prtSlots[i].left + 32
        m_prtSlots[i].bottom = m_prtSlots[i].top + 32

        nLeft = rtScreen.left + m_prtSlots[i].left
        nTop = rtScreen.top + m_prtSlots[i].top
        nRight = rtScreen.left + m_prtSlots[i].right
        nBottom = rtScreen.top + m_prtSlots[i].bottom

        m_psurIcons[i].SetRect(nLeft, nTop, nRight, nBottom)
        m_psurDisableSlot[i].SetRect(nLeft, nTop, nRight, nBottom)

        m_pCoolTimeEffect[i].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotGrayedEffect"))
        m_pCoolTimeEffect[i].SetPosition(nLeft, nTop)

        m_ppGambleBoomEffect[i].SetPosition(m_prtSlots[i].left - ((m_ppGambleBoomEffect[i].GetWidth() - m_prtSlots[i].GetWidth()) / 2) , m_prtSlots[i].top - ((m_ppGambleBoomEffect[i].GetHeight() - m_prtSlots[i].GetHeight()) / 2))

def OnMouseDown(self, key) -> "VOID":
    MouseDown(key)

def OnMouseUp(self, key) -> "VOID":
    MouseUp(key)

def OnMouseOut(self, pComponent) -> "VOID":
    MouseOut()

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    MouseMove(nKey, nXPos, nYPos)

def OnPaint(self) -> "VOID":
    Paint()

def OnMove(self, nX, nY) -> "VOID":
    Move(nX, nY)

def OnExitButtonClick(self, pComponent) -> "VOID":
    ExitButtonClick(pComponent)

#//////////////////////////////////////////////////////////////////////////////
# GetItemEffect
BAG_ITEM_GET_EFFECT_YDELTA = 64
BAG_ITEM_GET_EFFECT_MOVE_TIME = 1.0
BAG_ITEM_GET_EFFECT_DELAY_TIME = 0.2
BAG_ITEM_GET_EFFECT_MIN_ALPHA = 0
BAG_ITEM_GET_EFFECT_MAX_ALPHA = 255

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_bShowEffect( FALSE ), m_fCurrentTime( 0.0f ), m_nInitXPos( 0 ), m_nInitYPos( 0 ), m_nDestXPos( 0 ), m_nDestYPos( 0 ), m_hSerial( INVALID_SERIAL_ID )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this


def Destroy(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this


def StartProc(self, nScreenXPos, nScreenYPos, pTexture, fDelayTime, hSerial) -> "VOID":
    surface: "CSurfaceGui" = None
    surface.SetRectWH( 0, 0, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE )
    surface.SetTexture( pTexture )

    m_bShowEffect = True
    m_fCurrentTime = -fDelayTime
    m_nInitXPos = nScreenXPos + NTL_ITEM_ICON_SIZE / 2
    m_nInitYPos = nScreenYPos - BAG_ITEM_GET_EFFECT_YDELTA + NTL_ITEM_ICON_SIZE / 2
    m_nDestXPos = nScreenXPos + NTL_ITEM_ICON_SIZE / 2
    m_nDestYPos = nScreenYPos + NTL_ITEM_ICON_SIZE / 2
    m_hSerial = hSerial

    m_FlickerEffect.SetSurface( *surface.GetSurface() )
    m_FlickerEffect.SetCenterPos( m_nInitXPos, m_nInitYPos )
    m_FlickerEffect.SetAlpha( BAG_ITEM_GET_EFFECT_MAX_ALPHA, BAG_ITEM_GET_EFFECT_MIN_ALPHA )
    m_FlickerEffect.SetSize( NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE / 2, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE / 2 )
    m_FlickerEffect.SetTime( 1.0, 1.0 )
    m_FlickerEffect.StartProc()

def EndProc(self, arg1) -> "VOID":
    m_bShowEffect = False
    m_fCurrentTime = 0.0
    m_FlickerEffect.EndProc()

def Update(self, fElapsed) -> "RwBool":
    if m_bShowEffect:
        m_fCurrentTime += fElapsed

        if m_fCurrentTime >= 0.0:
            m_FlickerEffect.Update( fElapsed )

            if m_fCurrentTime < BAG_ITEM_GET_EFFECT_MOVE_TIME:
                fYPosControl1 = gui.GetValueByPercentOfStart( m_nInitYPos, m_nDestYPos, 80 )
                fYPosControl2 = gui.GetValueByPercentOfStart( m_nInitYPos, m_nDestYPos, 90 )
                nYPos = ( gui.GetResult3BezierInterpolation( m_fCurrentTime, BAG_ITEM_GET_EFFECT_MOVE_TIME, m_nInitYPos, fYPosControl1, fYPosControl2, m_nDestYPos ) )
                m_FlickerEffect.SetCenterPos( m_nDestXPos, nYPos )
            else:
                EndProc()
                return False

    return True

def Render(self, arg1) -> "VOID":
    if m_bShowEffect:
        m_FlickerEffect.Render()

def SetInitXPos(self, nScreenXPos) -> "VOID":
    m_nInitXPos = nScreenXPos + NTL_ITEM_ICON_SIZE / 2
    m_nDestXPos = nScreenXPos + NTL_ITEM_ICON_SIZE / 2

def SetInitYPos(self, nScreenYPos) -> "VOID":
    m_nInitYPos = nScreenYPos - BAG_ITEM_GET_EFFECT_YDELTA + NTL_ITEM_ICON_SIZE / 2
    m_nDestYPos = nScreenYPos + NTL_ITEM_ICON_SIZE / 2

#//////////////////////////////////////////////////////////////////////////////
# BagSlotGui

def __init__(self, arg1):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        m_pBag[i] = None
        m_hBagSerial[i] = INVALID_SERIAL_ID

        if i < VISIBLE_BAGSLOT_COUNT:
            m_arrFocusEffect[i] = 0x00
            m_apstbStackNum[i] = None

    m_nLSelectedSlotIdx = -1
    m_nRSelectedSlotIdx = -1
    m_nMouseOnIndex = -1
    m_nPushDownIndex = -1

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CBagSlotGui::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\BagSlot.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pThis.SetPriority(dDIALOGPRIORITY_QUICKSLOT)

    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CBagSlotGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CBagSlotGui.OnMouseUp )
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect( self, CBagSlotGui.OnMouseOut )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CBagSlotGui.OnMouseMove )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CBagSlotGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CBagSlotGui.OnMove )

    SetSlotRectHardCode()

    LinkMsg( g_EventSobInfoUpdate, 0 )
    LinkMsg( g_EventIconMoveClick, 0 )
    LinkMsg( g_EventIconPopupResult, 0 )
    LinkMsg( g_EventEnableItemIcon, 0 )
    LinkMsg( g_EventItemCreatedEffect, 0 )
    LinkMsg( g_EventZennyLootingEffect, 0 )
    LinkMsg( g_EventGameServerChangeOut )
    LinkMsg( g_EventSobItemDelete )

    GetNtlGuiManager().AddUpdateFunc( self )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "CBagSlotGui::Destroy" )

    ClearGetItemEffect()
    GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg( g_EventSobInfoUpdate )
    UnLinkMsg( g_EventIconMoveClick )
    UnLinkMsg( g_EventIconPopupResult )
    UnLinkMsg( g_EventEnableItemIcon )
    UnLinkMsg( g_EventSobItemAdd )
    UnLinkMsg( g_EventItemCreatedEffect )
    UnLinkMsg( g_EventZennyLootingEffect )
    UnLinkMsg( g_EventGameServerChangeOut )
    UnLinkMsg( g_EventSobItemDelete )

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        if m_pBag[i]:
            m_pBag[i].Destroy()
            NTL_DELETE( m_pBag[i] )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    list.iterator it
    while True:  # was: for(it = m_listGetItemEffect.begin() ; it != m_listGetItemEffect.end() ;)  TODO(snake): figure out what this loop does
        pGetItemEffect = *it
        if pGetItemEffect.Update( fElapsed ):
            it += 1
        else:
            NTL_DELETE( pGetItemEffect )
            it = m_listGetItemEffect.erase( it )

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        #RaiseTop();
        Show( True )
        #UpdateData();
    else:
        Show( False )

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventSobInfoUpdate:
        pUpdate = SNtlEventSobInfoUpdate( msg.pData )

        if pUpdate.hSerialId != GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            return

        if pUpdate.uiUpdateType & EVENT_AIUT_ITEM:
            UpdateData()

            for i in range(0, NTL_MAX_BAGSLOT_COUNT):
                if m_pBag[i]:
                    m_pBag[i].HandleEvents( msg )
        elif pUpdate.uiUpdateType & EVENT_AIUT_ZENNY:
            if m_pBag[0]:
                m_pBag[0].HandleEvents( msg )
    elif msg.Id == g_EventIconMoveClick and ( GetIconMoveManager().GetSrcPlace() == PLACE_BAGSLOT or GetIconMoveManager().GetSrcPlace() == PLACE_BAG ):
        ShowIconDestination()
    #else if( msg.Id == g_EventIconPopupResult )
    #{
    #	SDboEventIconPopupResult* pData = reinterpret_cast<SDboEventIconPopupResult*>( msg.pData );

    #	if( pData->nSrcPlace != PLACE_BAGSLOT )
    #		return;

    #	CNtlSobItem* pItem = reinterpret_cast<CNtlSobItem*>( GetNtlSobManager()->GetSobObject( pData->uiSerial ) );

    #	if( pData->nWorkId == PMW_PICKUP )
    #	{
    #		if( IsEnableBagPickUp( pData->nSrcSlotIdx ) )
    #		{
    #			CNtlSobItem* pItem = reinterpret_cast<CNtlSobItem*>( GetNtlSobManager()->GetSobObject( pData->uiSerial ) );
    #			CNtlSobItemAttr* pItemAttr = reinterpret_cast<CNtlSobItemAttr*>( pItem->GetSobAttr() );
    #			GetIconMoveManager()->IconMovePickUp( pData->uiSerial, PLACE_BAGSLOT, pData->nSrcSlotIdx, pItemAttr->GetStackNum(), pItem->GetIcon()->GetImage() );
    #		}
    #	}
    #	else if( pData->nWorkId == PMW_CLEAR )
    #	{
    #		Logic_ItemBagClearProc( pData->uiSerial, pData->nSrcSlotIdx );
    #	}
    #	else if( pData->nWorkId == PMW_OPEN )
    #	{
    #		if( !GetDialogManager()->IsOpenDialog( pData->nSrcSlotIdx + DIALOG_CAPSULE_1 ) )
    #			GetDialogManager()->SwitchDialog( pData->nSrcSlotIdx + DIALOG_CAPSULE_1 );
    #	}
    #}
    elif msg.Id == g_EventEnableItemIcon:
        pData = SDboEventEnableItemIcon( msg.pData )

        if pData.ePlace != PLACE_BAGSLOT:
            return

        ShowDisableSlot( not pData.bEnable, pData.uiSlotIdx )
    elif msg.Id == g_EventItemCreatedEffect:
        pData = SDboEventItemCreatedEffect( msg.pData )

        if pData.ucBagIdx >= VISIBLE_BAGSLOT_COUNT:
            return

        pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

        # 가방 체크는 패킷핸들러에서 미리 함.
        pGetItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pData.hSerial ) )
        if pGetItem:
            pGetItemIcon = pGetItem.GetIcon()
            pRect = &m_rtIcon[pData.ucBagIdx]
            rtScreen = m_pThis.GetScreenRect()

            pGetItemEffect = NTL_NEW CGetItemEffect()
            pGetItemEffect.Create()
            pGetItemEffect.StartProc( rtScreen.left + pRect.left, rtScreen.top + pRect.top, (gui.CTexture*)pGetItemIcon.GetImage(), m_listGetItemEffect.size() * BAG_ITEM_GET_EFFECT_DELAY_TIME, pData.hSerial )
            m_listGetItemEffect.push_back( pGetItemEffect )
    elif msg.Id == g_EventZennyLootingEffect:
        pData = SDboEventZennyLootingEffect( msg.pData )

        if m_pBag[0]:
            # 돈은 기본 슬롯으로만 들어간다.
            pRect = &m_rtIcon[0]
            rtScreen = m_pThis.GetScreenRect()
            pBasicBag = CBasicBagGui( m_pBag[0] )

            pGetItemEffect = NTL_NEW CGetItemEffect()
            pGetItemEffect.Create()
            pGetItemEffect.StartProc( rtScreen.left + pRect.left, rtScreen.top + pRect.top, pBasicBag.GetMoneyIcon(), m_listGetItemEffect.size() * BAG_ITEM_GET_EFFECT_DELAY_TIME, INVALID_SERIAL_ID )
            m_listGetItemEffect.push_back( pGetItemEffect )
    elif msg.Id == g_EventGameServerChangeOut:
        ClearBag()
    elif msg.Id == g_EventSobItemDelete:
        pSobItemDelete = SNtlEventSobItemDelete( msg.pData )

        if pSobItemDelete.byPlace >= CONTAINER_TYPE_BAG_FIRST and pSobItemDelete.byPlace <= CONTAINER_TYPE_BAG_LAST:
            RemoveGetItemEffect( pSobItemDelete.hItemSerialId )

def ClearBag(self, arg1) -> "VOID":
    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        ClearBagSlot( i )

def ClearBagSlot(self, nSlotIdx) -> "VOID":
    NTL_ASSERT( nSlotIdx >= 0 and nSlotIdx < NTL_MAX_BAGSLOT_COUNT, "CBasicBagGui::ClearBagSlot : Invalid BagSlot" )

    if m_pBag[nSlotIdx]:
        m_pBag[nSlotIdx].Destroy()
        NTL_DELETE( m_pBag[nSlotIdx] )
        GetDialogManager().UnRegistDialog( nSlotIdx + DIALOG_CAPSULE_1 )
        m_hBagSerial[nSlotIdx] = INVALID_SERIAL_ID

        if nSlotIdx < VISIBLE_BAGSLOT_COUNT:
            m_surIcon[nSlotIdx].SetTexture( (gui.CTexture*)None )
            ShowDisableSlot( False, nSlotIdx )
            DestroyStackNumber( nSlotIdx )

def SetSlotRectHardCode(self, arg1) -> "VOID":
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, VISIBLE_BAGSLOT_COUNT):
        m_rtIcon[i].SetRectWH( i * 35 + 1, 3, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE )
        m_surIcon[i].SetRect( rtScreen.left + m_rtIcon[i].left, rtScreen.top + m_rtIcon[i].top, rtScreen.left + m_rtIcon[i].right, rtScreen.top + m_rtIcon[i].bottom )

        m_surSlot[i].SetSurface( pSurfaceManager.GetSurface( "GameCommon.srf", "srfIconSlotBack" ) )
        m_surSlot[i].SetRect( rtScreen.left + m_rtIcon[i].left, rtScreen.top + m_rtIcon[i].top, rtScreen.left + m_rtIcon[i].right + 2, rtScreen.top + m_rtIcon[i].bottom + 4 )

        m_surFocusSlot[i].SetSurface( pSurfaceManager.GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )
        m_surFocusSlot[i].SetRect( rtScreen.left + m_rtIcon[i].left, rtScreen.top + m_rtIcon[i].top, rtScreen.left + m_rtIcon[i].right, rtScreen.top + m_rtIcon[i].bottom )

        m_surDisableSlot[i].SetSurface( pSurfaceManager.GetSurface( "GameCommon.srf", "srfSlotDisableEffect" ) )
        m_surDisableSlot[i].SetRect( rtScreen.left + m_rtIcon[i].left, rtScreen.top + m_rtIcon[i].top, rtScreen.left + m_rtIcon[i].right, rtScreen.top + m_rtIcon[i].bottom )

        m_surDisableSlot[i].Show( False )

        m_surFritzSlot[i].Show( False )

def GetBagSlotIdx(self, nX, nY) -> "RwInt32":
    for i in range(0, VISIBLE_BAGSLOT_COUNT):
        if m_rtIcon[i].PtInRect( CPos( nX, nY ) ):
            return i

    return -1

def GetBagSlotRect(self, nSlotIdx) -> "CRectangle":
    if nSlotIdx < 0 or nSlotIdx >= VISIBLE_BAGSLOT_COUNT:
        return CRectangle( 0, 0, 0, 0 )

    return m_rtIcon[nSlotIdx]

def IsEnableBagPickUp(self, nSlotIdx) -> "RwBool":
    # 0. BasicItem은 이동불가
    # 1. 가방이 슬롯안에 존재하는가
    # 3. 이동이 가능한가
    if nSlotIdx < 0 or nSlotIdx >= VISIBLE_BAGSLOT_COUNT:
        return False

    if nSlotIdx == BAGSLOT_POSITION_BAGSLOT_POSITION_0:
        GetAlarmManager().AlarmMessage("DST_MAIN_CAPSULEKIT_CANT_MOVE")
        return False

    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    hSlotSerial = pInventory.GetBagItem( nSlotIdx )
    pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSlotSerial ) )

    if not pSobItem:
        return False

    if not pSobItem.EmptyChild():
        GetAlarmManager().AlarmMessage("DST_DO_EMPTY_CAPSULEKIT")
        return False

    # 4. Disable상태가 아니어야
    if IsDisableSlot( nSlotIdx ):
        return False

    pIcon = pSobItem.GetIcon()
    if not pIcon.IsDragAndDropPossible():
        return False

    return True

def IsEnableBagPutDown(self, nSlotIdx) -> "RwBool":
    if not GetIconMoveManager().IsEnable():
        return False

    if nSlotIdx < 0 or nSlotIdx >= VISIBLE_BAGSLOT_COUNT:
        return False

    if IsDisableSlot( nSlotIdx ):
        return False

    return True

def IsEnableBagOpenClose(self, nSlotIdx) -> "RwBool":
    if not IsEnableBagPutDown( nSlotIdx ):
        return False

    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    if pInventory.GetBagItem( nSlotIdx ) == INVALID_SERIAL_ID:
        return False

    return True

#RwBool CBagSlotGui::IsEnableBagPopup( RwInt32 nSlotIdx )
#{
#	if( nSlotIdx < 0 )
#		return FALSE;
#
#	if( m_surDisable[nSlotIdx].IsShow() )
#		return FALSE;
#
#	CNtlInventory* pInventory = GetNtlSLGlobal()->GetSobAvatar()->GetInventory();
#	SERIAL_HANDLE hSlotSerial = pInventory->GetBagItem( nSlotIdx );
#
#	if( hSlotSerial == INVALID_SERIAL_ID )
#		return FALSE;
#
#	return TRUE;
#}

def UpdateData(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CBagSlotGui::UpdateData" )

    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    if not pInventory:
        NTL_RETURN( False )

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        hSerial = pInventory.GetBagItem( i )

        # 변경된 경우. 생성 삭제
        if m_hBagSerial[i] != hSerial:
            m_hBagSerial[i] = hSerial

            if m_pBag[i]:
                m_pBag[i].Destroy()
                NTL_DELETE( m_pBag[i] )
                GetDialogManager().UnRegistDialog( i + DIALOG_CAPSULE_1 )

            if hSerial == INVALID_SERIAL_ID:
                if i < VISIBLE_BAGSLOT_COUNT:
                    m_surIcon[i].SetTexture( (gui.CTexture*)None )
                    ShowDisableSlot( False, i )
            else:
                pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( hSerial ) )
                pBagAttr = CNtlSobItemAttr( pBag.GetSobAttr() )

                if i < VISIBLE_BAGSLOT_COUNT:
                    m_surIcon[i].SetTexture( (gui.CTexture*)pBag.GetIcon().GetImage() )

                match pBagAttr.GetChildSlotSize():
                    case ITEM_BAG_SIZE_4_BY_1:
                        m_pBag[i] = NTL_NEW CBag4SpaceGui
                        break
                    case ITEM_BAG_SIZE_4_BY_2:
                        m_pBag[i] = NTL_NEW CBag8SpaceGui
                        break
                    case ITEM_BAG_SIZE_4_BY_3:
                        m_pBag[i] = NTL_NEW CBag12SpaceGui
                        break

                    case ITEM_BAG_SIZE_4_BY_4:
                        if i == BAGSLOT_POSITION_BAGSLOT_POSITION_0:
                            m_pBag[i] = NTL_NEW CBasicBagGui
                    else:
                        m_pBag[i] = NTL_NEW CBag16SpaceGui
                    break

                    case ITEM_BAG_SIZE_4_BY_5:
                        m_pBag[i] = NTL_NEW CBag20SpaceGui
                        break
                    case ITEM_BAG_SIZE_4_BY_6:
                        m_pBag[i] = NTL_NEW CBag24SpaceGui
                        break
                    case ITEM_BAG_SIZE_4_BY_7:
                        m_pBag[i] = NTL_NEW CBag28SpaceGui
                        break
                    case ITEM_BAG_SIZE_4_BY_8:
                        m_pBag[i] = NTL_NEW CBag32SpaceGui
                        break

                    case _:
                        NTL_ASSERT( None, "Invalid Bag Size" )
                        NTL_RETURN( False )

                if not m_pBag[i].Create():
                    m_pBag[i].Destroy()
                    NTL_DELETE( m_pBag[i] )
                    NTL_RETURN( False )

                m_pBag[i].Show( False )
                GetDialogManager().RegistDialog( i + DIALOG_CAPSULE_1, m_pBag[i], CBagBaseGui.SwitchDialog )
                m_pBag[i].SetBagSerial( hSerial )
                m_pBag[i].SetBagPos( i )

        if i < VISIBLE_BAGSLOT_COUNT:
            # 가방의 상태
            if hSerial == INVALID_SERIAL_ID:
                DestroyStackNumber( i )
                FritzEffect( FRITZ_NONE, i )
            else:
                pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( hSerial ) )
                pBagAttr = CNtlSobItemAttr( pBag.GetSobAttr() )

                if m_apstbStackNum[i]:
                    m_apstbStackNum[i].Format( L"%d/%d", pBag.GetValidChildNum(), pBag.GetChildNum() )
                else:
                    CreateStackNumber( i, pBag.GetChildNum(), pBag.GetValidChildNum() )

                if pBagAttr.IsExpired():
                    FritzEffect( FRITZ_ABSOLUTE, i )
                else:
                    FritzEffect( FRITZ_NONE, i )

    if m_nMouseOnIndex >= 0 and GetInfoWndManager().GetRequestGui() == DIALOG_BAGSLOT:
        pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( pInventory.GetBagItem( m_nMouseOnIndex ) ) )
        rtScreen = m_pThis.GetScreenRect()

        nX = m_rtIcon[m_nMouseOnIndex].left + rtScreen.left
        nY = m_rtIcon[m_nMouseOnIndex].top + rtScreen.top

        if pBag:
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, nX, nY, GetDisplayStringManager().GetString( "DST_BAG_SLOT" ), DIALOG_BAGSLOT )
        else:
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_ITEM, nX, nY, pBag, DIALOG_BAGSLOT )

    NTL_RETURN( True )

def ShowIconDestination(self, arg1) -> "VOID":
    if GetIconMoveManager().IsActive():
        if GetIconMoveManager().GetSrcPlace() == PLACE_SKILL:
            return

        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( GetIconMoveManager().GetSrcSerial() ) )
        pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

        if pSobItem.IsBagItem():
            for i in range(0, VISIBLE_BAGSLOT_COUNT):
                if pInventory.GetBagItem( i ) == INVALID_SERIAL_ID or pInventory.GetBagItem( i ) == GetIconMoveManager().GetSrcSerial():
                    m_arrFocusEffect[i] = m_arrFocusEffect[i] | SLOT_FOCUS_CAN_MOVE
                else:
                    m_arrFocusEffect[i] = m_arrFocusEffect[i] & not SLOT_FOCUS_CAN_MOVE
        else:
            for i in range(0, VISIBLE_BAGSLOT_COUNT):
                hBagItem = pInventory.GetBagItem( i )
                if hBagItem == INVALID_SERIAL_ID:
                    continue

                pBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hBagItem ) )

                if not pBagItem.FullChild() and pBagItem.GetSerialID() != pSobItem.GetParentItemSerial():
                    m_arrFocusEffect[i] = m_arrFocusEffect[i] | SLOT_FOCUS_CAN_MOVE
                else:
                    m_arrFocusEffect[i] = m_arrFocusEffect[i] & not SLOT_FOCUS_CAN_MOVE
    else:
        for i in range(0, VISIBLE_BAGSLOT_COUNT):
            m_arrFocusEffect[i] = m_arrFocusEffect[i] & not SLOT_FOCUS_CAN_MOVE

def CreateStackNumber(self, nSlotIdx, nSlotCount, nItemCount) -> "RwBool":
    DBO_ASSERT( nSlotIdx >= 0 and nSlotIdx < VISIBLE_BAGSLOT_COUNT, "CBagSlotGui::CreateStackNumbert : Invalid array index" )

    NTL_FUNCTION( "CBagSlotGui::CreateStackNumber" )

    rect: "CRectangle" = None
    rect.SetRect( m_rtIcon[nSlotIdx].left, m_rtIcon[nSlotIdx].bottom - DBOGUI_STACKNUM_HEIGHT, m_rtIcon[nSlotIdx].left + DBOGUI_ICON_SIZE, m_rtIcon[nSlotIdx].bottom )
    m_apstbStackNum[nSlotIdx] = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN )

    if not m_apstbStackNum[nSlotIdx]:
        NTL_RETURN( False )

    m_apstbStackNum[nSlotIdx].CreateFontStd( DBOGUI_STACKNUM_FONT, DBOGUI_STACKNUM_FONTHEIGHT, DBOGUI_STACKNUM_FONTATTR )
    m_apstbStackNum[nSlotIdx].SetEffectMode( TE_OUTLINE )
    m_apstbStackNum[nSlotIdx].Format( L"%d/%d", nItemCount, nSlotCount )
    m_apstbStackNum[nSlotIdx].Enable( False )

    NTL_RETURN( True )

def DestroyStackNumber(self, nSlotIdx) -> "VOID":
    DBO_ASSERT( nSlotIdx >= 0 and nSlotIdx < VISIBLE_BAGSLOT_COUNT, "CBagSlotGui::DestroyStackNumber : Invalid array index" )

    if m_apstbStackNum[nSlotIdx]:
        NTL_DELETE( m_apstbStackNum[nSlotIdx] )

def ClickEffect(self, bPush, nSlotIdx=-1 */) -> "VOID":
    if bPush:
        DBO_ASSERT( nSlotIdx >= 0 and nSlotIdx < VISIBLE_BAGSLOT_COUNT, "CBagSlotGui::ClickEffect : Invalid array index" )

    rtScreen = m_pThis.GetScreenRect()

    if bPush:
        m_surIcon[nSlotIdx].SetRect( rtScreen.left + m_rtIcon[nSlotIdx].left + ICONPUSH_SIZEDIFF, rtScreen.top + m_rtIcon[nSlotIdx].top + ICONPUSH_SIZEDIFF, rtScreen.left + m_rtIcon[nSlotIdx].right - ICONPUSH_SIZEDIFF, rtScreen.top + m_rtIcon[nSlotIdx].bottom - ICONPUSH_SIZEDIFF )
    elif m_nPushDownIndex >= 0:
        m_surIcon[m_nPushDownIndex].SetRect( rtScreen.left + m_rtIcon[m_nPushDownIndex].left, rtScreen.top + m_rtIcon[m_nPushDownIndex].top, rtScreen.left + m_rtIcon[m_nPushDownIndex].right, rtScreen.top + m_rtIcon[m_nPushDownIndex].bottom )

    m_nPushDownIndex = nSlotIdx

def FritzEffect(self, eFritzState, nSlotIdx) -> "VOID":
    DBO_ASSERT( nSlotIdx >= 0 and nSlotIdx < VISIBLE_BAGSLOT_COUNT, "CBagSlotGui::FritzEffect : Invalid array index" )

    match eFritzState:
        case FRITZ_NONE:
            m_surFritzSlot[nSlotIdx].Show( False )
        return
        case FRITZ_HALF:
            m_surFritzSlot[nSlotIdx].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfHalfFritzSlotEffect" ) )
        break
        case FRITZ_ABSOLUTE:
            m_surFritzSlot[nSlotIdx].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfFritzSlotEffect" ) )
        break

    rtScreen = m_pThis.GetScreenRect()

    m_surFritzSlot[nSlotIdx].SetRect( rtScreen.left + m_rtIcon[nSlotIdx].left, rtScreen.top + m_rtIcon[nSlotIdx].top, rtScreen.left + m_rtIcon[nSlotIdx].right, rtScreen.top + m_rtIcon[nSlotIdx].bottom )

    m_surFritzSlot[nSlotIdx].Show( True )

def ShowDisableSlot(self, bShow, nSlotIdx) -> "VOID":
    DBO_ASSERT( nSlotIdx >= 0 and nSlotIdx < NTL_MAX_BAGSLOT_COUNT, "CBagSlotGui::ShowDisableSlot : Invalid array index" )

    if nSlotIdx >= 0 and nSlotIdx < VISIBLE_BAGSLOT_COUNT:
        m_surDisableSlot[nSlotIdx].Show( bShow )

    if m_pBag[nSlotIdx]:
        m_pBag[nSlotIdx].SetBagEnable( not bShow )

def IsDisableSlot(self, nSlotIdx) -> "RwBool":
    DBO_ASSERT( nSlotIdx >= 0 and nSlotIdx < VISIBLE_BAGSLOT_COUNT, "CBagSlotGui::IsDisableSlot : Invalid array index" )

    return m_surDisableSlot[nSlotIdx].IsShow() ? True : False

def ClearGetItemEffect(self, arg1) -> "VOID":
    list.iterator it
    for it in range(m_listGetItemEffect.begin(), m_listGetItemEffect.end()):
        pGetItemEffect = (*it)
        NTL_DELETE( pGetItemEffect )
    m_listGetItemEffect.clear()

def RemoveGetItemEffect(self, hSerial) -> "VOID":
    list.iterator it
    for it in range(m_listGetItemEffect.begin(), m_listGetItemEffect.end()):
        pGetItemEffect = (*it)
        if pGetItemEffect.GetSerial() == hSerial:
            NTL_DELETE( pGetItemEffect )
            m_listGetItemEffect.erase( it )
            return

def OnMouseDown(self, key) -> "VOID":
    nClickIdx = GetBagSlotIdx( key.m_fX, key.m_fY )
    if nClickIdx >= 0 and not GetIconMoveManager().IsActive():
        ClickEffect( True, nClickIdx )

    if key.m_nID == UD_LEFT_BUTTON:
        if GetIconMoveManager().IsActive():
            if IsEnableBagPutDown( nClickIdx ):
                m_nLSelectedSlotIdx = nClickIdx
        else:
            if IsEnableBagPickUp( nClickIdx ):
                m_nLSelectedSlotIdx = nClickIdx
    elif key.m_nID == UD_RIGHT_BUTTON:
        if not GetIconMoveManager().IsActive():
            if IsEnableBagOpenClose( nClickIdx ):
                m_nRSelectedSlotIdx = nClickIdx


    m_pThis.CaptureMouse()

    if m_nLSelectedSlotIdx >= 0 and m_nRSelectedSlotIdx >= 0:
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        ClickEffect( False )
        m_pThis.ReleaseMouse()

def OnMouseUp(self, key) -> "VOID":
    # 1. Left버튼인가 Right버튼인가
    # 2. Src선택인가 Dest선택인가.

    nSlotIdx = GetBagSlotIdx( key.m_fX, key.m_fY )
    ClickEffect( False )

    m_pThis.ReleaseMouse()

    if nSlotIdx < 0 or not IsShow():
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        return

    if key.m_nID == UD_LEFT_BUTTON:
        if nSlotIdx == m_nLSelectedSlotIdx:
            if GetIconMoveManager().IsActive():
                GetIconMoveManager().IconMovePutDown( PLACE_BAGSLOT, INVALID_SERIAL_ID, nSlotIdx )
            else:
                pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagSerial[nSlotIdx] ) )
                if pItem:
                    pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
                    GetIconMoveManager().IconMovePickUp( m_hBagSerial[nSlotIdx], PLACE_BAGSLOT, nSlotIdx, pItemAttr.GetStackNum(), pItem.GetIcon().GetImage() )

        m_nLSelectedSlotIdx = -1
    elif key.m_nID == UD_RIGHT_BUTTON:
        if nSlotIdx == m_nRSelectedSlotIdx:
            if GetDialogManager().IsOpenDialog( nSlotIdx + DIALOG_CAPSULE_1 ):
                if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_CPASULE_SLOT_CLOSE ):
                    return

                GetDialogManager().CloseDialog( nSlotIdx + DIALOG_CAPSULE_1 )
            else:
                if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_CPASULE_SLOT_OPEN ):
                    return

                GetDialogManager().OpenDialog( nSlotIdx + DIALOG_CAPSULE_1 )

            #CRectangle rtScreen = m_pThis->GetScreenRect();
            #SERIAL_HANDLE hSrcSerial = GetNtlSLGlobal()->GetSobAvatar()->GetInventory()->GetBagItem( nSlotIdx );
            #CDboEventGenerator::IconPopupShow( TRUE, hSrcSerial, PLACE_BAGSLOT, nSlotIdx, m_rtIcon[nSlotIdx].left + rtScreen.left, m_rtIcon[nSlotIdx].top + rtScreen.top );

        m_nRSelectedSlotIdx = -1

def OnMouseOut(self, pComponent) -> "VOID":
    for i in range(0, VISIBLE_BAGSLOT_COUNT):
        m_arrFocusEffect[i] = m_arrFocusEffect[i] & ~SLOT_FOCUS

    if m_nMouseOnIndex != -1:
        GetInfoWndManager().ShowInfoWindow( False )
        if m_nPushDownIndex >= 0:
            ClickEffect( False, m_nPushDownIndex )
        m_nMouseOnIndex = -1

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    bFlag = False

    for i in range(0, VISIBLE_BAGSLOT_COUNT):
        if m_rtIcon[i].PtInRect( nXPos, nYPos ):
            m_arrFocusEffect[i] = m_arrFocusEffect[i] | SLOT_FOCUS

            if m_nMouseOnIndex != i:
                hSerial = GetNtlSLGlobal().GetSobAvatar().GetInventory().GetBagItem( i )
                pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( hSerial ) )
                rtScreen = m_pThis.GetScreenRect()
                nX = m_rtIcon[i].left + rtScreen.left
                nY = m_rtIcon[i].top + rtScreen.top

                if pBag:
                    GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_ITEM, nX, nY, pBag, DIALOG_BAGSLOT )
                else:
                    GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, nX, nY, GetDisplayStringManager().GetString( "DST_BAG_SLOT" ), DIALOG_BAGSLOT )

                if i == m_nPushDownIndex:
                    ClickEffect( True, i )
                elif m_nPushDownIndex >= 0:
                    ClickEffect( False, m_nPushDownIndex )

                m_nMouseOnIndex = i
            bFlag = True
        else:
            m_arrFocusEffect[i] = m_arrFocusEffect[i] & ~SLOT_FOCUS

    if not bFlag and m_nMouseOnIndex != -1:
        GetInfoWndManager().ShowInfoWindow( False )
        if m_nPushDownIndex >= 0:
            ClickEffect( False, m_nPushDownIndex )
        m_nMouseOnIndex = -1

def OnMove(self, nX, nY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, VISIBLE_BAGSLOT_COUNT):
        m_surSlot[i].SetPosition( rtScreen.left + m_rtIcon[i].left, rtScreen.top + m_rtIcon[i].top )
        m_surIcon[i].SetPosition( rtScreen.left + m_rtIcon[i].left, rtScreen.top + m_rtIcon[i].top )
        m_surFocusSlot[i].SetPosition( rtScreen.left + m_rtIcon[i].left, rtScreen.top + m_rtIcon[i].top )
        m_surDisableSlot[i].SetPosition( rtScreen.left + m_rtIcon[i].left, rtScreen.top + m_rtIcon[i].top )
        m_surFritzSlot[i].SetPosition( rtScreen.left + m_rtIcon[i].left, rtScreen.top + m_rtIcon[i].top )

def OnPaint(self, arg1) -> "VOID":
    for i in range(0, VISIBLE_BAGSLOT_COUNT):
        m_surSlot[i].Render()

        if m_surIcon[i].GetTexture():
            m_surIcon[i].Render()

        m_surFritzSlot[i].Render()
        m_surDisableSlot[i].Render()

        if m_arrFocusEffect[i]:
            m_surFocusSlot[i].Render()

    list.iterator it
    for it in range(m_listGetItemEffect.begin(), m_listGetItemEffect.end()):
        pGetItemEffect = *it
        pGetItemEffect.Render()
