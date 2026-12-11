# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCinematicGui.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCinematicGui.cpp` (524 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLCinematicGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)


def __init__(self, rtRect, pFilename, pParent, pEchoData, bUseTime, fLifeTime, fBeginAlphaTime=0.0 */, fEndAlphaTime=0.0 */, flagPlayTimeType=0 */):
    super().__init__()  # was a C++ initializer list: CNtlPLCinematicFlash( rtRect, pParent, pFilename )
    m_bUseTime = bUseTime
    m_fLifeTime = fLifeTime
    m_fFlashMovieTime = 0.0
    m_fBeginAlphaTime = fBeginAlphaTime
    m_fEndAlphaTime = fEndAlphaTime
    m_flagPlayTimeType = flagPlayTimeType
    m_pEchoData = pEchoData

    if not m_bUseTime:
        #m_slotMovieEnd = m_pFlash->SigMovieEnd().Connect( this, &CNtlPLLuaLinkedFlash::OnEndMovie );
        m_fFlashMovieTime = 1.0 / m_pFlash.GetFrameRate() * m_pFlash.GetFrameCount()
        m_fPlayTime = m_fFlashMovieTime
    else:
        m_fPlayTime = m_fLifeTime

    if m_flagPlayTimeType & SNtlEventCinematicFlash.FLAG_BEGIN:
        m_fPlayTime -= m_fBeginAlphaTime

    if m_flagPlayTimeType & SNtlEventCinematicFlash.FLAG_END:
        m_fPlayTime -= m_fEndAlphaTime

    m_eState = BEGIN
    m_fCurrentTime = 0.0

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsedTime) -> "RwBool":
    m_fCurrentTime += fElapsedTime

    match m_eState:
        case BEGIN:
            BeginStateUpdate( fElapsedTime )
            break
        case PLAY:
            PlayStateUpdate( fElapsedTime )
            break
        case END:
            EndStateUpdate( fElapsedTime )
            break
        case NONE:
            return False

    return True

def BeginStateUpdate(self, fElapsedTime) -> "VOID":
    if m_fBeginAlphaTime >= m_fCurrentTime:
        m_pFlash.SetAlpha( gui.GetResultLineInterpolation( m_fCurrentTime, m_fBeginAlphaTime, 0.0, 255.0 ) )
    else:
        m_pFlash.SetAlpha( 255 )

        m_eState = PLAY
        m_fCurrentTime = 0.0

    if m_flagPlayTimeType & SNtlEventCinematicFlash.FLAG_BEGIN:
        CNtlPLCinematicFlash.Update( fElapsedTime )

def PlayStateUpdate(self, fElapsedTime) -> "VOID":
    #if( m_bUseTime )
    if True:  # scoped block (python does not have those, so here is an if)
        if m_fPlayTime < m_fCurrentTime:
            OnEndMovie( None )

    CNtlPLCinematicFlash.Update( fElapsedTime )

def EndStateUpdate(self, fElapsedTime) -> "VOID":
    if m_fEndAlphaTime >= m_fCurrentTime:
        m_pFlash.SetAlpha( gui.GetResultLineInterpolation( m_fCurrentTime, m_fEndAlphaTime, 255.0, 0.0 ) )
    else:
        m_pFlash.SetAlpha( 0 )

        m_eState = NONE
        m_fCurrentTime = 0.0

    if m_flagPlayTimeType & SNtlEventCinematicFlash.FLAG_END:
        CNtlPLCinematicFlash.Update( fElapsedTime )

def OnEndMovie(self, pComponent) -> "VOID":
    m_eState = END
    m_fCurrentTime = 0.0

    CNtlPLEventGenerator.CinematicEcho( m_pEchoData )

def __init__(self, arg1):
    m_eCinematicState = CINEMATIC_STATE_NONE
    m_eBalloonState = BALLOON_STATE_NONE

    m_fBalloonTime = 0.0

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    m_pCinematicObject = GetNtlPLCinematicObject()

    m_slotOnMouseDown = m_pCinematicObject.GetDialog().SigMouseDown().Connect( self, CNtlPLCinematicGui.OnMouseDown )

    LinkMsg( g_EventCinematicViewShow )
    LinkMsg( g_EventCinematicBalloon )
    LinkMsg( g_EventCinematicFlash )
    LinkMsg( g_EventResetCinematic )
    LinkMsg( g_EventCinematicBreak )
    LinkMsg(g_EventDirectPlayCancel)

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg( g_EventCinematicViewShow )
    UnLinkMsg( g_EventCinematicBalloon )
    UnLinkMsg( g_EventCinematicFlash )
    UnLinkMsg( g_EventResetCinematic )
    UnLinkMsg( g_EventCinematicBreak )
    UnLinkMsg(g_EventDirectPlayCancel)

