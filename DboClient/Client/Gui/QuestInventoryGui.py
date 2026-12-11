# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestInventoryGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/QuestInventoryGui.cpp` (630 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from QuestInventoryGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlInventory import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobQuestItem import *  # noqa: F403 (it is fine)
from NtlSobQuestItemAttr import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)

# Dbo
from DboDef import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from PopupManager import *  # noqa: F403 (it is fine)
from QuestListGui import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

from GUISoundDefine import *  # noqa: F403 (it is fine)

def __init__(self, arg1):
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    m_pNextInvenBtn = None
    m_pPrevInvenBtn = None
    m_pInvenInfo = None

    m_nLSelectedSlotIdx = -1
    m_nRSelectedSlotIdx = -1
    m_nMouseOnIdx = -1
    m_nPushDownIdx = -1

    m_nInvenPage = 0

    m_nShowFocus = -1
    m_nShowPickedUp = -1

    memset( m_pStackNum, 0, len( m_pStackNum ) )

    m_pQuestListGui = None

def Create(self, pQuestListGui) -> "RwBool":
    NTL_FUNCTION( "CQuestInventoryGui::Create" )

    m_pQuestListGui = pQuestListGui
    m_pBack = (gui.CDialog*)pQuestListGui.GetComponent( "dlgInven" )

    m_pbtnDiscard = (gui.CButton*)pQuestListGui.GetComponent( "btnDiscard" )
    m_pNextInvenBtn = (gui.CButton*)pQuestListGui.GetComponent( "btnNextInven" )
    m_pPrevInvenBtn = (gui.CButton*)pQuestListGui.GetComponent( "btnPrevInven" )
    m_pInvenInfo = (gui.CStaticBox*)pQuestListGui.GetComponent( "stbInvenInfo" )

    m_pNextInvenBtn.SetToolTip( str( GetDisplayStringManager().GetString( "DST_QUEST_NEXT_INVENTORY" ) ) )
    m_pPrevInvenBtn.SetToolTip( str( GetDisplayStringManager().GetString( "DST_QUEST_PREV_INVENTORY" ) ) )
    m_pbtnDiscard.SetToolTip( str( GetDisplayStringManager().GetString( "DST_DISCARD_BTN" ) ) )

    m_slotMouseDown = m_pBack.SigMouseDown().Connect( self, CQuestInventoryGui.OnMouseDown )
    m_slotMouseUp = m_pBack.SigMouseUp().Connect( self, CQuestInventoryGui.OnMouseUp )
    m_slotMouseMove = m_pBack.SigMouseMove().Connect( self, CQuestInventoryGui.OnMouseMove )
    m_slotMouseOut = m_pBack.SigMouseLeave().Connect( self, CQuestInventoryGui.OnMouseOut )
    m_slotPaint = m_pBack.SigPaint().Connect( self, CQuestInventoryGui.OnPaint )
    m_slotMove = m_pBack.SigMove().Connect( self, CQuestInventoryGui.OnMove )
    m_slotClickNextInven= m_pNextInvenBtn.SigClicked().Connect( self, CQuestInventoryGui.OnNextInvenBtnClick )
    m_slotClickPrevInven= m_pPrevInvenBtn.SigClicked().Connect( self, CQuestInventoryGui.OnPrevInvenBtnClick )
    m_slotClickDiscardButton = m_pbtnDiscard.SigClicked().Connect( self, CQuestInventoryGui.OnClickDiscardButton )

    SetSlotRectHardCode()
    UpdateInvenInfo()

    m_pbtnDiscard.Raise()  # raise so the button is click-able

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    ClearInventory()

