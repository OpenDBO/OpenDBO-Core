# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CommunityGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/CommunityGui.cpp` (278 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CommunityGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from CommunityBase import *  # noqa: F403 (it is fine)
from CommunityGuild import *  # noqa: F403 (it is fine)
from CommunityRaid import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_pDialogName(None)
,m_iPageType(INVALID_PAGE)


def __del__(self):
    Destroy()

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CCommunityGui::Create" )

    if not CNtlPLGui.Create("", "gui\\Community.srf", "gui\\Community.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None
    acBuffer = ""

    rect.SetRectWH(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y, 145, 14)
    m_pDialogName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pDialogName.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pDialogName.SetText(GetDisplayStringManager().GetString("DST_COMMUNITY_NAME"))
    m_pDialogName.Enable(False)

    rect = GetPosition()

    # 백라인
    m_BackLineSurface.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackLineSurface.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfBackLineTop" ) )
    m_BackLineSurface.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfBackLineCenter" ) )
    m_BackLineSurface.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfBackLineBottom" ) )
    m_BackLineSurface.SetSize(303, 414)
    m_BackLineSurface.SetPositionfromParent(9, 50)


    # 길드 페이지
    m_pTabPage[PAGETYPE_GUILD] = NTL_NEW CCommunityGuild
    m_pTabPage[PAGETYPE_GUILD].Create(self)
    #
    # // 공대 페이지
    # m_pTabPage[PAGETYPE_RAID] = NTL_NEW CCommunityRaid;
    # m_pTabPage[PAGETYPE_RAID]->Create(this);

    # 닫기 버튼
    m_pExitButton = (gui.CButton*)GetComponent( "ExitButton" )
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CCommunityGui.CloseButtonClicked)

    # 탭 버튼
    m_pTabButton = (gui.CTabButton*)GetComponent( "TabButton" )

    m_pBtnHelp = (gui.CButton*)GetComponent( "btnHelp" )
    m_slotClickedBtnHelp = m_pBtnHelp.SigClicked().Connect( self, CCommunityGui.OnClickedBtnHelp )

    str: "str" = None
    for i in range(0, NUM_PAGE):
        WideCharToMultiByte(GetACP(), 0, GetDisplayStringManager().GetString("DST_TAB_GUILD" + i), -1, acBuffer, 64, None, None)
        str = acBuffer
        m_pTabButton.AddTab( str )

    m_pTabButton.SelectTab(0)

    # 아웃라인
    rect = GetPosition()

    # sig
    m_slotTabChanged = m_pTabButton.SigSelectChanged().Connect( self, CCommunityGui.OnTabChanged )
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CCommunityGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CCommunityGui.OnMouseUp )
    m_slotMove = m_pThis.SigMove().Connect( self, CCommunityGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CCommunityGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CCommunityGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CCommunityGui.OnPaint )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CCommunityGui.OnCaptureMouseDown )

    # OnMove를 통해 위치가 결정되는 컴포넌트를 위해서
    OnMove(100, 100)

    # Link
    LinkMsg(g_EventNotifyGuild)
    LinkMsg(g_EventPostDialog)
    LinkMsg(g_EventIconPopupResult)
    LinkMsg(g_EventGameServerChangeOut)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CCommunityGui::Destroy")

    for i in range(0, NUM_PAGE):
        if m_pTabPage[i]:
            m_pTabPage[i].Destroy()
            NTL_DELETE(m_pTabPage[i])

    UnLinkMsg(g_EventNotifyGuild)
    UnLinkMsg(g_EventPostDialog)
    UnLinkMsg(g_EventIconPopupResult)
    UnLinkMsg(g_EventGameServerChangeOut)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def CloseButtonClicked(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_COMMUNITY_WND_CLOSE_BTN ):
        return

    GetDialogManager().CloseDialog(DIALOG_COMMUNITY)

def OnTabChanged(self, nIndex, nOldIndex) -> "VOID":
    SetupPage(nIndex)

def SetPageType(self, iPageType) -> "VOID":
    m_pTabButton.SelectTab(iPageType)
    SetupPage(iPageType)

def GetPageType(self) -> "RwInt32":
    return m_iPageType

def SetupPage(self, iPage) -> "VOID":
    if m_iPageType != INVALID_PAGE:
        m_pTabPage[m_iPageType].ActiveTab(False)

    m_iPageType = iPage

    m_pTabPage[m_iPageType].ActiveTab(True)

def GetGuildSelectedID(self) -> "CHARACTERID":
    pCommunityGuild = CCommunityGuild( m_pTabPage[PAGETYPE_GUILD] )
    return pCommunityGuild.GetSeletedID()

def OnMouseDown(self, key) -> "VOID":
    m_pTabPage[m_iPageType].OnMouseDown(key)

def OnMouseUp(self, key) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnMove(self, iOldX, iOldY) -> "VOID":
    rect = GetPosition()

    for i in range(0, NUM_PAGE):
        m_pTabPage[i].OnMove(iOldX, iOldY)

    m_BackLineSurface.SetPositionbyParent(rect.left, rect.top)

    MoveLinkedPLGui(rect.left - iOldX, rect.top - iOldY)

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    m_pTabPage[m_iPageType].OnMouseMove(nFlags, nX, nY)

def OnMouseLeave(self, pComponent) -> "VOID":
    m_pTabPage[m_iPageType].OnMouseLeave(pComponent)

def OnPaint(self) -> "VOID":
    m_BackLineSurface.Render()
    if m_iPageType < INVALID_PAGE:
        m_pTabPage[m_iPageType].OnPaint()

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_COMMUNITY, key.m_fX, key.m_fY)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if m_iPageType == INVALID_PAGE:
        SetupPage(PAGETYPE_GUILD)

    m_pTabPage[m_iPageType].SwitchDialog(bOpen)

    if bOpen:
        Show(True)
    else:
        Show(False)

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CCommunityGui::HandleEvents")

    if msg.Id == g_EventNotifyGuild or msg.Id == g_EventIconPopupResult or msg.Id == g_EventPostDialog:
        m_pTabPage[PAGETYPE_GUILD].HandleEvents(msg)
    elif msg.Id == g_EventGameServerChangeOut:
        for i in range(0, NUM_PAGE):
            m_pTabPage[i].HandleEvents(msg)

    NTL_RETURNVOID()

def OnClickedBtnHelp(self, pComponent) -> "VOID":
    CDboEventGenerator.OpenHelpContent( DIALOG_COMMUNITY )