def StateUpdate(self, uiElapsedTime) -> "INT":
    fElapsedTime = uiElapsedTime * 0.001

    CinematicDirection()
    BalloonDirection( fElapsedTime )

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventCinematicViewShow:
        pData = SNtlEventCinematicViewShow( msg.pData )
        CNtlPLEventGenerator.ResetCinematic( SNtlEventResetCinematic.CINEMATIC )
        SetCinematicViewShow( pData.bShow )
    elif msg.Id == g_EventCinematicBalloon:
        SetCinematicBalloon( msg.pData )
    elif msg.Id == g_EventCinematicFlash:
        SetCinematicFlash( msg.pData )
    elif msg.Id == g_EventResetCinematic:
        pData = SNtlEventResetCinematic( msg.pData )

        if pData.eDemandResetObject != SNtlEventResetCinematic.CINEMATIC:
            CloseCinematic()
    elif msg.Id == g_EventCinematicBreak:
        CloseCinematic()
    elif msg.Id == g_EventDirectPlayCancel:
        hPc = UINT32(msg.pData)

        SkipCinematics(hPc)

def SetCinematicViewShow(self, bShow) -> "VOID":
    if bShow:
        SetCinematicState( CINEMATIC_STATE_BEGIN )
    else:
        if m_eCinematicState != CINEMATIC_STATE_NONE:
            SetCinematicState( CINEMATIC_STATE_END )

def SetCinematicBalloon(self, pData) -> "VOID":
    pBalloonData = SNtlEventCinematicBalloon( pData )

    if pBalloonData.bShow:
        if m_eBalloonState == BALLOON_STATE_TEXTAPPEAR or m_eBalloonState == BALLOON_STATE_IDLE:
            SetBalloonState( BALLOON_STATE_TEXTAPPEAR )
        else:
            SetBalloonState( BALLOON_STATE_BEGIN )

        m_pCinematicObject.ShowImage( True )
        m_pCinematicObject.SetImageTexture( "3511101_1.png" )
        m_pCinematicObject.SetName( L"Dummy" )

        wstrTextData = L"In order to display all information, you must inherit the class"
        m_pCinematicObject.GetHtmlText().SetHtmlFromMemory( wstrTextData.c_str(), wstrTextData.size() )
    else:
        if m_eBalloonState != BALLOON_STATE_NONE and m_eBalloonState != BALLOON_STATE_END:
            SetBalloonState( BALLOON_STATE_END )

def SetCinematicFlash(self, pData) -> "VOID":
    pFlashData = SNtlEventCinematicFlash( pData )

    if pFlashData.bShow:
        CRectangle rect( 0, 0, m_pCinematicObject.GetWidth(), m_pCinematicObject.GetHeight() )

        pFlash = NTL_NEW CNtlPLLuaLinkedFlash( rect, pFlashData.pFilename, m_pCinematicObject.GetFlashPanel(), pFlashData.pEchoData, pFlashData.bUseTime, pFlashData.fLifeTime, pFlashData.fBeginAlphaTime, pFlashData.fEndAlphaTime, pFlashData.flagPlayTimeType )

        if IsStateNone( ALL ):
            m_pCinematicObject.CinematicFadeOut( True, True )
            m_pCinematicObject.InitShowSetting()
            m_pCinematicObject.GetImageFrame().Show( False )
            m_pCinematicObject.GetText().Show( False )
            m_pCinematicObject.GetHtmlText().Show( False )
            m_pCinematicObject.ShowImage( False )

            m_pCinematicObject.SwitchDialog( True )
            m_pCinematicObject.LinkUpdateCallBack( self, CNtlPLCinematicGui.StateUpdate )
            GetNtlGuiManager().AddUpdateFunc( m_pCinematicObject )

        m_pCinematicObject.AddFlashObject( pFlash )
    else:
        # Flash占쏙옙 占쏙옙 占쏙옙占쏙옙占쏙옙 占식울옙 Flash 占쏙옙占쏙옙占쏙옙 占쏙옙占싣온댐옙.
        if IsStateNone( ALL ):
            m_pCinematicObject.SwitchDialog( False )
            m_pCinematicObject.UnLinkUpdateCallBack()
            GetNtlGuiManager().RemoveUpdateFunc( m_pCinematicObject )
            #OutputDebugString( "\nFlash UnLinkUpdateCallBack()\n\n" );

