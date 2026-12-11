# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/AttributePane.py

Python module, lovingly hand-ported from `DboClient/Tool/2DParticleEditor/AttributePane.cpp` (592 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AttributePane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from 2DParticleEditor import *  # noqa: F403 (it is fine)
from 2DPArticleGlobal import *  # noqa: F403 (it is fine)
from 2DParticleApp import *  # noqa: F403 (it is fine)
from 2DParticleEditorDoc import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

# Panes
from PropertiesPane import *  # noqa: F403 (it is fine)
from AttributePane import *  # noqa: F403 (it is fine)

# Dialogs
from AttrRenameDlg import *  # noqa: F403 (it is fine)

#
from gui_particle_doc import *  # noqa: F403 (it is fine)

def IsName(self, szName, hSelectedItem) -> "BOOL":
    if not hSelectedItem:
        return False

    # 중복 이름 검사
    hParentItem = GetParentItem( hSelectedItem )

    hSiblingItem = GetChildItem( hParentItem )
    while hSiblingItem:
        if _strcmpi( szName.GetBuffer(), GetItemText( hSiblingItem ).GetBuffer() ) == 0:
            return True

        hSiblingItem = GetNextSiblingItem( hSiblingItem )

    return False

# CAttributePane::CAttrButeTree 메시지 처리기
def BEGIN_MESSAGE_MAP(CAttributeTree, arg1):
    def ON_NOTIFY_REFLECT(arg0, OnTvnSelchanged):
        def ON_NOTIFY_REFLECT(arg0, OnNMDblclk):
            def ON_WM_DESTROY():
                def END_MESSAGE_MAP():

                    #
                    # \brief 트리의 다른 항목을 선택했을 때 발생
                    def OnTvnSelchanged(self, pNMHDR, pResult) -> None:
                        pNMTreeView = LPNMTREEVIEW(pNMHDR)
                        # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

                        pMainFrame = AfxGetMainWnd()
                        pPropertyPane = pMainFrame.GetPropertiesPane()

                        hItem = GetSelectedItem()
                        if hItem:
                            # 항목을 선택 했을 경우 현재 항목이 ATTR_TREE_PARTICLE 이라면 프로퍼티에 Active 프로퍼티 포인터로 보내준다.
                            pData = GetItemData( hItem )
                            if pData:
                                if pData.byType == ATTR_TREE_PARTICLE:
                                    if pData.pData:
                                        pItem = (gui.CParticleItem*)pData.pData

                                        pPropertyPane.SetActiveProperty( pItem )
                                else:
                                    pPropertyPane.DeActiveProperty()
                        else:
                            pPropertyPane.DeActiveProperty()

                        *pResult = 0

#
# \brief 트리를 더블 클릭 했을 때 발생
def OnNMDblclk(self, pNMHDR, pResult) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    hSelectedItem = GetSelectedItem()
    if hSelectedItem:
        dlg: "CAttrRenameDlg" = None
        dlg.m_strRename.Format( _T("%s"), GetItemText( hSelectedItem ).GetBuffer() )
        rect: "CRect" = None
        GetItemRect( hSelectedItem, rect, True )

        if rect.Width() < 100:
            rect.right = rect.left + 100

        rtScreen: "CRect" = None
        GetWindowRect( rtScreen )

        rect.MoveToX( rect.left + rtScreen.left )
        rect.MoveToY( rect.top + rtScreen.top )
        dlg.SetPrePosition( rect )
        if dlg.DoModal() == IDOK:
            if dlg.m_strRename.Compare( GetItemText( hSelectedItem ).GetBuffer() ) != 0:
                # 이름 중복 검사
                if IsName( dlg.m_strRename, hSelectedItem ):
                    AfxMessageBox( _T("There is currently the same name in depth."), MB_OK )
                    *pResult = 0
                    return

                while strpbrk( dlg.m_strRename.GetBuffer(), "\t\n " ):
                    AfxMessageBox( _T("The name must not contain spaces."), MB_OK )

                    if dlg.DoModal() == IDCANCEL:
                        *pResult = 0
                        return

            # 현재 Doc에서 셀렉트된 아이템을 꺼내온다.
            pData = GetItemData( hSelectedItem )
            if pData == None:
                return

            # 그룹의 이름 변경
            if pData.byType == ATTR_TREE_GROUP:
                pGroup = gui.GetParticleDoc().GetReplaceGroupKey( GetItemText( hSelectedItem ), dlg.m_strRename )
                if pGroup == None:
                    ASSERT( 0 and "void CAttributePane::CAttributeTree::OnNMDblclk " )
            # 파티클의 이름 변경
            elif pData.byType == ATTR_TREE_PARTICLE:
                hParentItem = GetParentItem( hSelectedItem )

                pGroup = gui.GetParticleDoc().GetParticleGroup( GetItemText( hParentItem ) )
                if pGroup:
                    pGroup.GetReplaceItemKey( GetItemText( hSelectedItem ), dlg.m_strRename )

            SetItemText( hSelectedItem, dlg.m_strRename )

    *pResult = 0

def OnDestroy(self) -> None:
    CTreeCtrl.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.




def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

# CAttributePane 메시지 처리기
def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_DESTROY():
            def ON_WM_SIZE():
                def ON_COMMAND(arg0, arg1):
                    def ON_UPDATE_COMMAND_UI(arg0, arg1):
                        def ON_COMMAND(arg0, arg1):
                            def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                def ON_COMMAND(arg0, arg1):
                                    def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                        def ON_COMMAND(arg0, arg1):
                                            def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                def END_MESSAGE_MAP():

                                                    def LoadTree(self, pDoc) -> None:
                                                        DeleteAllTreeItemData()

                                                        if pDoc == None:
                                                            return

                                                        # 파티클 그룹을 읽어온다.
                                                        pGroup = pDoc.GetFirstGroup()
                                                        hCurrentGroup: "HTREEITEM" = None
                                                        while pGroup:
                                                            pData = SAttrTreeData
                                                            pData.byType = ATTR_TREE_GROUP
                                                            pData.pData = pGroup

                                                            hCurrentGroup = m_WndTreeCtrl.InsertItem( pGroup.GetName().c_str(), 0, 0, TVI_ROOT )
                                                            m_WndTreeCtrl.SetItemData( hCurrentGroup, pData )

                                                            # 파티클 그룹에 있는 파티클들을 순회하며 각종 속성들을 읽어온다. :: 동작하는지 확인 해야함
                                                            pItem = pGroup.GetFirstParticle()
                                                            while pItem:
                                                                pData = SAttrTreeData
                                                                pData.byType = ATTR_TREE_PARTICLE
                                                                pData.pData = pItem

                                                                hItem = m_WndTreeCtrl.InsertItem( pItem.GetName().c_str(), 1, 1, hCurrentGroup )
                                                                m_WndTreeCtrl.SetItemData( hItem, pData )

                                                                pItem = pGroup.GetNextParticle()
                                                            pGroup = pDoc.GetNextGroup()

def OnCreate(self, lpCreateStruct) -> "int":
    if CDockablePane.OnCreate(lpCreateStruct) == -1:
        return -1

    # the toolbar of the pane: its commands go to the pane, not through the frame
    m_wndToolBar.Create( self, AFX_DEFAULT_TOOLBAR_STYLE, IDR_ATTRIBUTE )
    m_wndToolBar.LoadToolBar( IDR_ATTRIBUTE, 0, 0, True )
    m_wndToolBar.SetPaneStyle( (m_wndToolBar.GetPaneStyle() | CBRS_TOOLTIPS | CBRS_FLYBY) & ~(CBRS_GRIPPER | CBRS_SIZE_DYNAMIC | CBRS_BORDER_TOP | CBRS_BORDER_BOTTOM | CBRS_BORDER_LEFT | CBRS_BORDER_RIGHT) )
    m_wndToolBar.SetOwner( self )
    m_wndToolBar.SetRouteCommandsViaFrame( False )

    # group and particle icons, with alpha
    hIcons = (HBITMAP).LoadImage( AfxGetResourceHandle(), MAKEINTRESOURCE(IDB_BITMAP_ICONS), IMAGE_BITMAP, 0, 0, LR_CREATEDIBSECTION )
    m_ilTreeIcons.Create( 16, 16, ILC_COLOR32, 0, 0 )
    if hIcons:
        bmp: "CBitmap" = None
        bmp.Attach( hIcons )
        m_ilTreeIcons.Add( bmp, None )

    # 트리 생성
    # TODO:  여기에 특수화된 작성 코드를 추가합니다.
    if not m_WndTreeCtrl.Create( WS_CLIPCHILDREN | WS_CLIPSIBLINGS | WS_VISIBLE | TVS_HASLINES | TVS_LINESATROOT | TVS_HASBUTTONS | TVS_SHOWSELALWAYS, CRect( 0, 0, 0, 0 ), self, IDC_ATTRIBUTE_TREE ):
        TRACE0("Failed to create attribute tree control\n")
        return -1

    m_WndTreeCtrl.SetImageList( m_ilTreeIcons, TVSIL_NORMAL )

    return 0

def OnDestroy(self) -> None:
    CDockablePane.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    DeleteAllTreeItemData()

def OnSize(self, nType, cx, cy) -> None:
    CDockablePane.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    # 툴바를 그리고 그 밑에 트리가 위치하게 한다.
    CSize sz(0)
    if m_wndToolBar.GetSafeHwnd():
        sz = m_wndToolBar.CalcFixedLayout( False, True )

        m_wndToolBar.SetWindowPos( None, 0, 0, cx, sz.cy, SWP_NOACTIVATE | SWP_NOZORDER )

    if m_WndTreeCtrl.GetSafeHwnd():
        m_WndTreeCtrl.MoveWindow( 0, sz.cy, cx, cy - sz.cy )

def DeleteTreeItemData(self, hItem) -> None:
    if hItem == None:
        return

    pData = m_WndTreeCtrl.GetItemData(hItem)
    if pData:
        del pData
        pData = None
    m_WndTreeCtrl.SetItemData( hItem, 0 )

def DeleteTreeChildItemData(self, hItem) -> None:
    hSiblingItem = hItem
    while hSiblingItem:
        hChildItem = m_WndTreeCtrl.GetChildItem( hSiblingItem )
        if hChildItem:
            DeleteTreeChildItemData( hChildItem )

        DeleteTreeItemData( hSiblingItem )
        hSiblingItem = m_WndTreeCtrl.GetNextSiblingItem( hSiblingItem )

def DeleteTreeSelectedItemData(self, hItem) -> None:
    if hItem == None:
        return

    hChildItem = m_WndTreeCtrl.GetChildItem( hItem )
    if hChildItem:
        DeleteTreeChildItemData( hChildItem )

    DeleteTreeItemData( hItem )

def DeleteAllTreeItemData(self) -> None:
    hRootItem = m_WndTreeCtrl.GetRootItem()
    if hRootItem == None:
        return

    m_WndTreeCtrl.GetItemData(hRootItem)

    DeleteTreeItemData(hRootItem)

    hSiblingItem = hRootItem

    while hSiblingItem:
        hChildItem = m_WndTreeCtrl.GetChildItem( hSiblingItem )
        if hChildItem:
            DeleteTreeChildItemData( hChildItem )

        DeleteTreeItemData(hSiblingItem)
        hPrevItem = hSiblingItem
        hSiblingItem = m_WndTreeCtrl.GetNextSiblingItem(hSiblingItem)
        m_WndTreeCtrl.DeleteItem( hPrevItem )

#
# \brief 파티클 그룹을 추가한다.
def OnAttrGAdd(self) -> None:
    nParticleGroupID = 1

    pData = SAttrTreeData
    pData.byType = ATTR_TREE_GROUP
    pData.pData = None

    tChar = [None] * 256  # was TCHAR[256]
    _stprintf_s( tChar, 256, _T( "ParticleGroup%d" ), nParticleGroupID += 1 )

    hRootItem = m_WndTreeCtrl.GetRootItem()

    while m_WndTreeCtrl.IsName( tChar, hRootItem ):
        _stprintf_s( tChar, 256, _T( "ParticleGroup%d" ), nParticleGroupID += 1 )

    pGroup = gui.GetParticleDoc().AddParticleGroup( tChar )
    if pGroup == None:
        return

    pData.pData = pGroup

    hItem = m_WndTreeCtrl.InsertItem( tChar, 0, 0, TVI_ROOT )
    m_WndTreeCtrl.SetItemData( hItem, pData )

def OnUpdateAttrGAdd(self, pCmdUI) -> None:
    pass  # TODO(snake): port the rest of this


#
# \brief 파티클 그룹에 파티클을 추가한다.
def OnAttrPAdd(self) -> None:
    nParticleID = 1

    hItem = m_WndTreeCtrl.GetSelectedItem()
    if hItem:
        pData = m_WndTreeCtrl.GetItemData( hItem )
        if pData == None:
            return

        if pData.byType == ATTR_TREE_GROUP:
            pSetData = SAttrTreeData
            pSetData.byType = ATTR_TREE_PARTICLE

            pGroup = (gui.CParticleGroup*)pData.pData
            if pGroup == None:
                return

            tChar = [None] * 256  # was TCHAR[256]
            _stprintf_s( tChar, 256, _T( "Particle%d" ), nParticleID += 1 )

            while m_WndTreeCtrl.IsName( tChar, m_WndTreeCtrl.GetChildItem( hItem ) ):
                _stprintf_s( tChar, 256, _T( "Particle%d" ), nParticleID += 1 )

            pItem = pGroup.AddParticle( tChar )
            pSetData.pData = pItem

            hAddItem = m_WndTreeCtrl.InsertItem( tChar, 1, 1, hItem)
            m_WndTreeCtrl.SetItemData( hAddItem, pSetData )
            m_WndTreeCtrl.Expand( hItem, TVE_EXPAND )

def OnUpdateAttrPadd(self, pCmdUI) -> None:
    hSelectedItem = m_WndTreeCtrl.GetSelectedItem()
    if hSelectedItem:
        pData = m_WndTreeCtrl.GetItemData( hSelectedItem )
        if pData == None:
            return

        if pData.byType == ATTR_TREE_GROUP:
            pCmdUI.Enable(True)
        else:
            pCmdUI.Enable(False)
    else:
        pCmdUI.Enable(False)

def OnAttrDel(self) -> None:
    if AfxMessageBox( "Are you sure you want to delete?", MB_YESNO | MB_DEFBUTTON2 | MB_ICONQUESTION ) == IDNO:
        return

    hSelectedItem = m_WndTreeCtrl.GetSelectedItem()
    if hSelectedItem:
        pData = m_WndTreeCtrl.GetItemData( hSelectedItem )
        if pData == None:
            return

        if pData.pData == None:
            return

        if pData.byType == ATTR_TREE_GROUP:
            pGroup = (gui.CParticleGroup*)pData.pData
            gui.GetParticleDoc().DelParticleGroup( pGroup.GetName().c_str() )
        elif pData.byType == ATTR_TREE_PARTICLE:
            hParentItem = m_WndTreeCtrl.GetParentItem( hSelectedItem )
            if not hParentItem:
                return

            pGroup = gui.GetParticleDoc().GetParticleGroup( m_WndTreeCtrl.GetItemText( hParentItem ).GetBuffer() )
            if pGroup == None or pData.pData == None:
                return

            pItem = (gui.CParticleItem*)pData.pData
            if pItem == None:
                return

            gui.GetParticleDoc().DelParticle( pGroup.GetName().c_str(), pItem.GetName().c_str() )

        DeleteTreeSelectedItemData( hSelectedItem )
        m_WndTreeCtrl.DeleteItem( hSelectedItem )

def OnUpdateAttrDel(self, pCmdUI) -> None:
    hSelectedItem = m_WndTreeCtrl.GetSelectedItem()
    if hSelectedItem:
        pCmdUI.Enable(True)
    else:
        pCmdUI.Enable(False)

#
# \brief DOC에 파티클들을 저장한다.
def OnAttrPlay(self) -> None:
    hSelectedItem = m_WndTreeCtrl.GetSelectedItem()
    if hSelectedItem:
        pData = m_WndTreeCtrl.GetItemData( hSelectedItem )
        if pData != None:
            if pData.byType == ATTR_TREE_GROUP:
                # 현재 있는 아이템으로 Particle Box에 셋팅을 하고 플레이 하는 함수로 변경
                GetParticleApp().Load( m_WndTreeCtrl.GetItemText( hSelectedItem ).GetBuffer() )
                GetParticleApp().Play( False )
            # 그룹이 아닌 파티클인 경우 현재 속한 Group을 플레이
            elif pData.byType == ATTR_TREE_PARTICLE:
                hParentItem = m_WndTreeCtrl.GetParentItem( hSelectedItem )

                pGroupData = m_WndTreeCtrl.GetItemData( hParentItem )
                if pGroupData != None:
                    if pGroupData.byType == ATTR_TREE_GROUP:
                        # 현재 있는 아이템으로 Particle Box에 셋팅을 하고 플레이 하는 함수로 변경
                        GetParticleApp().Load( m_WndTreeCtrl.GetItemText( hParentItem ).GetBuffer() )
                        GetParticleApp().Play( False )

def OnUpdateAttrPlay(self, pCmdUI) -> None:
    hSelectedItem = m_WndTreeCtrl.GetSelectedItem()
    if hSelectedItem:
        pData = m_WndTreeCtrl.GetItemData( hSelectedItem )
        if pData == None:
            return

        if pData.byType == ATTR_TREE_GROUP:
            pCmdUI.Enable(True)
        # else
        # {
        # pCmdUI->Enable(FALSE);
        # }
    else:
        pCmdUI.Enable(False)
