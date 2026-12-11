# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSFrame.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/TSFrame.cpp` (208 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)

from TSFrame import *  # noqa: F403 (it is fine)
from TSProjectMainMenuForm import *  # noqa: F403 (it is fine)
from TSQuestTextForm import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


#////////////////////////////////////////////////////////////////////////
#
#	CTSFrame
#
#////////////////////////////////////////////////////////////////////////


def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CREATE():
            def ON_COMMAND(arg0, OnViewProjectMainMenu):
                def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewProjectMainMenu):
                    def ON_COMMAND(arg0, OnViewQuestText):
                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewQuestText):
                            def END_MESSAGE_MAP():


                                static UINT indicators[] =
    ID_SEPARATOR,
    ID_SEPARATOR,
    ID_SEPARATOR,
    ID_SEPARATOR,
    ID_SEPARATOR,
    ID_SEPARATOR,
    ID_SEPARATOR,
    ID_SEPARATOR,


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def PreCreateWindow(self, cs) -> "BOOL":
    if not CFrameWnd.PreCreateWindow( cs ):
        return False

    return True

def UpdateStatusBar(self, strTriggerID, strTitle, strRepeat, strShare) -> None:
    m_wndStatusBar.SetPaneText( ePAN_INFO_TRIGGER_ID, strTriggerID )
    m_wndStatusBar.SetPaneText( ePAN_INFO_TRIGGER_TITLE, strTitle )
    m_wndStatusBar.SetPaneText( ePAN_INFO_TRIGGER_REPEAT, strRepeat )
    m_wndStatusBar.SetPaneText( ePAN_INFO_TRIGGER_SHARE, strShare )