def SetCinematicState(self, eState) -> "VOID":
    match eState:
        case CINEMATIC_STATE_NONE:
            if IsStateNone( BALLOON | FLASH ):
                GetNtlPLCinematicObject().SwitchDialog( False )
                m_pCinematicObject.UnLinkUpdateCallBack()
                GetNtlGuiManager().RemoveUpdateFunc( m_pCinematicObject )
                #OutputDebugString( "\nCinematic UnLinkUpdateCallBack()\n\n" );

        break
        case CINEMATIC_STATE_BEGIN:
            if IsStateNone( ALL ):
                m_pCinematicObject.SwitchDialog( True )
                m_pCinematicObject.InitShowSetting()
                m_pCinematicObject.GetImageFrame().Show( False )
                m_pCinematicObject.GetText().Show( False )
                m_pCinematicObject.GetHtmlText().Show( False )
                m_pCinematicObject.ShowImage( False )
                m_pCinematicObject.CinematicBackFadeOut( True )
                m_pCinematicObject.LinkUpdateCallBack( self, CNtlPLCinematicGui.StateUpdate )
                GetNtlGuiManager().AddUpdateFunc( m_pCinematicObject )
                #OutputDebugString( "\nCinematic LinkUpdateCallBack()\n\n" );

        m_pCinematicObject.CinematicFadeOut( True, True )
        m_pCinematicObject.ResetCinematicCurrentTime()
        break
        case CINEMATIC_STATE_END:
            m_pCinematicObject.ResetCinematicCurrentTime()
        break
        case CINEMATIC_STATE_IDLE:
            break

    m_eCinematicState = eState

def SetBalloonState(self, eState) -> "VOID":
    match eState:
        case BALLOON_STATE_NONE:
            if IsStateNone( CINEMATIC | FLASH ):
                GetNtlPLCinematicObject().SwitchDialog( False )
                m_pCinematicObject.UnLinkUpdateCallBack()
                GetNtlGuiManager().RemoveUpdateFunc( m_pCinematicObject )
                #OutputDebugString( "\nBalloon UnLinkUpdateCallBack()\n\n" );
        break
        case BALLOON_STATE_BEGIN:
            if IsStateNone( ALL ):
                m_pCinematicObject.SwitchDialog( True )
                m_pCinematicObject.InitShowSetting()
                m_pCinematicObject.CinematicFadeOut( True, True )
                m_pCinematicObject.LinkUpdateCallBack( self, CNtlPLCinematicGui.StateUpdate )
                GetNtlGuiManager().AddUpdateFunc( m_pCinematicObject )
                #OutputDebugString( "\nBalloon LinkUpdateCallBack()\n\n" );

        m_pCinematicObject.CinematicBackFadeOut( True )
        m_pCinematicObject.GetImageFrame().Show( True )
        m_pCinematicObject.GetImageFrame().SetAlpha( 0 )
        m_pCinematicObject.SetImageAlpha( 0 )
        m_pCinematicObject.ShowImage( False )
        m_pCinematicObject.GetText().Show( False )
        m_pCinematicObject.GetHtmlText().Show( False )
        m_pCinematicObject.SetFocusOnNPCBar( True )

        m_fBalloonTime = 0.0
        break
        case BALLOON_STATE_TEXTAPPEAR:
            m_pCinematicObject.GetHtmlText().Show( True )
        m_pCinematicObject.GetHtmlText().SetAlpha( 0 )
        m_fBalloonTime = 0.0
        break
        case BALLOON_STATE_END:
            m_fBalloonTime = 0.0
        break
        case BALLOON_STATE_IDLE:
            break

    m_eBalloonState = eState