def UpdateData(self, arg1) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pInventory = pAvatar.GetQuestInventory()

    for i in range(0, QUESTINVENTORY_MAXCOL):
        pItem = GetQuestItemFromIdx( i )

        if pItem:
            m_surSlot[i].SetTexture( (gui.CTexture*)pItem.GetIcon().GetImage() )
            pItemAttr = CNtlSobQuestItemAttr( pItem.GetSobAttr() )
            nStackNumber = pItemAttr.GetStackNum()

            if nStackNumber > 0:
                if m_pStackNum[i]:
                    m_pStackNum[i].SetText( nStackNumber )
                else:
                    CreateStackNumber( i, nStackNumber )
            else:
                if m_pStackNum[i]:
                    DeleteStackNumber( i )
        else:
            ClearInventorySlot( i, m_nInvenPage )

    if m_nMouseOnIdx >= 0 and GetInfoWndManager().GetInfoWndState() == CInfoWndManager.INFOWND_QUESTITEM:
        pItem = pInventory.GetQuestItemFromIdx( m_nMouseOnIdx )

        if pItem:
            rtScreen = m_pBack.GetScreenRect()
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_QUESTITEM, m_rtSlot[m_nMouseOnIdx].left + rtScreen.left, m_rtSlot[m_nMouseOnIdx].top + rtScreen.top, pItem, DIALOG_QUESTLIST )
        else:
            GetInfoWndManager().ShowInfoWindow( False )

def ClearInventory(self, arg1) -> "VOID":
    for i in range(0, QUESTINVENTORY_MAXROW):
        for j in range(0, QUESTINVENTORY_MAXCOL):
            ClearInventorySlot( j, i )

def ClearInventorySlot(self, nSlotIdx, nRow) -> "VOID":
    NTL_ASSERT( nSlotIdx >= 0 and nSlotIdx < QUESTINVENTORY_MAXCOL, "CQuestInventoryGui::ClearInventorySlot : Invalid Col Index" )
    NTL_ASSERT( nRow >= 0 and nRow < QUESTINVENTORY_MAXROW, "CQuestInventoryGui::ClearInventorySlot : Invalid Row Index" )

    if m_nInvenPage == nRow:
        m_surSlot[nSlotIdx].SetTexture( (gui.CTexture*)None )
        DeleteStackNumber( nSlotIdx )

    m_surDisable[nSlotIdx][nRow].Show( False )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventSobInfoUpdate:
        pData = SNtlEventSobInfoUpdate( msg.pData )
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            return

        if pData.hSerialId != pAvatar.GetSerialID():
            return

        if pData.uiUpdateType & EVENT_AIUT_QUESTITEM:
            UpdateData()
    elif msg.Id == g_EventPickedUpHide:
        nPlace = msg.pData
        if nPlace != PLACE_QUESTBAG:
            return

        ShowPickedUp( False )
    elif msg.Id == g_EventEnableItemIcon:
        pData = SDboEventEnableItemIcon( msg.pData )

        if pData.ePlace != PLACE_QUESTBAG:
            return

        ShowDisable( not pData.bEnable, pData.uiSlotIdx )
    elif msg.Id == g_EventGameServerChangeOut:
        ClearInventory()

def CreateStackNumber(self, nSlotIdx, nValue) -> "RwBool":
    NTL_FUNCTION( "CQuestInventoryGui::CreateStackNubmer" )

    rect: "CRectangle" = None
    rect.SetRect( m_rtSlot[nSlotIdx].left, m_rtSlot[nSlotIdx].bottom - DBOGUI_STACKNUM_HEIGHT, m_rtSlot[nSlotIdx].left + DBOGUI_STACKNUM_WIDTH, m_rtSlot[nSlotIdx].bottom )
    m_pStackNum[nSlotIdx] = NTL_NEW gui.CStaticBox( rect, m_pBack, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN )
    if not m_pStackNum[nSlotIdx]:
        NTL_RETURN( False )

    m_pStackNum[nSlotIdx].CreateFontStd( DBOGUI_STACKNUM_FONT, DBOGUI_STACKNUM_FONTHEIGHT, DBOGUI_STACKNUM_FONTATTR )
    m_pStackNum[nSlotIdx].SetEffectMode( DBOGUI_STACKNUM_FONTEFFECTMODE )
    m_pStackNum[nSlotIdx].SetText( nValue )
    m_pStackNum[nSlotIdx].Enable( False )

    NTL_RETURN( True )

def DeleteStackNumber(self, nSlotIdx) -> "VOID":
    if m_pStackNum[nSlotIdx]:
        NTL_DELETE( m_pStackNum[nSlotIdx] )

