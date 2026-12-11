# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/SurfaceAttributeDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/SurfaceAttributeDlg.cpp` (549 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SurfaceAttributeDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from GUIEditor import *  # noqa: F403 (it is fine)
from GUIResourceView import *  # noqa: F403 (it is fine)
from SurfaceAttributeDlg import *  # noqa: F403 (it is fine)
from ResourceAttributeDlg import *  # noqa: F403 (it is fine)
from ..surfaceattributedlg import *  # noqa: F403 (it is fine)
from SurfaceLayer import *  # noqa: F403 (it is fine)
from SurfaceListDlg import *  # noqa: F403 (it is fine)
from LayerMisc import *  # noqa: F403 (it is fine)


# CSurfaceAttributeDlg 대화 상자입니다.

def IMPLEMENT_DYNCREATE(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CSurfaceAttributeDlg::IDD, pParent)
        m_bInitialized = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_BN_CLICKED(arg0, OnBnClickedAddSurfacelist):
            def ON_BN_CLICKED(arg0, OnBnClickedFixSurfacelist):
                def END_MESSAGE_MAP():


                    # CSurfaceAttributeDlg 메시지 처리기입니다.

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
                        pRoot.SetCtrlID( PROPERTY_NONE )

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
    pRoot.SetLabelText( _T( "Surface Attribute" ) )
    pRoot.SetCtrlID( PROPERTY_GROUP )

    # ResourceName
    pEdit: "CPropTreeItemEdit" = None
    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pRoot )
    pEdit.SetLabelText( _T( "Name" ) )
    pEdit.SetInfoText( _T( "Surface Name" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatText )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_SURFACENAME )

    # ResourceHandle
    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pRoot )
    pEdit.SetLabelText( _T( "Rsr File" ) )
    pEdit.SetInfoText( _T( "Resource FileName" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatText )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_RESOURCEFILE )

    # FileName
    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pRoot )
    pEdit.SetLabelText( _T( "Rsr Name" ) )
    pEdit.SetInfoText( _T( "Resource Name" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatText )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_RESOURCENAME )

    # Coord
    pTree: "CPropTreeItem" = None
    pTree = m_PropertyTree.InsertItem( CPropTreeItem(), pRoot )
    pTree.Expand()
    pTree.SetLabelText( _T( "Coordinates") )
    pTree.SetCtrlID( PROPERTY_GROUP_COORD )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pTree )
    pEdit.SetLabelText( _T( "x" ) )
    pEdit.SetInfoText( _T( "x Coordinates" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_X )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pTree )
    pEdit.SetLabelText( _T( "y" ) )
    pEdit.SetInfoText( _T( "y Coordinates" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_Y )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pTree )
    pEdit.SetLabelText( _T( "width" ) )
    pEdit.SetInfoText( _T( "width" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_WIDTH )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pTree )
    pEdit.SetLabelText( _T( "height" ) )
    pEdit.SetInfoText( _T( "height" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_HEIGHT )

    # Color
    pTree = m_PropertyTree.InsertItem( CPropTreeItem(), pRoot )
    pTree.SetLabelText( _T( "Color") )
    pTree.SetCtrlID( PROPERTY_GROUP_COLOR )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pTree )
    pEdit.SetLabelText( _T( "r" ) )
    pEdit.SetInfoText( _T( "Red" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)255 )
    pEdit.SetCtrlID( PROPERTY_R )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pTree )
    pEdit.SetLabelText( _T( "g" ) )
    pEdit.SetInfoText( _T( "Green" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)255 )
    pEdit.SetCtrlID( PROPERTY_G )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pTree )
    pEdit.SetLabelText( _T( "b" ) )
    pEdit.SetInfoText( _T( "Blue" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)255 )
    pEdit.SetCtrlID( PROPERTY_B )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pTree )
    pEdit.SetLabelText( _T( "a" ) )
    pEdit.SetInfoText( _T( "Alpha" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)255 )
    pEdit.SetCtrlID( PROPERTY_A )

    # UV
    pTree = m_PropertyTree.InsertItem( CPropTreeItem(), pRoot )
    pTree.Expand()
    pTree.SetLabelText( _T( "UV") )
    pTree.SetCtrlID( PROPERTY_GROUP_UV )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pTree )
    pEdit.SetLabelText( _T( "u1" ) )
    pEdit.SetInfoText( _T( "Left" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_UV_LEFT )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pTree )
    pEdit.SetLabelText( _T( "v1" ) )
    pEdit.SetInfoText( _T( "Top" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_UV_TOP )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pTree )
    pEdit.SetLabelText( _T( "u2" ) )
    pEdit.SetInfoText( _T( "Right" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_UV_RIGHT )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pTree )
    pEdit.SetLabelText( _T( "v2" ) )
    pEdit.SetInfoText( _T( "Bottom" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_UV_BOTTOM )

    # Etc
    pCombo: "CPropTreeItemCombo" = None
    pCombo = m_PropertyTree.InsertItem( CPropTreeItemCombo(), pRoot )
    pCombo.SetLabelText( _T( "Blend" ) )
    pCombo.SetInfoText( _T( "Blend Function" ) )
    pCombo.CreateComboBox( WS_CHILD | WS_VSCROLL | CBS_DROPDOWNLIST )

    pEdit = m_PropertyTree.InsertItem( CPropTreeItemEdit(), pRoot )
    pEdit.SetLabelText( _T( "Handle" ) )
    pEdit.SetInfoText( _T( "Surface Handle" ) )
    pEdit.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )
    pEdit.SetItemValue( (LPARAM)0 )
    pEdit.SetCtrlID( PROPERTY_HANDLE )

    index: "INT" = None
    index = pCombo.AddString( _T( "" ) )
    pCombo.SetItemData( index, 0 )

    pCombo.SetItemValue( (LPARAM)0 )
    pCombo.SetCtrlID( PROPERTY_BLEND )

