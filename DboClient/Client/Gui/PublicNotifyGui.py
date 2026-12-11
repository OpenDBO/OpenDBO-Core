# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PublicNotifyGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/PublicNotifyGui.cpp` (200 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from PublicNotifyGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# table
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)

# Dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)

PUBLIC_NOTIFY_MAX_ALPHA = 255
PUBLIC_NOTIFY_MIN_ALPHA = 0
PUBLIC_NOTIFY_TIME_FADEIN = 1.0
PUBLIC_NOTIFY_TIME_SHOW = 4.0
PUBLIC_NOTIFY_TIME_FADEOUT = 1.0
PUBLIC_NOTIFY_YPOS_RATE = 0.123

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
# CPublicNotifyGui
def __init__(self, arg1):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    m_fPublicCurrentTime = 0.0
    m_bPublicNotify = False

    SetPublicUpdateState( NONE )

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CPublicNotifyGui::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\PublicNotify.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( CNtlPLGuiManager.GetInstance().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pThis.SetPriority(dDIALOGPRIORITY_NOTIFY)

    m_pstbPublicNotifyText = (gui.CStaticBox*)GetComponent( "stbPublic" )

    m_pstbPublicNotifyText.Show( False )

    PositionAlign( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )

    GetNtlGuiManager().AddUpdateFunc( self )

    LinkMsg( g_EventNotify )
    LinkMsg( g_EventResize )

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "PublicNotifyGui::Destroy" )

    UnLinkMsg( g_EventNotify )
    UnLinkMsg( g_EventResize )

    GetNtlGuiManager().RemoveUpdateFunc( self )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if m_bPublicNotify:
        PublicUpdateProc( fElapsed )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventNotify:
        pData = SDboEventNotify( msg.pData )

        if pData.eType == SDboEventNotify.PUBLIC:
            m_pstbPublicNotifyText.SetText( pData.wchMessage )
            m_pstbPublicNotifyText.Show( True )
            SetPublicUpdateState( FADE_IN )

            Logic_PlayGUISound(GSD_SYSTEM_PUBLIC_NOTIFY)
    elif msg.Id == g_EventResize:
        pPacket = SNtlPLEventResize( msg.pData )
        PositionAlign( pPacket.iWidht, pPacket.iHeight )

def PublicUpdateProc(self, fElapsed) -> "VOID":
    m_fPublicCurrentTime += fElapsed

    (self.*StatePublicUpdate)()

def PublicUpdate_None(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this


def PublicUpdate_FadeIn(self, arg1) -> "VOID":
    if m_fPublicCurrentTime >= PUBLIC_NOTIFY_TIME_FADEIN:
        m_pstbPublicNotifyText.SetAlpha( PUBLIC_NOTIFY_MAX_ALPHA )
        SetPublicUpdateState( SHOW )
    else:
        byAlpha = ( gui.GetResultLineInterpolation( m_fPublicCurrentTime, PUBLIC_NOTIFY_TIME_FADEIN, PUBLIC_NOTIFY_MIN_ALPHA, PUBLIC_NOTIFY_MAX_ALPHA ) )
        m_pstbPublicNotifyText.SetAlpha( byAlpha )

def PublicUpdate_Show(self, arg1) -> "VOID":
    if m_fPublicCurrentTime >= PUBLIC_NOTIFY_TIME_SHOW:
        SetPublicUpdateState( FADE_OUT )

def PublicUpdate_FadeOut(self, arg1) -> "VOID":
    if m_fPublicCurrentTime >= PUBLIC_NOTIFY_TIME_FADEOUT:
        m_pstbPublicNotifyText.SetAlpha( PUBLIC_NOTIFY_MIN_ALPHA )
        m_pstbPublicNotifyText.Show( False )
        SetPublicUpdateState( NONE )
    else:
        byAlpha = ( gui.GetResultLineInterpolation( m_fPublicCurrentTime, PUBLIC_NOTIFY_TIME_FADEOUT, PUBLIC_NOTIFY_MAX_ALPHA, PUBLIC_NOTIFY_MIN_ALPHA ) )
        m_pstbPublicNotifyText.SetAlpha( byAlpha )

def SetPublicUpdateState(self, eState) -> "VOID":
    m_ePublicState = eState
    m_fPublicCurrentTime = 0.0

    match eState:
        case NONE:
            m_bPublicNotify = False
        StatePublicUpdate = CPublicNotifyGui.PublicUpdate_None
        break
        case FADE_IN:
            m_bPublicNotify = True
        StatePublicUpdate = CPublicNotifyGui.PublicUpdate_FadeIn
        break
        case SHOW:
            StatePublicUpdate = CPublicNotifyGui.PublicUpdate_Show
            break
        case FADE_OUT:
            StatePublicUpdate = CPublicNotifyGui.PublicUpdate_FadeOut
            break

def PositionAlign(self, nScreenWidth, nScreenHeight) -> "VOID":
    m_pThis.SetPosition( ( ( nScreenWidth - m_pThis.GetWidth() ) / 2 ), ( nScreenHeight * GetDboGlobal().GetDBOUIConfig().GetNotifyConfig().fPublicNotify_YPosRate ) )