def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pBack.GetScreenRect()

    for i in range(0, QUESTINVENTORY_MAXCOL):
        nCol = i % 5
        nRow = i / 5

        m_rtSlot[i].left = nCol * 40 + 13
        m_rtSlot[i].top = nRow * 38 + 7
        m_rtSlot[i].right = m_rtSlot[i].left + DBOGUI_ICON_SIZE
        m_rtSlot[i].bottom = m_rtSlot[i].top + DBOGUI_ICON_SIZE

        m_surSlot[i].SetRectWH( rtScreen.left + m_rtSlot[i].left, rtScreen.top + m_rtSlot[i].top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )

        for j in range(0, QUESTINVENTORY_MAXROW):
            m_surDisable[i][j].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotDisableEffect" ) )
            m_surDisable[i][j].SetRectWH( m_rtSlot[i].left, m_rtSlot[i].top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )
            m_surDisable[i][j].Show( False )

    m_surFocusSlot.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )
    m_surFocusSlot.SetRectWH( 0, 0, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )
    m_surPickedUp.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )

def ClickEffect(self, bPush, nSlotIdx=-1 */) -> "VOID":
    rtScreen = m_pBack.GetScreenRect()

    if bPush:
        m_surSlot[nSlotIdx].SetRect( rtScreen.left + m_rtSlot[nSlotIdx].left + ICONPUSH_SIZEDIFF, rtScreen.top + m_rtSlot[nSlotIdx].top + ICONPUSH_SIZEDIFF, rtScreen.left + m_rtSlot[nSlotIdx].right - ICONPUSH_SIZEDIFF, rtScreen.top + m_rtSlot[nSlotIdx].bottom - ICONPUSH_SIZEDIFF )
    elif m_nPushDownIdx >= 0:
        m_surSlot[m_nPushDownIdx].SetRect( rtScreen.left + m_rtSlot[m_nPushDownIdx].left, rtScreen.top + m_rtSlot[m_nPushDownIdx].top, rtScreen.left + m_rtSlot[m_nPushDownIdx].right, rtScreen.top + m_rtSlot[m_nPushDownIdx].bottom )

    m_nPushDownIdx = nSlotIdx

def ShowPickedUp(self, bShow, nSlotIdx=-1 */) -> "VOID":
    if bShow:
        rtScreen = m_pBack.GetScreenRect()

        m_nShowPickedUp = GetQuestItemIdxFromIdx( nSlotIdx )
        m_surPickedUp.SetPosition( m_rtSlot[nSlotIdx].left + rtScreen.left, m_rtSlot[nSlotIdx].top + rtScreen.top )
    else:
        m_nShowPickedUp = -1

def ShowFocus(self, bShow, nSlotIdx=-1 */) -> "VOID":
    if bShow:
        rtScreen = m_pBack.GetScreenRect()

        m_nShowFocus = nSlotIdx
        m_surFocusSlot.SetPosition( m_rtSlot[nSlotIdx].left + rtScreen.left, m_rtSlot[nSlotIdx].top + rtScreen.top )
    else:
        m_nShowFocus = nSlotIdx

def ShowDisable(self, bShow, nSlotIdx) -> "VOID":
    nRow = nSlotIdx / QUESTINVENTORY_MAXCOL
    nCol = nSlotIdx % QUESTINVENTORY_MAXCOL

    m_surDisable[nCol][nRow].Show( bShow )

def GetChildSlotIdx(self, nX, nY) -> "RwInt32":
    for i in range(0, QUESTINVENTORY_MAXCOL):
        if m_rtSlot[i].PtInRect( nX, nY ):
            return i

    return -1

def IsEnablePickUp(self, nSlotIdx) -> "RwBool":
    if nSlotIdx < 0 or nSlotIdx >= QUESTINVENTORY_MAXCOL:
        return False

    if m_surDisable[nSlotIdx][m_nInvenPage].IsShow():
        return False

    if not GetIconMoveManager().IsEnable():
        return False

    pItem = GetQuestItemFromIdx( nSlotIdx )

    if pItem:
        return True

    return False