def SetUV(self, uv) -> None:
    pEdit = m_PropertyTree.FindItem( PROPERTY_UV_LEFT )
    pEdit.SetItemValue( uv.left )

    pEdit = m_PropertyTree.FindItem( PROPERTY_UV_TOP )
    pEdit.SetItemValue( uv.top )

    pEdit = m_PropertyTree.FindItem( PROPERTY_UV_RIGHT )
    pEdit.SetItemValue( uv.right )

    pEdit = m_PropertyTree.FindItem( PROPERTY_UV_BOTTOM )
    pEdit.SetItemValue( uv.bottom )

    m_PropertyTree.UpdatedItems()

def SetRect(self, rect) -> None:
    pEdit = m_PropertyTree.FindItem( PROPERTY_WIDTH )
    pEdit.SetItemValue( rect.Width() )

    pEdit = m_PropertyTree.FindItem( PROPERTY_HEIGHT )
    pEdit.SetItemValue( rect.Height() )

    m_PropertyTree.UpdatedItems()

def OnBnClickedAddSurfacelist(self) -> None:
    # TODO: Add your control notification handler code here
    AddData()
    AddCaptionToList()

def AddCaptionToList(self) -> None:
    pView = CLayerMisc.GetInstance().GetLayer( CLayerMisc.SURFACE_LAYER )
    pDlg = pView.GetRollupDlg( CSurfaceLayer.SURFACELISTDLG )

    pDlg.DisplayList()

def AddData(self) -> None:
    pSurfaceData = SURFACEDATA

    if pSurfaceData == None:
        return

    if not InputData( pSurfaceData ):
        del pSurfaceData
        return

    g_pDocument.GetDataManager().AddSurfaceData( pSurfaceData )

