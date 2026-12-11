# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TerritoryNotifyGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TerritoryNotifyGui.cpp` (284 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TerritoryNotifyGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# table
from TableContainer import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)

# Dbo
from GuiFunctor import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)


TERRITORY_NOTIFY_MAX_ALPHA = 255
TERRITORY_NOTIFY_MIN_ALPHA = 0
TERRITORY_NOTIFY_TIME_FADEIN = 1.0
TERRITORY_NOTIFY_TIME_SHOW = 4.0
TERRITORY_NOTIFY_TIME_FADEOUT = 1.0
TERRITORY_NOTIFY_COLOR_ZONE = RGB( 180, 238, 255 )
TERRITORY_NOTIFY_COLOR_SECTOR = RGB( 180, 238, 255 )
TERRITORY_NOTIFY_COLOR_FINISH = RGB( 243, 106, 124 )
TERRITORY_NOTIFY_ZONE_FONT = 0
TERRITORY_NOTIFY_SECTOR_FONT = 1
TERRITORY_NOTIFY_SHADOW_COLOR = RGB( 0, 0, 0 )
TERRITORY_NOTIFY_SHADOW_OFFSET = 1
##define TERRITORY_NOTIFY_YPOS_RATE		0.319f
TERRITORY_NOTIFY_YPOS_RATE = 0.345

def __init__(self, arg1):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    m_pmdbNotifyText = None
    m_fCurrentTime = 0.0
    m_uiNextMapIndex = INVALID_TBLIDX

    SetUpdateState( NONE )

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CTerritoryNotifyGui::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\TerritoryNotify.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( CNtlPLGuiManager.GetInstance().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pThis.SetPriority(dDIALOGPRIORITY_NOTIFY)

    m_pmdbNotifyText = (gui.CMDStaticBox*)GetComponent( "mdbText" )

    Show( False )

    LinkMsg( NPEI_IS_MAPNAME_CHANGE, 0 )
    LinkMsg( g_EventSobServerUpdateState, 0 )
    LinkMsg( g_EventResize, 0 )

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "TerritoryNotifyGui::Destroy" )

    UnLinkMsg( NPEI_IS_MAPNAME_CHANGE )
    UnLinkMsg( g_EventSobServerUpdateState )
    UnLinkMsg( g_EventResize )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    m_fCurrentTime += fElapsed

    (self.*StateUpdate)()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == NPEI_IS_MAPNAME_CHANGE:
        pData = sNTL_EVENT_MAPNAME( msg.pData )
        tblidx = *( pData )

        pText = API_GetTableContainer().GetTextAllTable().GetMapNameTbl()

        str strZoneName, strSectorName
        RwBool bShowZoneName, bShowSectorName

        if pText.GetText( tblidx, strZoneName ):
            bShowZoneName = pText.GetZoneName( tblidx, strZoneName )
            bShowSectorName = pText.GetSectorName( tblidx, strSectorName )

            if strZoneName == m_strOldZoneName and strSectorName == m_strOldSectorName:
                return

            if not bShowZoneName:
                return

            m_strOldZoneName = strZoneName
            m_strOldSectorName = strSectorName
        else:
            bShowSectorName = False

        m_pmdbNotifyText.SetAlpha( TERRITORY_NOTIFY_MIN_ALPHA )
        m_pmdbNotifyText.Clear()
        m_pmdbNotifyText.SetItem( strZoneName.c_str(), "ZoneName", TERRITORY_NOTIFY_ZONE_FONT, COMP_TEXT_CENTER, TERRITORY_NOTIFY_COLOR_ZONE, TERRITORY_NOTIFY_SHADOW_COLOR, TE_OUTLINE, TERRITORY_NOTIFY_SHADOW_OFFSET )
        if bShowSectorName:
            m_pmdbNotifyText.SetItem( strSectorName.c_str(), "SectorName", TERRITORY_NOTIFY_SECTOR_FONT, COMP_TEXT_CENTER, TERRITORY_NOTIFY_COLOR_SECTOR, TERRITORY_NOTIFY_SHADOW_COLOR, TE_OUTLINE, TERRITORY_NOTIFY_SHADOW_OFFSET )
        m_pmdbNotifyText.DrawItem()

        GetNtlGuiManager().AddUpdateFunc( self )
        Show( True )
        SetUpdateState( FADE_IN )

        Logic_PlayGUISound(GSD_SYSTEM_TERRAIN_NOTIFY)

        # 위치는 다시 지정해야한다.
        SetPosition( CRectangle( 0, 0, m_pmdbNotifyText.GetWidth(), m_pmdbNotifyText.GetHeight() ) )
        PositionAlign( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )
    elif msg.Id == g_EventSobServerUpdateState:
        # maybe change the following to CBossNotifyGui::HandleEvents

        pData = SNtlEventSobServerUpdateState( msg.pData )

        if not pData.pState:
            return

        if pData.pState.sCharStateBase.byStateID != CHARSTATE_FAINTING:
            return

        pSob = GetNtlSobManager().GetSobObject(pData.hSerialId)
        if not pSob:
            NTL_ASSERT(False, "CTerritoryNotifyGui::HandleEvents, Not exist sob object of handle : " << pData.hSerialId)
            return

        if pSob.GetClassID() != SLCLASS_MONSTER:
            return

        pSobMonsterAttr = CNtlSobMonsterAttr( pSob.GetSobAttr() )
        pMOB_TBLDAT = pSobMonsterAttr.GetMobTbl()

        # disable by daneos.. might need to do
        if pMOB_TBLDAT.byGrade != MOB_GRADE_HERO:
            return

        pMobTextTable = API_GetTableContainer().GetTextAllTable().GetMobTbl()
        pNameData = sTEXT_TBLDAT( pMobTextTable.FindData(pMOB_TBLDAT.Name) )
        if not pNameData:
            return

        Logic_PlayGUISound(GSD_FINISH_HERO_MOB)

        awcBuffer = L""
        swprintf_s(awcBuffer, 256 , GetDisplayStringManager().GetString("DST_FINISHED_MONSTER"), pNameData.wstrText.c_str())

        m_pmdbNotifyText.SetAlpha( TERRITORY_NOTIFY_MIN_ALPHA )
        m_pmdbNotifyText.Clear()
        m_pmdbNotifyText.SetItem( awcBuffer, "text", TERRITORY_NOTIFY_ZONE_FONT, COMP_TEXT_CENTER, TERRITORY_NOTIFY_COLOR_FINISH, TERRITORY_NOTIFY_SHADOW_COLOR, TE_SHADOW, TERRITORY_NOTIFY_SHADOW_OFFSET )
        m_pmdbNotifyText.DrawItem()

        GetNtlGuiManager().AddUpdateFunc( self )
        Show( True )
        SetUpdateState( FADE_IN )

        # 위치는 다시 지정해야한다.
        SetPosition( CRectangle( 0, 0, m_pmdbNotifyText.GetWidth(), m_pmdbNotifyText.GetHeight() ) )
        PositionAlign( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )
    elif msg.Id == g_EventResize:
        pPacket = SNtlPLEventResize( msg.pData )
        PositionAlign( pPacket.iWidht, pPacket.iHeight )

