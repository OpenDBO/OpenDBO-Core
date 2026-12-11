# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillHTBRpResult.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SkillHTBRpResult.cpp` (140 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from SkillHTBRpResult import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)

# DBO
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CSkillHTBRpResult::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\HTBRpResult.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = gui.CDialog( GetComponent( "dlgMain" ) )
    m_pThis.SetPriority(dDIALOGPRIORITY_NOTIFY)

    m_pflaResult = gui.CFlash( GetComponent( "flaResult" ) )
    m_pflaResult.SetFrameCallback(False)
    m_slotMovieEnd = m_pflaResult.SigMovieEnd().Connect( self, CSkillHTBRpResult.OnMovieEnd )

    m_bAddUpdate = False

    Show( False )

    LinkMsg(g_EventHTBRPResult)

    NTL_RETURN( True )

def Destroy(self) -> None:
    UnLinkMsg(g_EventHTBRPResult)

    if m_bAddUpdate:
        GetNtlGuiManager().RemoveUpdateFunc( self )
        m_bAddUpdate = False

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> None:
    if m_pflaResult:
        m_pflaResult.Update( fElapsed )

def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventHTBRPResult:
        pResult = SNtlEventHTPRpResult( msg.pData )

        bSuccess = False

        if ( pResult.bAttacker and pResult.bWin ) or ( not pResult.bAttacker and not pResult.bWin ):
            bSuccess = True

        LoadFlash("HTB_UI.swf")

        m_pflaResult.Invoke( "Show_HTB_UI", "%d,%d,%d,%d", pResult.iAttackPoint, pResult.iDefenderPoint, pResult.bAttacker, bSuccess)

def LoadFlash(self, pFlashName) -> None:
    if m_pflaResult:
        m_pflaResult.Load( pFlashName, True )
        rt = m_pflaResult.GetFrameResolution()

        uiWidth = GetDboGlobal().GetScreenWidth()
        uiHeight = GetDboGlobal().GetScreenHeight()

        rtRect: "CRectangle" = None

        rtRect.SetRect( uiWidth/2 - rt.GetWidth()/2, uiHeight/2 - rt.GetHeight()/2, uiWidth/2 + rt.GetWidth()/2, uiHeight/2 + rt.GetHeight()/2 )

        m_pflaResult.SetPosition( rtRect )
        m_pflaResult.Show( True )
        m_pflaResult.PlayMovie( True )

        Show(True)

        if not m_bAddUpdate:
            GetNtlGuiManager().AddUpdateFunc( self )
            m_bAddUpdate = True

def DestroyFlash(self) -> None:
    if m_pflaResult:
        m_pflaResult.Unload()

    GetNtlGuiManager().RemoveUpdateFunc( self )
    m_bAddUpdate = False

def OnMovieEnd(self, pComponent) -> None:
    if m_pflaResult:
        m_pflaResult.Unload()

    Show(False)

    GetNtlGuiManager().AddUpdateFunc( self )
    m_bAddUpdate = False
