# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/MainFrm.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/MainFrm.cpp` (208 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.cpp : CMainFrame 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from GUIEditor import *  # noqa: F403 (it is fine)
from GUIEditorDoc import *  # noqa: F403 (it is fine)

from MainFrm import *  # noqa: F403 (it is fine)
from ..mainfrm import *  # noqa: F403 (it is fine)

from GUIResourceView import *  # noqa: F403 (it is fine)
from GUIDebugView import *  # noqa: F403 (it is fine)
from GUIFileInfoView import *  # noqa: F403 (it is fine)

from GUIFileView import *  # noqa: F403 (it is fine)
from ResourceLayer import *  # noqa: F403 (it is fine)
from SurfaceLayer import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif

# CMainFrame

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CREATE():
            def END_MESSAGE_MAP():

                static UINT indicators[] =
    ID_SEPARATOR,  # 상태 줄 표시기
    ID_INDICATOR_CAPS,
    ID_INDICATOR_NUM,
    ID_INDICATOR_SCRL,


# CMainFrame 생성/소멸

def __init__(self):
    # TODO: 여기에 멤버 초기화 코드를 추가합니다.
    m_bSplit = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnCreate(self, lpCreateStruct) -> "int":
    if CFrameWnd.OnCreate(lpCreateStruct) == -1:
        return -1

    if not m_wndToolBar.CreateEx(self, TBSTYLE_FLAT, WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_GRIPPER | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC) or not m_wndToolBar.LoadToolBar(IDR_MAINFRAME):
        TRACE0("m_wndToolBar.CreateEx = fail \n")
        return -1  # 만들지 못했습니다.

    if not m_wndStatusBar.Create(self) or not m_wndStatusBar.SetIndicators(indicators, len(indicators)/len(UINT)):
        TRACE0("m_wndStatusBar.Create = fail\n")
        return -1  # 만들지 못했습니다.
    # TODO: 도구 모음을 도킹할 수 없게 하려면 이 세 줄을 삭제하십시오.
    m_wndToolBar.EnableDocking(CBRS_ALIGN_ANY)
    EnableDocking(CBRS_ALIGN_ANY)
    DockControlBar(m_wndToolBar)

    ShowWindow( SW_SHOWMAXIMIZED )

    # 전체화 한 후 사이즈 조절.
    ResizeSplitWnd()

    InitCtrlBar()

    return 0

def InitCtrlBar(self) -> None:
    maptoolbarsize: "CSize" = None

    maptoolbarsize.cx = 300
    pDC = .GetDC( None )

    maptoolbarsize.cy = GetDeviceCaps( pDC, VERTRES) - 350
    .ReleaseDC( None, pDC )

    m_wndLayerBar.Create( self, maptoolbarsize , IDW_PROP_BAR )
    m_wndLayerBar.ShowWindow( SW_HIDE )

    m_wndLayerBar.SetBarStyle( m_wndLayerBar.GetBarStyle() | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC )
    m_wndLayerBar.AddView( "ResourceLayer", RUNTIME_CLASS( CResourceLayer ) )
    m_wndLayerBar.AddView( "SurfaceLayer", RUNTIME_CLASS( CSurfaceLayer ) )

    # Add map toolbar palette...
    m_wndLayerBar.EnableDocking( CBRS_ALIGN_RIGHT | CBRS_ALIGN_LEFT )  #| CBRS_ALIGN_TOP | CBRS_ALIGN_BOTTOM );

def PreCreateWindow(self, cs) -> "BOOL":
    if not CFrameWnd.PreCreateWindow(cs):
        return False
    # TODO: CREATESTRUCT cs를 수정하여 여기에서
    # Window 클래스 또는 스타일을 수정합니다.

    return True


# CMainFrame 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CFrameWnd.AssertValid()

def Dump(self, dc) -> None:
    CFrameWnd.Dump(dc)

# #endif //_DEBUG


# CMainFrame 메시지 처리기


def OnCreateClient(self, lpcs, pContext) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    #return CFrameWnd::OnCreateClient(lpcs, pContext);

    m_wndSplit1.CreateStatic( self, 2, 1, WS_CHILD | WS_VISIBLE, AFX_IDW_PANE_FIRST )
    m_wndSplit2.CreateStatic( m_wndSplit1, 1, 2, WS_CHILD | WS_VISIBLE, m_wndSplit1.IdFromRowCol( 1, 0 ) )

    m_wndSplit1.CreateView( 0, 0, RUNTIME_CLASS( CGUIResourceView ), CSize( 10, 10 ), pContext )
    # m_wndSplit2.CreateView( 0, 0, RUNTIME_CLASS( CGUIDebugView ),
    # CSize( 10, 10 ), pContext );
    m_wndSplit2.CreateView( 0, 0, RUNTIME_CLASS( CGUIFileInfoView ), CSize( 10, 10 ), pContext )
    m_wndSplit2.CreateView( 0, 1, RUNTIME_CLASS( CGUIFileView ), CSize( 10, 10 ), pContext )

    g_pResourceView = m_wndSplit1.GetPane( 0, 0 )
    #g_pDebugView	= (CGUIDebugView*)m_wndSplit2.GetPane( 0, 0 );
    g_pFileInfoView = m_wndSplit2.GetPane( 0, 0 )
    g_pFileView = m_wndSplit2.GetPane( 0, 1 )

    # Config Load
    g_pDocument.GetDataManager().LoadConfig()

    # Split 완료
    m_bSplit = True

    return True

def ResizeSplitWnd(self) -> None:
    rect: "CRect" = None
    GetClientRect( rect )

    nRow1Height = ( rect.Height() / 4 ) * 3
    nCol1Width = ( rect.Width() / 2 )

    m_wndSplit1.SetRowInfo( 0, nRow1Height, 10 )
    m_wndSplit2.SetColumnInfo( 0, nCol1Width, 10 )

    m_wndSplit1.RecalcLayout()
    m_wndSplit2.RecalcLayout()

def ActivateFrame(self, nCmdShow) -> None:
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    bFirsttime = True

    if bFirsttime:
        bFirsttime = False

        viewwndRect: "RECT" = None
        GetActiveView().GetWindowRect(viewwndRect)

        maptoolbarsize: "SIZE" = None
        maptoolbarsize.cx = 300
        maptoolbarsize.cy = viewwndRect.bottom - viewwndRect.top - 114

        m_wndLayerBar.SetFloatingSize( maptoolbarsize )
        DockControlBar(m_wndLayerBar, AFX_IDW_DOCKBAR_RIGHT)
        m_wndLayerBar.ShowWindow(SW_NORMAL)

    CFrameWnd.ActivateFrame(nCmdShow)
