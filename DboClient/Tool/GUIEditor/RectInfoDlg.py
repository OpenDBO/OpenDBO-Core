# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/RectInfoDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/RectInfoDlg.cpp` (253 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# RectInfoDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from GUIEditor import *  # noqa: F403 (it is fine)
from RectInfoDlg import *  # noqa: F403 (it is fine)
from ..rectinfodlg import *  # noqa: F403 (it is fine)
from CDevILMFCMemDC import *  # noqa: F403 (it is fine)


# CRectInfoDlg 대화 상자입니다.

def IMPLEMENT_DYNCREATE(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CRectInfoDlg::IDD, pParent)
        m_bInitialized = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def END_MESSAGE_MAP():


            # CRectInfoDlg 메시지 처리기입니다.

            def OnInitDialog(self) -> "BOOL":
                CDialog.OnInitDialog()

                # TODO:  여기에 추가 초기화 작업을 추가합니다.
                dwStyle: "DWORD" = None
                rc: "CRect" = None

                # PTS_NOTIFY - CPropTree will send notification messages to the parent window
                dwStyle = WS_CHILD | WS_VISIBLE | PTS_NOTIFY

                # Init the control's size to cover the entire client area
                pWindow = GetDlgItem( IDC_PROPERTY_RECTINFO )
                if pWindow:
                    pWindow.GetWindowRect( rc )
                    ScreenToClient( rc )

                #Create CPropTree Control
                m_PropertyTree.Create( dwStyle, rc, self, IDC_PROPERTY_RECTINFO )

                # Initialize Item
                pRoot: "CPropTreeItem" = None
                pRoot = m_PropertyTree.InsertItem( CPropTreeItem() )
                pRoot.SetLabelText( _T( "No Selected" ) )

                # End of Initialize
                m_bInitialized = True

                InitProperty()

                return True  # return TRUE unless you set the focus to a control
                # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if m_bInitialized:
        pWindow = GetDlgItem( IDC_PROPERTY_RECTINFO )
        if pWindow:
            rc: "CRect" = None
            pWindow.GetWindowRect(rc)
            ScreenToClient( rc )
            rc.right = rc.left + cx
            pWindow.MoveWindow( rc.left, rc.top, cx, rc.Height() )

            if .IsWindow( m_PropertyTree.GetSafeHwnd() ):
                m_PropertyTree.MoveWindow( rc )

def InitProperty(self) -> None:
    m_PropertyTree.DeleteAllItems()

    # Title
    pRoot = m_PropertyTree.InsertItem( CPropTreeItem() )
    pRoot.Expand()
    pRoot.SetLabelText( _T( "Mouse and Rect Info" ) )
    pRoot.SetCtrlID( PROPERTY_CAPTION )

    # Mouse Point
    pStatic: "CPropTreeItemStatic" = None
    pStatic = m_PropertyTree.InsertItem( CPropTreeItemStatic(), pRoot )
    pStatic.SetLabelText( _T( "Mouse" ) )
    pStatic.SetInfoText( _T( "Mouse Coordinates" ) )
    pStatic.SetItemValue( (LPARAM)0 )
    pStatic.SetCtrlID( PROPERTY_MOUSEPT )

    # Select Rect
    pTree = m_PropertyTree.InsertItem( CPropTreeItem(), pRoot )
    pTree.Expand()
    pTree.SetLabelText( _T( "Selected Rect" ) )
    pTree.SetCtrlID( PROPERTY_GROUP_RECT )

    pStatic = m_PropertyTree.InsertItem( CPropTreeItemStatic(), pTree )
    pStatic.SetLabelText( _T( "X, Y" ) )
    pStatic.SetInfoText( _T( "Rect Coordinates" ) )
    pStatic.SetItemValue( (LPARAM)0 )
    pStatic.SetCtrlID( PROPERTY_RECT_XY )

    pStatic = m_PropertyTree.InsertItem( CPropTreeItemStatic(), pTree )
    pStatic.SetLabelText( _T( "Width, Height" ) )
    pStatic.SetInfoText( _T( "Rect Coordinates" ) )
    pStatic.SetItemValue( (LPARAM)0 )
    pStatic.SetCtrlID( PROPERTY_RECT_WH )

    pStatic = m_PropertyTree.InsertItem( CPropTreeItemStatic(), pTree )
    pStatic.SetLabelText( _T( "RGBA" ) )
    pStatic.SetInfoText( _T( "RGBA" ) )
    pStatic.SetItemValue( (LPARAM)0 )
    pStatic.SetCtrlID( PROPERTY_RGBA )

    #// for Test
    #pStatic = (CPropTreeItemStatic*)m_PropertyTree.InsertItem( new CPropTreeItemStatic(), pRoot );
    #pStatic->SetLabelText( _T( "OriMouse" ) );
    #pStatic->SetInfoText( _T( "Original Mouse Coordinates" ) );
    #pStatic->SetItemValue( (LPARAM)0 );
    #pStatic->SetCtrlID( PROPERTY_ORIMOUSE );

    #pStatic = (CPropTreeItemStatic*)m_PropertyTree.InsertItem( new CPropTreeItemStatic(), pRoot );
    #pStatic->SetLabelText( _T( "Offset" ) );
    #pStatic->SetInfoText( _T( "Mouse Point" ) );
    #pStatic->SetItemValue( (LPARAM)0 );
    #pStatic->SetCtrlID( PROPERTY_OFFSET );

    #pStatic = (CPropTreeItemStatic*)m_PropertyTree.InsertItem( new CPropTreeItemStatic(), pRoot );
    #pStatic->SetLabelText( _T( "SrcRect" ) );
    #pStatic->SetInfoText( _T( "Displayed Rect" ) );
    #pStatic->SetItemValue( (LPARAM)0 );
    #pStatic->SetCtrlID( PROPERTY_SRCRECT );

    #pStatic = (CPropTreeItemStatic*)m_PropertyTree.InsertItem( new CPropTreeItemStatic(), pRoot );
    #pStatic->SetLabelText( _T( "ClientRect" ) );
    #pStatic->SetInfoText( _T( "Client Rect" ) );
    #pStatic->SetItemValue( (LPARAM)0 );
    #pStatic->SetCtrlID( PROPERTY_CLIENTRECT );