def IsEnablePutDown(self, nSlotIdx) -> "RwBool":
    if nSlotIdx < 0 or nSlotIdx >= QUESTINVENTORY_MAXCOL:
        return False

    if m_surDisable[nSlotIdx][m_nInvenPage].IsShow():
        return False

    return True

def UpdateInvenInfo(self, arg1) -> "VOID":
    m_pInvenInfo.Format( "%d / %d", m_nInvenPage + 1, QUESTINVENTORY_MAXROW )

    if m_nInvenPage <= 0:
        m_pPrevInvenBtn.ClickEnable( False )
    else:
        m_pPrevInvenBtn.ClickEnable( True )

    if m_nInvenPage + 1 >= QUESTINVENTORY_MAXROW:
        m_pNextInvenBtn.ClickEnable( False )
    else:
        m_pNextInvenBtn.ClickEnable( True )


def GetQuestItemFromIdx(self, nIdx) -> "CNtlSobQuestItem":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return None

    return pAvatar.GetQuestInventory().GetQuestItemFromIdx(GetQuestItemIdxFromIdx(nIdx) )

def GetQuestItemSerialFromIdx(self, nIdx) -> "RwUInt32":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return None

    return pAvatar.GetQuestInventory().GetQuestItemSerial( GetQuestItemIdxFromIdx( nIdx ) )

def GetQuestItemIdxFromIdx(self, nIdx) -> "RwInt32":
    return nIdx + ( m_nInvenPage * QUESTINVENTORY_MAXCOL )

def GetCurrentPageFromIdx(self, nIdx) -> "RwInt32":
    if nIdx < 0:
        return -1

    return nIdx / QUESTINVENTORY_MAXCOL

def OnMouseDown(self, key) -> "VOID":
    nClickIdx = GetChildSlotIdx( key.m_fX, key.m_fY )

    if nClickIdx >= 0 and not GetIconMoveManager().IsActive():
        ClickEffect( True, nClickIdx )

    if key.m_nID == UD_LEFT_BUTTON:
        if GetIconMoveManager().IsActive():
            if IsEnablePutDown( nClickIdx ):
                m_nLSelectedSlotIdx = nClickIdx
        else:
            if IsEnablePickUp( nClickIdx ):
                m_nLSelectedSlotIdx = nClickIdx
    elif key.m_nID == UD_RIGHT_BUTTON:
        if not GetIconMoveManager().IsActive():
            m_nRSelectedSlotIdx = nClickIdx

    m_pBack.CaptureMouse()

    if m_nLSelectedSlotIdx >= 0 and m_nRSelectedSlotIdx >= 0:
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        ClickEffect( False )
        m_pBack.ReleaseMouse()

