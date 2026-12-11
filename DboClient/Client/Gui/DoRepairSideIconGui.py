# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DoRepairSideIconGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DoRepairSideIconGui.cpp` (265 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DoRepairSideIconGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)

# Sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# client
from DboGlobal import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

flagDoRepairState = DOREPAIR_STATE_NONE

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideIconBase( pName ), m_pbtnIcon( NULL )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CDoRepairSideIconGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\DoRepairSide.srf", "gui\\DoRepairSideIcon.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pbtnIcon = (gui.CButton*)GetComponent( "btnIcon" )

    m_slotIconButtonClicked = m_pbtnIcon.SigClicked().Connect( self, CDoRepairSideIconGui.OnIconButtonClicked )
    m_slotPaint = m_pbtnIcon.SigPaint().Connect( self, CDoRepairSideIconGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CDoRepairSideIconGui.OnMove )

    # FlickEffect
    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "DoRepairSide.srf", "srfDoRepairSideIconPulse" )
    m_feEffect.SetSurface( surface )
    m_feEffect.SetTime( 0.0, 0.5 )
    m_feEffect.SetAlpha( 0, 255 )

    LinkMsg( g_EventSobInfoUpdate, 0 )

    Show( False )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg( g_EventSobInfoUpdate )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsedTime) -> "VOID":
    m_feEffect.Update( fElapsedTime )

def OnSideViewClosed(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this


def HandleEvents(self, msg) -> "VOID":
    # Equip 정보
    if msg.Id == g_EventSobInfoUpdate:
        pUpdate = SNtlEventSobInfoUpdate( msg.pData )

        if pUpdate.hSerialId != GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            return

        if pUpdate.uiUpdateType & EVENT_AIUT_ITEM:
            bNeedToOpen = False
            flagDoRepairState = DOREPAIR_STATE_NONE

            for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
                hEquipSerial = GetNtlSLGlobal().GetSobAvatar().GetInventory().GetEquipItem( i )

                if hEquipSerial != INVALID_SERIAL_ID:
                    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hEquipSerial ) )
                    pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

                    if pItemAttr.GetDur() / pItemAttr.GetMaxDur() <= ITEM_DURATION_WARNING:
                        bNeedToOpen = True
                        flagDoRepairState |= DOREPAIR_STATE_FIX

                    if pItemAttr.IsExpired():
                        bNeedToOpen = True
                        flagDoRepairState |= DOREPAIR_STATE_EXTEND

            if bNeedToOpen:
                if not m_pThis.IsVisible():
                    if m_feEffect.IsWork() == False:
                        Logic_PlayGUISound(GSD_SYSTEM_WINDOW_ALREAT)

                    Show( True )
                    GetNtlGuiManager().AddUpdateFunc( self )
                    m_feEffect.StartProc( True )
            else:
                if m_pThis.IsVisible():
                    Show( False )
                    GetNtlGuiManager().RemoveUpdateFunc( self )
                    m_feEffect.EndProc()

def OnIconButtonClicked(self, pComponent) -> "VOID":
    CSideIconGui.GetInstance().OpenSideView( self, SIDEVIEW_DOREPAIR, None )

def OnPaint(self, arg1) -> "VOID":
    m_feEffect.Render()

def OnMove(self, nOldX, nOldY) -> "VOID":
    rect = m_pThis.GetScreenRect()

    RwInt32 nCenterX, nCenterY
    surface = m_feEffect.GetSurface()
    surface.m_Original.rtRect.GetCenterPosition( nCenterX, nCenterY )
    m_feEffect.SetCenterPos( rect.left + nCenterX, rect.top + nCenterY )

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideViewBase( pName ), m_pbtnClose( NULL ), m_pstbInfo( NULL )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CDoRepairSideViewGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\DoRepairSide.srf", "gui\\DoRepairSideView.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pbtnClose = (gui.CButton*)GetComponent( "btnClose" )
    m_pstbInfo = (gui.CStaticBox*)GetComponent( "stbInfo" )

    m_slotClose = m_pbtnClose.SigClicked().Connect( self, CDoRepairSideViewGui.OnClickClose )

    #m_pstbInfo->SetText( GetDisplayStringManager()->GetString( "DST_ITEM_DOFIX_SIDE_TEXT" ) );
    #m_pThis->SetSize( m_pstbInfo->GetWidth() + m_pbtnClose->GetWidth() + 5, m_pstbInfo->GetHeight() + 13 );
    #m_pbtnClose->SetPosition( m_pThis->GetWidth() - 19, 6 );

    Show( False )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def OnPressESC(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnSideViewOpen(self, pData) -> "VOID":
    buf = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]
    bNextLine = False
    m_pstbInfo.Clear()

    if flagDoRepairState & DOREPAIR_STATE_FIX:
        wcscpy_s( buf, GUI_TEXT_BUFFER_SIZE, GetDisplayStringManager().GetString( "DST_ITEM_DOFIX_SIDE_TEXT" ) )
        bNextLine = True

    if flagDoRepairState & DOREPAIR_STATE_EXTEND:
        if bNextLine:
            wcscat_s( buf, GUI_TEXT_BUFFER_SIZE, L"\\n" )
            bNextLine = False

        wcscat_s( buf, GUI_TEXT_BUFFER_SIZE, GetDisplayStringManager().GetString( "DST_ITEM_DOEXTEND_SIDE_TEXT" ) )

    m_pstbInfo.SetText( buf )

    m_pThis.SetSize( m_pstbInfo.GetWidth() + m_pbtnClose.GetWidth() + 5, m_pstbInfo.GetHeight() + 13 )
    m_pbtnClose.SetPosition( m_pThis.GetWidth() - 19, 6 )

    Show( True )

def OnSideViewClose(self, arg1) -> "VOID":
    Show( False )

def OnSideViewLocate(self, rtSideIcon) -> "VOID":
    nWidth = m_pThis.GetWidth()
    nHeight = m_pThis.GetHeight()

    m_pThis.SetPosition( rtSideIcon.right - nWidth, rtSideIcon.top - nHeight )

def OnClickClose(self, pComponent) -> "VOID":
    OnSideViewClose()