def CinematicDirection(self, arg1) -> "VOID":
    fCurrentTime = m_pCinematicObject.GetCinematicCurrentTime()

    if m_eCinematicState == CINEMATIC_STATE_BEGIN:
        if fCurrentTime < CINEMATIC_MOVETIME:
            m_pCinematicObject.CinematicFadeIn( True, False )
        else:
            m_pCinematicObject.CinematicFadeIn( True, True )
            SetCinematicState( CINEMATIC_STATE_IDLE )
    elif m_eCinematicState == CINEMATIC_STATE_END:
        if fCurrentTime < CINEMATIC_MOVETIME:
            m_pCinematicObject.CinematicFadeOut( True, False )
        else:
            m_pCinematicObject.CinematicFadeOut( True, True )
            SetCinematicState( CINEMATIC_STATE_NONE )

def BalloonDirection(self, fElapsedTime) -> "VOID":
    m_fBalloonTime += fElapsedTime

    if m_eBalloonState == BALLOON_STATE_BEGIN:
        if m_fBalloonTime < CINEMATIC_MOVETIME:
            byAlpha = gui.GetResultLineInterpolation( m_fBalloonTime, CINEMATIC_MOVETIME, 0.0, 255.0 )
            m_pCinematicObject.GetImageFrame().SetAlpha( byAlpha )
            m_pCinematicObject.SetImageAlpha( byAlpha )
            m_pCinematicObject.CinematicBackFadeIn( False, m_fBalloonTime )
        else:
            m_pCinematicObject.GetImageFrame().SetAlpha( 255 )
            m_pCinematicObject.SetImageAlpha( 255 )
            m_pCinematicObject.CinematicBackFadeIn( True )
            SetBalloonState( BALLOON_STATE_TEXTAPPEAR )
    elif m_eBalloonState == BALLOON_STATE_END:
        if m_fBalloonTime < CINEMATIC_MOVETIME:
            byAlpha = gui.GetResultLineInterpolation( m_fBalloonTime, CINEMATIC_MOVETIME, 255.0, 0.0 )
            m_pCinematicObject.GetImageFrame().SetAlpha( byAlpha )
            m_pCinematicObject.SetImageAlpha( byAlpha )
            m_pCinematicObject.CinematicBackFadeOut( False, m_fBalloonTime )
        else:
            m_pCinematicObject.GetImageFrame().SetAlpha( 0 )
            m_pCinematicObject.SetImageAlpha( 0 )
            m_pCinematicObject.CinematicBackFadeOut( True )
            SetBalloonState( BALLOON_STATE_NONE )
    elif m_eBalloonState == BALLOON_STATE_TEXTAPPEAR:
        if m_fBalloonTime < CINEMATIC_TEXT_APPEARTIME:
            m_pCinematicObject.GetHtmlText().SetAlpha( gui.GetResultLineInterpolation( m_fBalloonTime, CINEMATIC_TEXT_APPEARTIME, 0.0, 255.0 ) )
        else:
            m_pCinematicObject.GetHtmlText().SetAlpha( 255 )
            SetBalloonState( BALLOON_STATE_IDLE )

def IsStateNone(self, flagObject) -> "RwBool":
    bAllStateNone = True

    if flagObject & CINEMATIC:
        if m_eCinematicState != CINEMATIC_STATE_NONE:
            bAllStateNone = False

    if flagObject & BALLOON:
        if m_eBalloonState != BALLOON_STATE_NONE:
            bAllStateNone = False

    if flagObject & FLASH:
        if m_pCinematicObject.IsFlashObjectUpdated():
            bAllStateNone = False

    return bAllStateNone

def CloseCinematic(self, arg1) -> "VOID":
    if m_pCinematicObject.IsFlashObjectUpdated():
        m_pCinematicObject.DeleteAllFlashObject()
    if m_eCinematicState != CINEMATIC_STATE_NONE:
        SetCinematicState( CINEMATIC_STATE_NONE )
    if m_eBalloonState != BALLOON_STATE_NONE:
        SetBalloonState( BALLOON_STATE_NONE )

def OnMouseDown(self, key) -> "VOID":
    if m_eBalloonState == BALLOON_STATE_TEXTAPPEAR:
        if m_fBalloonTime < CINEMATIC_TEXT_APPEARTIME:
            m_fBalloonTime = CINEMATIC_TEXT_APPEARTIME
