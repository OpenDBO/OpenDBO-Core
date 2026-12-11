# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ActionNotifyGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ActionNotifyGui.cpp` (286 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ActionNotifyGui import *  # noqa: F403 (it is fine)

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
from DboEvent import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)

ACTION_NOTIFY_MAX_ALPHA = 255
ACTION_NOTIFY_MIN_ALPHA = 0
ACTION_NOTIFY_TIME_FADEIN = 1.0
ACTION_NOTIFY_TIME_SHOW = 4.0
ACTION_NOTIFY_TIME_FADEOUT = 1.0
ACTION_NOTIFY_TIME_MOVE = 0.5
ACTION_NOTIFY_YPOS_LINEDIFF = 17

##define ACTION_NOTIFY_YPOS_RATE		0.162f
ACTION_NOTIFY_YPOS_RATE = 0.215

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
# CActionNotifyItem
def __init__(self, arg1):
    m_pstbActionText = None

    m_fCurrentFadeTime = 0.0
    m_fCurrentMoveTime = 0.0
    m_nLine = 0
    m_nOldYPos = 0
    m_eFadeState = NONE

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def SetStaticBox(self, pStaticBox) -> "VOID":
    m_pstbActionText = pStaticBox
    m_pstbActionText.Show( False )

def Update(self, fElapsedTime) -> "RwBool":
    if m_eFadeState != NONE:
        m_fCurrentFadeTime += fElapsedTime

        if m_eFadeState == FADE_IN:
            if m_fCurrentFadeTime >= ACTION_NOTIFY_TIME_FADEIN:
                m_pstbActionText.SetAlpha( ACTION_NOTIFY_MAX_ALPHA )
                SetFadeState( SHOW )
            else:
                byAlpha = ( gui.GetResultLineInterpolation( m_fCurrentFadeTime, ACTION_NOTIFY_TIME_FADEIN, ACTION_NOTIFY_MIN_ALPHA, ACTION_NOTIFY_MAX_ALPHA ) )
                m_pstbActionText.SetAlpha( byAlpha )
        elif m_eFadeState == FADE_OUT:
            if m_fCurrentFadeTime >= ACTION_NOTIFY_TIME_FADEIN:
                m_pstbActionText.SetAlpha( ACTION_NOTIFY_MIN_ALPHA )
                m_pstbActionText.Show( False )
                SetFadeState( NONE )

                return False
            else:
                byAlpha = ( gui.GetResultLineInterpolation( m_fCurrentFadeTime, ACTION_NOTIFY_TIME_FADEOUT, ACTION_NOTIFY_MAX_ALPHA, ACTION_NOTIFY_MIN_ALPHA ) )
                m_pstbActionText.SetAlpha( byAlpha )
        else:  # SHOW
            if m_fCurrentFadeTime >= ACTION_NOTIFY_TIME_SHOW:
                SetFadeState( FADE_OUT )

        if m_eMoveState != STOP:
            m_fCurrentMoveTime += fElapsedTime

            if m_fCurrentMoveTime >= ACTION_NOTIFY_TIME_MOVE:
                m_nOldYPos = GetYPos( m_nLine )
                m_pstbActionText.SetPosition( 0, m_nOldYPos )
                m_eMoveState = STOP
            else:
                nYPos = ( gui.GetResultLineInterpolation( m_fCurrentMoveTime, ACTION_NOTIFY_TIME_MOVE, m_nOldYPos, m_nNewYPos ) )
                m_pstbActionText.SetPosition( 0, nYPos )

    return True

def SetText(self, pText, nLine) -> "VOID":
    m_pstbActionText.SetText( pText )

    # Fade Setting
    SetFadeState( FADE_IN )
    m_pstbActionText.Show( True )

    # Line Setting
    m_nLine = nLine
    m_nOldYPos = m_nNewYPos = GetYPos( nLine )

    m_pstbActionText.SetPosition( 0, m_nNewYPos )

def Move(self, ucLine) -> "VOID":
    if m_eMoveState == MOVE:
        m_nOldYPos = m_pstbActionText.GetPosition().top
    else:
        m_nOldYPos = GetYPos( m_nLine )

    m_nNewYPos = GetYPos( ucLine )
    m_nLine = ucLine
    m_eMoveState = MOVE

    m_fCurrentMoveTime = 0.0

def SetFadeState(self, nFadeState) -> "VOID":
    m_eFadeState = nFadeState
    m_fCurrentFadeTime = 0.0

def GetYPos(self, nLine) -> "RwInt32":
    return ACTION_NOTIFY_YPOS_LINEDIFF * nLine

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
# CActionNotifyGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CActionNotifyGui::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\ActionNotify.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( CNtlPLGuiManager.GetInstance().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_ActionNotifyItem[0].SetStaticBox( (gui.CStaticBox*)GetComponent( "stbText1" ) )
    m_ActionNotifyItem[1].SetStaticBox( (gui.CStaticBox*)GetComponent( "stbText2" ) )
    m_ActionNotifyItem[2].SetStaticBox( (gui.CStaticBox*)GetComponent( "stbText3" ) )

    m_pThis.SetPriority(dDIALOGPRIORITY_NOTIFY)

    PositionAlign( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )

    GetNtlGuiManager().AddUpdateFunc( self )

    LinkMsg( g_EventNotify )
    LinkMsg( g_EventResize )

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "ActionNotifyGui::Destroy" )

    UnLinkMsg( g_EventNotify )
    UnLinkMsg( g_EventResize )

    GetNtlGuiManager().RemoveUpdateFunc( self )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    for i in range(0, MAXLINE):
        if not m_ActionNotifyItem[i].Update( fElapsed ):
            nDeletedLine = m_ActionNotifyItem[i].GetLine()
            for j in range(0, MAXLINE):
                nCurrentLine = m_ActionNotifyItem[j].GetLine()
                if nCurrentLine > nDeletedLine:
                    m_ActionNotifyItem[j].Move((nCurrentLine - 1) )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventNotify:
        pData = SDboEventNotify( msg.pData )

        if pData.eType == SDboEventNotify.ACTION:
            nEmptyLine = 0
            nLineCount = 0

            for i in range(0, MAXLINE):
                if m_ActionNotifyItem[i].GetFadeState() == CActionNotifyItem.NONE:
                    nEmptyLine = i
                else:
                    nLineCount += 1

            if nLineCount == MAXLINE:  # 꽉차있는 경우
                for i in range(0, MAXLINE):
                    nLine = m_ActionNotifyItem[i].GetLine()

                    if nLine == 0:
                        m_ActionNotifyItem[i].SetText( pData.wchMessage, nLineCount - 1 )
                    else:
                        m_ActionNotifyItem[i].Move(( nLine - 1) )
            else:
                m_ActionNotifyItem[nEmptyLine].SetText( pData.wchMessage, nLineCount )

            Logic_PlayGUISound(GSD_SYSTEM_ACTION_NOTIFY)

    elif msg.Id == g_EventResize:
        pPacket = SNtlPLEventResize( msg.pData )
        PositionAlign( pPacket.iWidht, pPacket.iHeight )

def PositionAlign(self, nScreenWidth, nScreenHeight) -> "VOID":
    m_pThis.SetPosition( ( ( nScreenWidth - m_pThis.GetWidth() ) / 2 ), ( nScreenHeight * GetDboGlobal().GetDBOUIConfig().GetNotifyConfig().fActionNotify_YPosRate ) )