def SetMousePoint(self, point) -> None:
    # MousePoint
    pStatic = m_PropertyTree.FindItem( PROPERTY_MOUSEPT )
    buf = [None] * 256  # was char[256]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    sprintf_s( buf, 256, "x : %d y : %d", point.x, point.y )
    # #else
    sprintf( buf, "x : %d y : %d", point.x, point.y )
    # #endif
    pStatic.SetItemValue( buf )

    # RGBA
    BYTE r,g,b,a
    bResult = g_DevILImage.GetPixel( point.x, point.y, r, g, b, a )

    pStatic = m_PropertyTree.FindItem( PROPERTY_RGBA )
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    if bResult:
        sprintf_s( buf, 256, "r:%d g:%d b:%d a:%d", r, g, b, a )
    else:
        sprintf_s( buf, 256, "Out of Region" )
    # #else
    if bResult:
        sprintf( buf, "r:%d g:%d b:%d a:%d", r, g, b, a )
    else:
        sprintf( buf, "Out of Region" )
    # #endif
    pStatic.SetItemValue( buf )
    m_PropertyTree.UpdatedItems()

#void CRectInfoDlg::SetOriMousePoint( CPoint& point )
#{
#	CPropTreeItemStatic* pStatic = (CPropTreeItemStatic*)m_PropertyTree.FindItem( PROPERTY_ORIMOUSE );
#	char buf[256];
#	sprintf( buf, "x : %d y : %d", point.x, point.y );
#	pStatic->SetItemValue( (LPARAM)buf );
#	m_PropertyTree.UpdatedItems();
#}

#void CRectInfoDlg::SetOffset( CPoint& offset )
#{
#	CPropTreeItemStatic* pStatic = (CPropTreeItemStatic*)m_PropertyTree.FindItem( PROPERTY_OFFSET );
#	char buf[256];
#	sprintf( buf, "x : %d y : %d", offset.x, offset.y );
#	pStatic->SetItemValue( (LPARAM)buf );
#	m_PropertyTree.UpdatedItems();
#}

def SetSelectedRect(self, rect) -> None:
    pStatic = m_PropertyTree.FindItem( PROPERTY_RECT_XY )
    buf = [None] * 256  # was char[256]

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s( buf, 256, "x : %d y : %d", rect.left, rect.top )
    # #else
    sprintf( buf, "x : %d y : %d", rect.left, rect.top )
    # #endif
    pStatic.SetItemValue( buf )

    pStatic = m_PropertyTree.FindItem( PROPERTY_RECT_WH )
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s( buf, 256, "w : %d h : %d", rect.Width(), rect.Height() )
    # #else
    sprintf( buf, "w : %d h : %d", rect.Width(), rect.Height() )
    # #endif
    pStatic.SetItemValue( buf )

    m_PropertyTree.UpdatedItems()

#void CRectInfoDlg::SetSrcRect( CRect& rect )
#{
#	CPropTreeItemStatic* pStatic = (CPropTreeItemStatic*)m_PropertyTree.FindItem( PROPERTY_SRCRECT );
#	char buf[256];
#	sprintf( buf, "x : %d y : %d width : %d height : %d", rect.left, rect.top, rect.right, rect.bottom );
#	pStatic->SetItemValue( (LPARAM)buf );
#	m_PropertyTree.UpdatedItems();
#}
#
#void CRectInfoDlg::SetClientRect( CRect& rect )
#{
#	CPropTreeItemStatic* pStatic = (CPropTreeItemStatic*)m_PropertyTree.FindItem( PROPERTY_CLIENTRECT );
#	char buf[256];
#	sprintf( buf, "x : %d y : %d width : %d height : %d", rect.left, rect.top, rect.right, rect.bottom );
#	pStatic->SetItemValue( (LPARAM)buf );
#	m_PropertyTree.UpdatedItems();
#}