def OnCreate(self, lpCreateStruct) -> "int":
    if CFrameWnd.OnCreate(lpCreateStruct) == -1:
        return -1

    # 기본 툴바
    if not m_wndToolBar.CreateEx( self, TBSTYLE_FLAT, WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_GRIPPER | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC ) or not m_wndToolBar.LoadToolBar(IDR_MAINFRAME):
        TRACE0( "Failed to create the toolbar.\n" )
        return -1

    # 컨테이너 툴바
    if not m_wndContToolBar.CreateEx( self, TBSTYLE_FLAT, WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_GRIPPER | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC ) or not m_wndContToolBar.LoadToolBar(IDR_CONTAINERBAR):
        TRACE0( "Failed to create the toolbar.\n" )
        return -1

    # Project main menu 생성
    if not m_wndProjMainMenuBar.Create( self, RUNTIME_CLASS(CTSProjectMainMenuForm), (lpCreateStruct.lpCreateParams), _T("Project main menu"), WS_CHILD|WS_VISIBLE|CBRS_TOP, ID_VIEW_PROJECT_MAIN_MENU ):
        TRACE0( "Failed to create the project main menu.\n" )
        return -1
    m_wndProjMainMenuBar.SetBarStyle( m_wndProjMainMenuBar.GetBarStyle()|CBRS_TOOLTIPS|CBRS_FLYBY|CBRS_SIZE_DYNAMIC )

    # Quest text bar 생성
    if not m_wndQuestTextBar.Create( self, RUNTIME_CLASS(CTSQuestTextForm), (lpCreateStruct.lpCreateParams), _T("Quest text"), WS_CHILD|CBRS_TOP, ID_VIEW_QUEST_TEXT ):
        TRACE0( "Failed to create the project main menu.\n" )
        return -1
    m_wndQuestTextBar.SetBarStyle( m_wndQuestTextBar.GetBarStyle()|CBRS_TOOLTIPS|CBRS_FLYBY|CBRS_SIZE_DYNAMIC )

    if not m_wndStatusBar.Create( self ) or not m_wndStatusBar.SetIndicators( indicators, len(indicators)/len(UINT)):
        TRACE0( "Failed to create the status bar.\n" )
        return -1

    # Trigger id
    m_wndStatusBar.SetPaneInfo( ePAN_INFO_TRIGGER_ID_STR, 100, 0, 100 )
    m_wndStatusBar.SetPaneText( ePAN_INFO_TRIGGER_ID_STR, "Trigger ID" )
    m_wndStatusBar.SetPaneInfo( ePAN_INFO_TRIGGER_ID, 101, 0, 100 )
    m_wndStatusBar.SetPaneText( ePAN_INFO_TRIGGER_ID, "Invalid" )

    m_wndStatusBar.SetPaneInfo( ePAN_INFO_TRIGGER_TITLE_STR, 102, 0, 100 )
    m_wndStatusBar.SetPaneText( ePAN_INFO_TRIGGER_TITLE_STR, "Trigger title" )
    m_wndStatusBar.SetPaneInfo( ePAN_INFO_TRIGGER_TITLE, 103, 0, 100 )
    m_wndStatusBar.SetPaneText( ePAN_INFO_TRIGGER_TITLE, "Invalid" )

    m_wndStatusBar.SetPaneInfo( ePAN_INFO_TRIGGER_REPEAT_STR, 104, 0, 100 )
    m_wndStatusBar.SetPaneText( ePAN_INFO_TRIGGER_REPEAT_STR, "Repeat quest" )
    m_wndStatusBar.SetPaneInfo( ePAN_INFO_TRIGGER_REPEAT, 105, 0, 100 )
    m_wndStatusBar.SetPaneText( ePAN_INFO_TRIGGER_REPEAT, "Invalid" )

    m_wndStatusBar.SetPaneInfo( ePAN_INFO_TRIGGER_SHARE_STR, 106, 0, 100 )
    m_wndStatusBar.SetPaneText( ePAN_INFO_TRIGGER_SHARE_STR, "Share quest" )
    m_wndStatusBar.SetPaneInfo( ePAN_INFO_TRIGGER_SHARE, 107, 0, 100 )
    m_wndStatusBar.SetPaneText( ePAN_INFO_TRIGGER_SHARE, "Invalid" )

    m_wndToolBar.EnableDocking( CBRS_ALIGN_ANY )
    m_wndContToolBar.EnableDocking( CBRS_ALIGN_ANY )
    m_wndProjMainMenuBar.EnableDocking( CBRS_ALIGN_ANY )
    m_wndQuestTextBar.EnableDocking( CBRS_ALIGN_ANY )

    EnableDocking( CBRS_ALIGN_ANY )

    DockControlBar( m_wndToolBar )
    DockControlBar( m_wndProjMainMenuBar, AFX_IDW_DOCKBAR_LEFT )
    DockControlBar( m_wndContToolBar, AFX_IDW_DOCKBAR_LEFT )
    DockControlBar( m_wndQuestTextBar, AFX_IDW_DOCKBAR_LEFT )

    return 0

def OnViewProjectMainMenu(self) -> None:
    OnBarCheck( ID_VIEW_PROJECT_MAIN_MENU )

def OnUpdateViewProjectMainMenu(self, pCmdUI) -> None:
    pBar = GetControlBar( ID_VIEW_PROJECT_MAIN_MENU )
    if None == pBar:
        pCmdUI.Enable( False )
    else:
        pCmdUI.SetCheck( pBar.IsVisible() ? 1 : 0 )

def OnViewQuestText(self) -> None:
    OnBarCheck( ID_VIEW_QUEST_TEXT )

def OnUpdateViewQuestText(self, pCmdUI) -> None:
    pBar = GetControlBar( ID_VIEW_QUEST_TEXT )
    if None == pBar:
        pCmdUI.Enable( False )
    else:
        pCmdUI.SetCheck( pBar.IsVisible() ? 1 : 0 )

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CFrameWnd.AssertValid()

def Dump(self, dc) -> None:
    CFrameWnd.Dump(dc)
# #endif //_DEBUG