def InputData(self, pSurfaceData, bFix=False */) -> "BOOL":
    pEdit = m_PropertyTree.FindItem( PROPERTY_SURFACENAME )
    CString str( pEdit.GetItemValue() )
    pSurfaceData._strName = str

    pEdit = m_PropertyTree.FindItem( PROPERTY_RESOURCEFILE )
    str = pEdit.GetItemValue()
    pSurfaceData._strResourceFileName = str

    pEdit = m_PropertyTree.FindItem( PROPERTY_RESOURCENAME )
    str = pEdit.GetItemValue()
    pSurfaceData._strResourceName = str

    rcTemp: "CRect" = None
    pEdit = m_PropertyTree.FindItem( PROPERTY_X )
    rcTemp.left = pEdit.GetItemValue()

    pEdit = m_PropertyTree.FindItem( PROPERTY_Y )
    rcTemp.top = pEdit.GetItemValue()

    pEdit = m_PropertyTree.FindItem( PROPERTY_WIDTH )
    rcTemp.right = pEdit.GetItemValue()

    pEdit = m_PropertyTree.FindItem( PROPERTY_HEIGHT )
    rcTemp.bottom = pEdit.GetItemValue()
    pSurfaceData._rcCoord = rcTemp

    pEdit = m_PropertyTree.FindItem( PROPERTY_R )
    pSurfaceData._cRed = pEdit.GetItemValue()

    pEdit = m_PropertyTree.FindItem( PROPERTY_G )
    pSurfaceData._cGreen = pEdit.GetItemValue()

    pEdit = m_PropertyTree.FindItem( PROPERTY_B )
    pSurfaceData._cBlue = pEdit.GetItemValue()

    pEdit = m_PropertyTree.FindItem( PROPERTY_A )
    pSurfaceData._cAlpha = pEdit.GetItemValue()

    pEdit = m_PropertyTree.FindItem( PROPERTY_UV_LEFT )
    rcTemp.left = pEdit.GetItemValue()

    pEdit = m_PropertyTree.FindItem( PROPERTY_UV_TOP )
    rcTemp.top = pEdit.GetItemValue()

    pEdit = m_PropertyTree.FindItem( PROPERTY_UV_RIGHT )
    rcTemp.right = pEdit.GetItemValue()

    pEdit = m_PropertyTree.FindItem( PROPERTY_UV_BOTTOM )
    rcTemp.bottom = pEdit.GetItemValue()
    pSurfaceData._rcUV = rcTemp

    pEdit = m_PropertyTree.FindItem( PROPERTY_HANDLE )
    pSurfaceData._nHandle = pEdit.GetItemValue()

    pEdit = m_PropertyTree.FindItem( PROPERTY_BLEND )
    # 추후 수정.
    pSurfaceData._strBlendFunction = CString( "0" )

    if not InputCheck( pSurfaceData, bFix ):
        return False

    return True