def OnMouseUp(self, key) -> "VOID":
    nSlotIdx = GetChildSlotIdx( key.m_fX, key.m_fY )
    ClickEffect( False )

    m_pBack.ReleaseMouse()

    if nSlotIdx < 0 or not m_pBack.IsVisibleTruly():
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        return

    if key.m_nID == UD_LEFT_BUTTON:
        if nSlotIdx == m_nLSelectedSlotIdx:
            if GetIconMoveManager().IsActive():
                GetIconMoveManager().IconMovePutDown( PLACE_QUESTBAG, INVALID_SERIAL_ID, GetQuestItemIdxFromIdx( nSlotIdx ) )
            else:
                pItem = GetQuestItemFromIdx( nSlotIdx )
                if pItem:
                    if GetIconMoveManager().IconMovePickUp( pItem.GetSerialID(), PLACE_QUESTBAG, GetQuestItemIdxFromIdx( nSlotIdx ), 0, pItem.GetIcon().GetImage() ):
                        ShowPickedUp( True, nSlotIdx )

        m_nLSelectedSlotIdx = -1
    elif key.m_nID == UD_RIGHT_BUTTON:
        #if( nSlotIdx == m_nRSelectedSlotIdx )
        #{
        #	CRectangle rtScreen = m_pBack->GetScreenRect();
        #	SERIAL_HANDLE hSerial = GetQuestItemSerialFromIdx( nSlotIdx );
        #	CDboEventGenerator::IconPopupShow( TRUE, hSerial, PLACE_QUESTBAG, GetQuestItemIdxFromIdx( nSlotIdx ), m_rtSlot[nSlotIdx].left + rtScreen.left, m_rtSlot[nSlotIdx].top + rtScreen.top );
        #}

        m_nRSelectedSlotIdx = -1

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    nMouseOnIdx = GetChildSlotIdx( nXPos, nYPos )

    if nMouseOnIdx >= 0:
        ShowFocus( True, nMouseOnIdx )

        if m_nMouseOnIdx != nMouseOnIdx:
            pItem = GetQuestItemFromIdx( nMouseOnIdx )

            if pItem:
                rtScreen = m_pBack.GetScreenRect()
                pAttr = CNtlSobQuestItemAttr( pItem.GetSobAttr() )

                GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_QUESTITEM, m_rtSlot[nMouseOnIdx].left + rtScreen.left, m_rtSlot[nMouseOnIdx].top + rtScreen.top, pAttr.GetQuestItemTbl(), DIALOG_QUESTLIST )
                m_nMouseOnIdx = nMouseOnIdx

            if nMouseOnIdx == m_nPushDownIdx:
                ClickEffect( True, nMouseOnIdx )
            elif m_nPushDownIdx >= 0:
                ClickEffect( False )
    else:
        ShowFocus( False )

        if m_nMouseOnIdx >= 0:
            GetInfoWndManager().ShowInfoWindow( False )
            if m_nPushDownIdx >= 0:
                ClickEffect( False )
            m_nMouseOnIdx = -1

def OnMouseOut(self, pComonent) -> "VOID":
    ShowFocus( False )

    if m_nMouseOnIdx >= 0:
        GetInfoWndManager().ShowInfoWindow( False )

        if m_nPushDownIdx >= 0:
            ClickEffect( False )
        m_nMouseOnIdx = -1

def OnPaint(self, arg1) -> "VOID":
    for i in range(0, QUESTINVENTORY_MAXCOL):
        if m_surSlot[i].GetTexture():
            m_surSlot[i].Render()

        m_surDisable[i][m_nInvenPage].Render()

    if GetCurrentPageFromIdx( m_nShowPickedUp ) == m_nInvenPage:
        m_surPickedUp.Render()

    if m_nShowFocus >= 0:
        m_surFocusSlot.Render()

def OnMove(self, nXPos, nYPos) -> "VOID":
    rtScreen = m_pBack.GetScreenRect()
    rect: "CRectangle" = None

    for i in range(0, QUESTINVENTORY_MAXCOL):
        m_surSlot[i].SetPosition( rtScreen.left + m_rtSlot[i].left, rtScreen.top + m_rtSlot[i].top )

        for j in range(0, QUESTINVENTORY_MAXROW):
            m_surDisable[i][j].SetPosition( rtScreen.left + m_rtSlot[i].left, rtScreen.top + m_rtSlot[i].top )

    if m_nShowPickedUp >= 0:
        m_surPickedUp.SetPosition( rtScreen.left + m_rtSlot[GetQuestItemIdxFromIdx( m_nShowPickedUp )].left, rtScreen.top + m_rtSlot[GetQuestItemIdxFromIdx(m_nShowPickedUp)].top )

    if m_nShowFocus >= 0:
        m_surFocusSlot.SetPosition( rtScreen.left + m_rtSlot[m_nShowFocus].left, rtScreen.top + m_rtSlot[m_nShowFocus].top )


def OnNextInvenBtnClick(self, pComponent) -> "VOID":
    if m_nInvenPage += 1 >= QUESTINVENTORY_MAXROW:
        m_nInvenPage = QUESTINVENTORY_MAXROW - 1

    UpdateData()
    UpdateInvenInfo()

def OnPrevInvenBtnClick(self, pComponent) -> "VOID":
    if m_nInvenPage -= 1 < 0:
        m_nInvenPage = 0

    UpdateData()
    UpdateInvenInfo()

def OnClickDiscardButton(self, pComponent) -> "VOID":
    Logic_ItemDropConfirmProc()