def Update_None(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this


def Update_FadeIn(self, arg1) -> "VOID":
    if m_fCurrentTime >= TERRITORY_NOTIFY_TIME_FADEIN:
        m_pmdbNotifyText.SetAlpha( TERRITORY_NOTIFY_MAX_ALPHA )
        SetUpdateState( SHOW )
        return

    byAlpha = ( gui.GetResultLineInterpolation( m_fCurrentTime, TERRITORY_NOTIFY_TIME_FADEIN, TERRITORY_NOTIFY_MIN_ALPHA, TERRITORY_NOTIFY_MAX_ALPHA ) )
    m_pmdbNotifyText.SetAlpha( byAlpha )

def Update_Show(self, arg1) -> "VOID":
    if m_fCurrentTime >= TERRITORY_NOTIFY_TIME_SHOW:
        SetUpdateState( FADE_OUT )

def Update_FadeOut(self, arg1) -> "VOID":
    if m_fCurrentTime >= TERRITORY_NOTIFY_TIME_FADEOUT:
        m_pmdbNotifyText.SetAlpha( TERRITORY_NOTIFY_MIN_ALPHA )
        SetUpdateState( NONE )
        Show( False )
        GetNtlGuiManager().RemoveUpdateFunc( self )
        return

    byAlpha = ( gui.GetResultLineInterpolation( m_fCurrentTime, TERRITORY_NOTIFY_TIME_FADEOUT, TERRITORY_NOTIFY_MAX_ALPHA, TERRITORY_NOTIFY_MIN_ALPHA ) )
    m_pmdbNotifyText.SetAlpha( byAlpha )

def SetUpdateState(self, eState) -> "VOID":
    m_eState = eState
    m_fCurrentTime = 0.0

    match eState:
        case NONE:
            StateUpdate = CTerritoryNotifyGui.Update_None
            break
        case FADE_IN:
            StateUpdate = CTerritoryNotifyGui.Update_FadeIn
            break
        case SHOW:
            StateUpdate = CTerritoryNotifyGui.Update_Show
            break
        case FADE_OUT:
            StateUpdate = CTerritoryNotifyGui.Update_FadeOut
            break

def PositionAlign(self, nScreenWidth, nScreenHeight) -> "VOID":
    m_pThis.SetPosition( ( ( nScreenWidth - m_pThis.GetWidth() ) / 2 ), ( nScreenHeight * GetDboGlobal().GetDBOUIConfig().GetNotifyConfig().fTerritoryNotify_YPosRate ) )
