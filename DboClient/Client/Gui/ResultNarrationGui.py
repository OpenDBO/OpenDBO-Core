# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ResultNarrationGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ResultNarrationGui.cpp` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ResultNarrationGui import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

from DboGlobal import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CResultNarrationGui::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\ResultNarration.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pThis.SetPriority( dDIALOGPRIORITY_RESULT_NARRATION )

    m_phbxMessage = (gui.CHtmlBox*)GetComponent( "hbxMessage" )
    m_pflaDirection = (gui.CFlash*)GetComponent( "flaDirection" )

    m_slotFSCallBack = m_pflaDirection.SigFSCallBack().Connect( self, CResultNarrationGui.OnFSCallBack )

    CNtlPLGui.Show( False )

    LinkMsg( g_EventResize )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    # 혹시나...
    GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg( g_EventResize )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    m_pflaDirection.Update( fElapsed )

def Show(self, bShow) -> "VOID":
    if bShow:
        if not IsShow():
            CalcSize( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )
            GetNtlGuiManager().AddUpdateFunc( self )
    else:
        if IsShow():
            GetNtlGuiManager().RemoveUpdateFunc( self )

    CNtlPLGui.Show( bShow )

def SetData(self, szFileName, szMessage) -> "VOID":
    # Peessi: Resource문제에 따른 임시대응.
    if strcmp( szFileName, "TB_MatchFinish_npc.swf" ) == 0:
        m_phbxMessage.SetPosition( 170, 580 )
    else:
        m_phbxMessage.SetPosition( 141, 580 )

    m_pflaDirection.Load( szFileName, True )
    m_pflaDirection.PlayMovie( True )

    if szMessage:
        m_phbxMessage.SetHtmlFromMemory( szMessage, wcslen( szMessage ) )

    m_phbxMessage.Show( False )

    Show( True )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )
        CalcSize( pData.iWidht, pData.iHeight )

def CalcSize(self, nScreenWidth, nScreenHeight) -> "VOID":
    nX = ( nScreenWidth - GetWidth() ) / 2
    nY = nScreenHeight - GetHeight()

    m_pThis.SetPosition( nX, nY )

def OnFSCallBack(self, szCommand, szArgs) -> "VOID":
    if not strcmp( szCommand, "TextEnd1" ):
        m_phbxMessage.Show( True )
