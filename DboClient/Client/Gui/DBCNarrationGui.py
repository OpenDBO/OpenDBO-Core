# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBCNarrationGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DBCNarrationGui.cpp` (321 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DBCNarrationGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlPLCinematicObject import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

from GUISoundDefine import *  # noqa: F403 (it is fine)

CDBCNarrationGui* CDBCNarrationGui.m_pInstance = None

def __init__(self, arg1):
    m_eUIState = STATE_NONE

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    m_pCinematicObject = GetNtlPLCinematicObject()

    m_slotOnMouseDown = m_pCinematicObject.GetDialog().SigMouseDown().Connect( self, CDBCNarrationGui.OnMouseDown )

    m_pCinematicObject.SetBalloonType( CNtlPLCinematicObject.BALLOON_TYPE_NORMAL )

    LinkMsg( g_EventDBCNarration )
    LinkMsg( g_EventESCinNarrationMode )
    LinkMsg( g_EventResetCinematic )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg( g_EventDBCNarration )
    UnLinkMsg( g_EventESCinNarrationMode )
    UnLinkMsg( g_EventResetCinematic )

def StateUpdate(self, uiElapsedTime) -> "INT":
    match m_eUIState:
        case STATE_BEGIN:
            BeginStateDirection()
            break
        case STATE_ING:
            IngStateDirection()
            break
        case STATE_END:
            EndStateDirection()
            break

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventDBCNarration:
        pData = SNtlEventDBCNarration( msg.pData )

        if pData.eNarrationState == SNtlEventDBCNarration.DBC_NARRATION_START:
            CNtlPLEventGenerator.ResetCinematic( SNtlEventResetCinematic.DBCNARRATION )

        SetUIData( pData.pszTextureName, pData.pwszText, pData.eNarrationState )
    elif msg.Id == g_EventESCinNarrationMode:
        if m_eUIState == STATE_ING:
            SetState( STATE_END )
    elif msg.Id == g_EventResetCinematic:
        pData = SNtlEventResetCinematic( msg.pData )

        if pData.eDemandResetObject != SNtlEventResetCinematic.DBCNARRATION:
            if m_eUIState != STATE_NONE:
                SetState( STATE_NONE )
                CNtlSLEventGenerator.DBCNarrationEnd()

def CreateInstance(self, arg1) -> "VOID":
    if not m_pInstance:
        m_pInstance = NTL_NEW CDBCNarrationGui()
        if not m_pInstance.Create():
            m_pInstance.Destroy()
            NTL_DELETE( m_pInstance )

def DeleteInstance(self, arg1) -> "VOID":
    if m_pInstance:
        m_pInstance.Destroy()
        NTL_DELETE( m_pInstance )

def SetUIData(self, szTextureName, wszText, eNarrationState) -> "VOID":
    m_eNarrationState = eNarrationState

    if eNarrationState == SNtlEventDBCNarration.DBC_NARRATION_START:
        SetState( STATE_BEGIN )
    elif eNarrationState == SNtlEventDBCNarration.DBC_NARRATION_END_ATONCE:
        SetState( STATE_END )
        return
    else:
        SetState( STATE_ING )

    # 이미지 로드 및 이름 출력
    if szTextureName:
        m_pCinematicObject.SetImageTexture( RwChar( szTextureName ) )
        m_pCinematicObject.ShowImage( True )

        m_pCinematicObject.SetName( WCHAR( GetDisplayStringManager().GetString( "DST_SHENRON" ) ) )
    else:
        m_pCinematicObject.ShowImage( False )

    if wszText:
        m_pCinematicObject.GetBalloon().Show( True )
        m_pCinematicObject.SetStaticText( wszText )
    else:
        m_pCinematicObject.GetBalloon().Show( False )