def FillSurfaceProperty(self, pSurfaceData) -> None:
    pView = CLayerMisc.GetInstance().GetLayer( CLayerMisc.RESOURCE_LAYER )
    pDlg = pView.GetRollupDlg( CResourceLayer.RESOURCEATTRIBUTEDLG )

    if not pSurfaceData:
        AfxMessageBox( "The surface does not exist" )
        pDlg.FillResourceProperty( None )
        return

    # 해당하는 리소스파일 로드.
    strFullPath = pSurfaceData._strResourceFileName
    if not g_pDocument.GetDataManager().LoadRsrFile( strFullPath, pSurfaceData._strResourceFileName ):
        strFullPath = g_pDocument.GetDataManager().GetWorkDir() + CString( "\\" ) + pSurfaceData._strResourceFileName

        if not g_pDocument.GetDataManager().LoadRsrFile( strFullPath, pSurfaceData._strResourceFileName ):
            strFullPath = g_pDocument.GetDataManager().GetWorkDir() + CString( "\\gui\\" ) + pSurfaceData._strResourceFileName

            if not g_pDocument.GetDataManager().LoadRsrFile( strFullPath, pSurfaceData._strResourceFileName ):
                strFullPath = g_pDocument.GetDataManager().GetWorkDir() + CString( "\\gui\\Human\\" ) + pSurfaceData._strResourceFileName

                if not g_pDocument.GetDataManager().LoadRsrFile( strFullPath, pSurfaceData._strResourceFileName ):
                    AfxMessageBox( "The resource file does not exist" )

    # 해당하는 리소스 로드. ( 그림은 리소스에서 로드됨 )
    pResourceData = g_pDocument.GetDataManager().GetResourceData( pSurfaceData._strResourceName )
    if pResourceData:
        pDlg.FillResourceProperty( pResourceData )

    # 데이터 표시
    pEdit = m_PropertyTree.FindItem( PROPERTY_SURFACENAME )
    pEdit.SetItemValue( ( pSurfaceData._strName ) )

    pEdit = m_PropertyTree.FindItem( PROPERTY_RESOURCEFILE )
    pEdit.SetItemValue( ( pSurfaceData._strResourceFileName ) )

    pEdit = m_PropertyTree.FindItem( PROPERTY_RESOURCENAME )
    pEdit.SetItemValue( ( pSurfaceData._strResourceName ) )

    pEdit = m_PropertyTree.FindItem( PROPERTY_X )
    pEdit.SetItemValue( pSurfaceData._rcCoord.left )

    pEdit = m_PropertyTree.FindItem( PROPERTY_Y )
    pEdit.SetItemValue( pSurfaceData._rcCoord.top )

    pEdit = m_PropertyTree.FindItem( PROPERTY_WIDTH )
    pEdit.SetItemValue( pSurfaceData._rcCoord.right )

    pEdit = m_PropertyTree.FindItem( PROPERTY_HEIGHT )
    pEdit.SetItemValue( pSurfaceData._rcCoord.bottom )

    pEdit = m_PropertyTree.FindItem( PROPERTY_R )
    pEdit.SetItemValue( pSurfaceData._cRed )

    pEdit = m_PropertyTree.FindItem( PROPERTY_G )
    pEdit.SetItemValue( pSurfaceData._cGreen )

    pEdit = m_PropertyTree.FindItem( PROPERTY_B )
    pEdit.SetItemValue( pSurfaceData._cBlue )

    pEdit = m_PropertyTree.FindItem( PROPERTY_A )
    pEdit.SetItemValue( pSurfaceData._cAlpha )

    pEdit = m_PropertyTree.FindItem( PROPERTY_UV_LEFT )
    pEdit.SetItemValue( pSurfaceData._rcUV.left )

    pEdit = m_PropertyTree.FindItem( PROPERTY_UV_TOP )
    pEdit.SetItemValue( pSurfaceData._rcUV.top )

    pEdit = m_PropertyTree.FindItem( PROPERTY_UV_RIGHT )
    pEdit.SetItemValue( pSurfaceData._rcUV.right )

    pEdit = m_PropertyTree.FindItem( PROPERTY_UV_BOTTOM )
    pEdit.SetItemValue( pSurfaceData._rcUV.bottom )

    pEdit = m_PropertyTree.FindItem( PROPERTY_HANDLE )
    pEdit.SetItemValue( pSurfaceData._nHandle )

    pEdit = m_PropertyTree.FindItem( PROPERTY_BLEND )
    # 추후 수정.
    pEdit.SetItemValue( (LPARAM)0 )

    m_PropertyTree.UpdatedItems()

    # 선택박스 설정
    g_pResourceView.SetSelectBox( pSurfaceData._rcUV )

def OnBnClickedFixSurfacelist(self) -> None:
    # TODO: Add your control notification handler code here
    pView = CLayerMisc.GetInstance().GetLayer( CLayerMisc.SURFACE_LAYER )
    pDlg = pView.GetRollupDlg( CSurfaceLayer.SURFACELISTDLG )

    nFocusID = pDlg.GetFocusID()

    if nFocusID < 1:
        AfxMessageBox( "Click the item to edit" )
        return

    pData = g_pDocument.GetDataManager().GetSurfaceData( nFocusID )

    if not pData:
        return

    if not InputData( pData, True ):
        return

    pDlg.DisplayList()

def SetResourceInfo(self, strResourcename, strResourceFilename) -> None:
    pEdit = m_PropertyTree.FindItem( PROPERTY_RESOURCEFILE )
    pEdit.SetItemValue( ( strResourceFilename ) )

    pEdit = m_PropertyTree.FindItem( PROPERTY_RESOURCENAME )
    pEdit.SetItemValue( ( strResourcename ) )

    m_PropertyTree.UpdatedItems()

def SetName(self, strName) -> None:
    pEdit = m_PropertyTree.FindItem( PROPERTY_SURFACENAME )
    pEdit.SetItemValue( ( strName ) )

def InputCheck(self, pSurfaceData, bFix=False */) -> "BOOL":
    if pSurfaceData._strName == CString( "" ):
        AfxMessageBox( "A name must be entered" )
        return False

    if g_pDocument.GetDataManager().GetSurfaceData( pSurfaceData._strName ) and not bFix:
        AfxMessageBox( "The same name cannot be used twice" )
        return False

    if pSurfaceData._strResourceName == CString( "" ) or pSurfaceData._strResourceFileName == CString( "" ):
        AfxMessageBox( "리소스정보가 없습니다\n리소스파일을 로드하세요" )
        return False

    return True
