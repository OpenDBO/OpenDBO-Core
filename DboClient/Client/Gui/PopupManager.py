# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PopupManager.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/PopupManager.cpp` (216 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from PopupManager import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)

# Dbo
from PopupMenuGui import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)

CPopupManager* CPopupManager.m_pInstance = None


def __init__(self, arg1):
    memset( m_apPopup, 0, len( m_apPopup ) )
    m_eShowedPopupPlace = PLACE_NONE

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CPopupManager::CreateInstance" )

    if not m_pInstance:
        m_pInstance = NTL_NEW CPopupManager
        NTL_ASSERT( m_pInstance, "CPopupManager::CreateInstance : Instance Allocate Fail" )

        m_pInstance.m_apPopup[ICON_POPUP] = NTL_NEW CIconPopupGui( "PopupMenu" )
        NTL_ASSERT( m_pInstance.m_apPopup[ICON_POPUP], "CPopupManager::CreateInstance : Popup Allocate Fail" )
        if not m_pInstance.m_apPopup[ICON_POPUP].Create():
            m_pInstance.m_apPopup[ICON_POPUP].Destroy()
            NTL_DELETE( m_pInstance.m_apPopup[ICON_POPUP] )
            NTL_RETURN( False )
        CNtlPLGuiManager.GetInstance().AddGui( m_pInstance.m_apPopup[ICON_POPUP] )

        m_pInstance.m_apPopup[CALC_POPUP] = NTL_NEW CCalcPopupGui( "CalcPopup" )
        NTL_ASSERT( m_pInstance.m_apPopup[CALC_POPUP], "CPopupManager::CreateInstance : Popup Allocate Fail" )
        if not m_pInstance.m_apPopup[CALC_POPUP].Create():
            m_pInstance.m_apPopup[CALC_POPUP].Destroy()
            NTL_DELETE( m_pInstance.m_apPopup[CALC_POPUP] )
            NTL_RETURN( False )
        CNtlPLGuiManager.GetInstance().AddGui( m_pInstance.m_apPopup[CALC_POPUP] )

        m_pInstance.LinkEvent()

    NTL_RETURN( True )

def DeleteInstance(self, arg1) -> "VOID":
    if m_pInstance:
        m_pInstance.UnLinkEvent()

        if m_pInstance.m_apPopup[ICON_POPUP]:
            CNtlPLGuiManager.GetInstance().RemoveGui( m_pInstance.m_apPopup[ICON_POPUP] )
            m_pInstance.m_apPopup[ICON_POPUP].Destroy()
            NTL_DELETE( m_pInstance.m_apPopup[ICON_POPUP] )

        if m_pInstance.m_apPopup[CALC_POPUP]:
            CNtlPLGuiManager.GetInstance().RemoveGui( m_pInstance.m_apPopup[CALC_POPUP] )
            m_pInstance.m_apPopup[CALC_POPUP].Destroy()
            NTL_DELETE( m_pInstance.m_apPopup[CALC_POPUP] )

        NTL_DELETE( m_pInstance )

def GetInstance(self, arg1) -> "CPopupManager":
    return m_pInstance

def IsVisiblePopupGui(self, arg1) -> "RwBool":
    for i in range(0, NUM_POPUPGUI):
        if m_apPopup[i].IsShow():
            return True

    return False

def IsVisiblePopupGui(self, ePlace) -> "RwBool":
    if ePlace == m_eShowedPopupPlace:
        for i in range(0, NUM_POPUPGUI):
            if m_apPopup[i].IsShow():
                return True

    return False

def AllPopupClose(self, arg1) -> "VOID":
    for i in range(0, NUM_POPUPGUI):
        if m_apPopup[i]:
            m_apPopup[i].Show( False )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventIconPopupShow:
        pData = SDboEventIconPopupShow( msg.pData )
        if pData.bShow:
            m_eShowedPopupPlace = pData.nSrcPlace
            m_Pos.SetPos( pData.nXPos, pData.nYPos )
            GetInfoWndManager().ShowInfoWindow( False )

            m_apPopup[ICON_POPUP].Show( True )
            m_apPopup[CALC_POPUP].Show( False )

            m_apPopup[ICON_POPUP].ShowEvent( msg )
        else:
            if pData.nSrcPlace == m_eShowedPopupPlace or pData.nSrcPlace == PLACE_NONE:
                m_apPopup[ICON_POPUP].Show( False )
                m_eShowedPopupPlace = PLACE_NONE
    elif msg.Id == g_EventCalcPopupShow:
        pData = SDboEventCalcPopupShow( msg.pData )
        if pData.bShow:
            m_eShowedPopupPlace = pData.nSrcPlace
            m_Pos.SetPos( pData.nXPos, pData.nYPos )
            GetInfoWndManager().ShowInfoWindow( False )

            m_apPopup[ICON_POPUP].Show( False )
            m_apPopup[CALC_POPUP].Show( True )

            m_apPopup[CALC_POPUP].ShowEvent( msg )
        else:
            if pData.nSrcPlace == m_eShowedPopupPlace or pData.nSrcPlace == PLACE_NONE:
                m_apPopup[CALC_POPUP].Show( False )
                m_eShowedPopupPlace = PLACE_NONE
    elif msg.Id == g_EventPartyShareTargetNfy:
        if m_apPopup[ICON_POPUP].IsShow() and m_eShowedPopupPlace == PLACE_SUB_TARGETUI:
            Data: "SDboEventIconPopupShow" = None
            Data.bShow = True
            Data.nSrcPlace = PLACE_SUB_TARGETUI
            Data.uiSerial = m_apPopup[ICON_POPUP].GetSerial()
            Data.nXPos = m_Pos.x
            Data.nYPos = m_Pos.y
            Data.nSrcSlotIdx = -1

            msgShow: "RWS.CMsg" = None
            msgShow.Id = g_EventIconPopupShow
            msgShow.pData = Data

            m_apPopup[ICON_POPUP].ShowEvent( msgShow )

def LinkEvent(self, arg1) -> "VOID":
    # Event Link
    LinkMsg( g_EventIconPopupShow )
    LinkMsg( g_EventCalcPopupShow )
    LinkMsg( g_EventPartyShareTargetNfy, 0, 0x6000 )

def UnLinkEvent(self, arg1) -> "VOID":
    # Event Unlink
    UnLinkMsg( g_EventIconPopupShow )
    UnLinkMsg( g_EventCalcPopupShow )
    UnLinkMsg( g_EventPartyShareTargetNfy )