def SetState(self, eState) -> "VOID":
    if m_eUIState == eState:
        return

    match eState:
        case STATE_NONE:
            GetDialogManager().OffMode()
        GetNtlPLCinematicObject().SwitchDialog( False )
        GetDialogManager().OpenGMDialog()
        GetDialogManager().OpenDefaultDialog()
        GetNtlGuiManager().RemoveUpdateFunc( m_pCinematicObject )
        GetNtlWorldConcept().RemoveWorldPlayConcept( WORLD_PLAY_DIRECT )
        m_pCinematicObject.UnLinkUpdateCallBack()
        break
        case STATE_BEGIN:
            if m_eUIState == STATE_BEGIN:
                return

        if not GetDialogManager().IsMode( DIALOGMODE_NARRATION ):
            GetDialogManager().OnMode( DIALOGMODE_NARRATION )
            GetNtlWorldConcept().AddWorldPlayConcept( WORLD_PLAY_DIRECT )
            GetNtlPLCinematicObject().SwitchDialog( True )
        m_pCinematicObject.InitShowSetting()
        m_pCinematicObject.ShowImage( False )
        m_pCinematicObject.GetText().Show( False )
        m_pCinematicObject.GetHtmlText().Show( False )
        m_pCinematicObject.CinematicFadeOut( False, True )
        m_pCinematicObject.CinematicBackFadeOut( True )
        m_pCinematicObject.GetDialog().SetAlpha( 0 )
        m_pCinematicObject.SetImageAlpha( 0 )
        m_pCinematicObject.ResetCinematicCurrentTime()
        m_pCinematicObject.SetFocusOnNPCBar( True )
        GetNtlGuiManager().AddUpdateFunc( m_pCinematicObject )
        m_pCinematicObject.LinkUpdateCallBack( self, CDBCNarrationGui.StateUpdate )
        break
        case STATE_ING:
            m_pCinematicObject.GetText().Show( True )
        m_pCinematicObject.GetText().SetAlpha( 0 )
        m_pCinematicObject.ResetCinematicCurrentTime()
        break
        case STATE_END:
            if m_eUIState == STATE_END:
                return

        m_pCinematicObject.CinematicFadeIn( False, True )
        m_pCinematicObject.CinematicBackFadeIn( True )
        m_pCinematicObject.GetDialog().SetAlpha( 255 )
        m_pCinematicObject.SetImageAlpha( 255 )
        m_pCinematicObject.ResetCinematicCurrentTime()
        break

    m_eUIState = eState

def BeginStateDirection(self, arg1) -> "VOID":
    fCurrentTime = m_pCinematicObject.GetCinematicCurrentTime()

    if fCurrentTime < CINEMATIC_MOVETIME:
        m_pCinematicObject.CinematicFadeIn( True, False )
        m_pCinematicObject.CinematicBackFadeIn( False, fCurrentTime )

        ucAlpha = gui.GetResultLineInterpolation( fCurrentTime, CINEMATIC_MOVETIME, 0.0, 255.0 )
        m_pCinematicObject.GetImageFrame().SetAlpha( ucAlpha )
        m_pCinematicObject.SetImageAlpha( ucAlpha )
    else:
        m_pCinematicObject.CinematicFadeIn( True, True )
        m_pCinematicObject.CinematicBackFadeIn( True )

        m_pCinematicObject.GetImageFrame().SetAlpha( 255 )
        m_pCinematicObject.SetImageAlpha( 255 )

        SetState( STATE_ING )

def IngStateDirection(self, arg1) -> "VOID":
    fCurrentTime = m_pCinematicObject.GetCinematicCurrentTime()

    if fCurrentTime < CINEMATIC_TEXT_APPEARTIME:
        m_pCinematicObject.GetText().SetAlpha( gui.GetResultLineInterpolation( fCurrentTime, CINEMATIC_TEXT_APPEARTIME, 0.0, 255.0 ) )
    else:
        m_pCinematicObject.GetText().SetAlpha( 255 )
        SetState( STATE_IDLE )

def EndStateDirection(self, arg1) -> "VOID":
    fCurrentTime = m_pCinematicObject.GetCinematicCurrentTime()

    if fCurrentTime < CINEMATIC_MOVETIME:
        m_pCinematicObject.CinematicFadeOut( True, False )
        m_pCinematicObject.CinematicBackFadeOut( False, fCurrentTime )

        ucAlpha = gui.GetResultLineInterpolation( fCurrentTime, CINEMATIC_MOVETIME, 255.0, 0.0 )
        m_pCinematicObject.GetImageFrame().SetAlpha( ucAlpha )
        m_pCinematicObject.SetImageAlpha( ucAlpha )
    else:
        m_pCinematicObject.CinematicFadeOut( True, True )
        m_pCinematicObject.CinematicBackFadeOut( True )

        m_pCinematicObject.GetImageFrame().SetAlpha( 0 )
        m_pCinematicObject.SetImageAlpha( 0 )

        SetState( STATE_NONE )
        CNtlSLEventGenerator.DBCNarrationEnd()

def OnMouseDown(self, key) -> "VOID":
    if m_eUIState == STATE_ING or m_eUIState == STATE_IDLE:
        fCurrentTime = m_pCinematicObject.GetCinematicCurrentTime()

        if fCurrentTime < CINEMATIC_TEXT_APPEARTIME:
            m_pCinematicObject.SetCinematicCurrentTime( CINEMATIC_TEXT_APPEARTIME )
        elif m_eNarrationState == SNtlEventDBCNarration.DBC_NARRATION_END:
            SetState( STATE_END )
