# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/ResourceAttributeDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/ResourceAttributeDlg.cpp` (294 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ResourceAttributeDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from GUIEditor import *  # noqa: F403 (it is fine)
from ResourceAttributeDlg import *  # noqa: F403 (it is fine)
from ..resourceattributedlg import *  # noqa: F403 (it is fine)
from ResourceLayer import *  # noqa: F403 (it is fine)
from LayerMisc import *  # noqa: F403 (it is fine)
from ResourceListDlg import *  # noqa: F403 (it is fine)
from GUIResourceView import *  # noqa: F403 (it is fine)


# CResourceAttributeDlg 대화 상자입니다.

def IMPLEMENT_DYNCREATE(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CResourceAttributeDlg::IDD, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_BN_CLICKED(arg0, arg1):
            def ON_BN_CLICKED(arg0, OnBnClickedFixResourcelist):
                def END_MESSAGE_MAP():


                    # CResourceAttributeDlg 메시지 처리기입니다.

                    def OnInitDialog(self) -> "BOOL":
                        CDialog.OnInitDialog()

                        # TODO:  여기에 추가 초기화 작업을 추가합니다.
                        dwStyle: "DWORD" = None
                        rc: "CRect" = None

                        # PTS_NOTIFY - CPropTree will send notification messages to the parent window
                        dwStyle = WS_CHILD | WS_VISIBLE | PTS_NOTIFY

                        # Init the control's size to cover the entire client area
                        pWindow = GetDlgItem( IDC_PROPERTY_STATIC )
                        if pWindow:
                            pWindow.GetWindowRect( rc )
                            ScreenToClient( rc )

                        #Create CPropTree Control
                        m_PropertyTree.Create( dwStyle, rc, self, IDC_PROPERTY_STATIC )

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
        pWindow = GetDlgItem( IDC_PROPERTY_STATIC )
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
    pRoot.SetLabelText( _T( "Resource Attribute" ) )
    pRoot.SetCtrlID( PROPERTY_CAPTION )

    # ResourceName
    pEdit: "CPropTreeItemEdit" = None
    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pRoot )
    pEdit.SetLabelText( _T( "Name" ) )
    pEdit.SetInfoText( _T( "Resource Name" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatText )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_RESOURCENAME )

    # ResourceHandle
    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pRoot )
    pEdit.SetLabelText( _T( "Handle" ) )
    pEdit.SetInfoText( _T( "Resource Handle" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_HANDLE )

    # FileName
    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pRoot )
    pEdit.SetLabelText( _T( "FileName" ) )
    pEdit.SetInfoText( _T( "Resource Filename" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatText )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_FILENAME )


def SetFileName(self, szFileName) -> None:
    pEdit = m_PropertyTree.FindItem( PROPERTY_FILENAME )
    pEdit.SetItemValue( szFileName )
    m_PropertyTree.UpdatedItems()

def SetBlank(self) -> None:
    pEdit = m_PropertyTree.FindItem( PROPERTY_RESOURCENAME )
    pEdit.SetItemValue( (LPARAM)"" )

    pEdit = m_PropertyTree.FindItem( PROPERTY_HANDLE )
    pEdit.SetItemValue( (LPARAM)0 )

    pEdit = m_PropertyTree.FindItem( PROPERTY_FILENAME )
    pEdit.SetItemValue( (LPARAM)"" )

    m_PropertyTree.UpdateData()


def OnBnClickedAddResourlist(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    AddData()
    AddCaptionToList()

def AddCaptionToList(self) -> None:
    pView = CLayerMisc.GetInstance().GetLayer( CLayerMisc.RESOURCE_LAYER )
    pDlg = pView.GetRollupDlg( CResourceLayer.RESOURCELISTDLG )

    pDlg.DisplayList()

def AddData(self) -> None:
    pResourceData = RESOURCEDATA

    if pResourceData == None:
        return

    if not InputData( pResourceData ):
        del pResourceData
        return

    g_pDocument.GetDataManager().AddResourceData( pResourceData )

def InputData(self, pResourceData, bFix=False */) -> "BOOL":
    pEdit = m_PropertyTree.FindItem( PROPERTY_RESOURCENAME )
    CString str( pEdit.GetItemValue() )
    pResourceData._strName = str

    pEdit = m_PropertyTree.FindItem( PROPERTY_HANDLE )
    pResourceData._nHandle = pEdit.GetItemValue()

    pEdit = m_PropertyTree.FindItem( PROPERTY_FILENAME )
    str = pEdit.GetItemValue()
    pResourceData._strFileName = str

    if not InputCheck( pResourceData, bFix ):
        return False

    return True

def FillResourceProperty(self, pResourceData) -> None:
    if not pResourceData:
        AfxMessageBox( "The resource does not exist" )
        g_pResourceView.LoadImage( CString( "" ), CString( "" ) )
        return

    # 해당하는 그림 표시.
    strFullPath = pResourceData._strFileName
    if not g_pResourceView.LoadImage( strFullPath, pResourceData._strFileName ):
        strFullPath = g_pDocument.GetDataManager().GetWorkDir() + CString( "\\" ) + pResourceData._strFileName

        if not g_pResourceView.LoadImage( strFullPath, pResourceData._strFileName ):
            strFullPath = g_pDocument.GetDataManager().GetWorkDir() + CString( "\\texture\\gui\\" ) + pResourceData._strFileName

            if not g_pResourceView.LoadImage( strFullPath, pResourceData._strFileName ):
                AfxMessageBox( "The image does not exist" )

    # 데이터 표시.
    pEdit = m_PropertyTree.FindItem( PROPERTY_RESOURCENAME )
    pEdit.SetItemValue( ( pResourceData._strName ) )

    pEdit = m_PropertyTree.FindItem( PROPERTY_HANDLE )
    pEdit.SetItemValue( pResourceData._nHandle )

    pEdit = m_PropertyTree.FindItem( PROPERTY_FILENAME )
    pEdit.SetItemValue( ( pResourceData._strFileName ) )

    m_PropertyTree.UpdatedItems()

def OnBnClickedFixResourcelist(self) -> None:
    # TODO: Add your control notification handler code here
    pView = CLayerMisc.GetInstance().GetLayer( CLayerMisc.RESOURCE_LAYER )
    pDlg = pView.GetRollupDlg( CResourceLayer.RESOURCELISTDLG )

    nFocusID = pDlg.GetFocusID()

    if nFocusID < 1:
        AfxMessageBox( "Click the item to edit" )
        return

    pData = g_pDocument.GetDataManager().GetResourceData( nFocusID )

    if not pData:
        return

    if not InputData( pData, True ):
        return

    pDlg.DisplayList()

def InputCheck(self, pResourceData, bFIX=False */) -> "BOOL":
    if pResourceData._strName == CString( "" ):
        AfxMessageBox( "A name must be entered" )
        return False

    if g_pDocument.GetDataManager().GetResourceData( pResourceData._strName ) and not bFIX:
        AfxMessageBox( "The same name cannot be used twice" )
        return False

    if pResourceData._strFileName == CString( "" ):
        AfxMessageBox( "A file name must be entered" )
        return False

    return True
