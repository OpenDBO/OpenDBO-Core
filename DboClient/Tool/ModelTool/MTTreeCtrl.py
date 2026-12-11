# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/MTTreeCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/MTTreeCtrl.cpp` (567 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MTTreeCtrl.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)
from MTTreeCtrl import *  # noqa: F403 (it is fine)
from PagePC import *  # noqa: F403 (it is fine)
from NtlMTXml import *  # noqa: F403 (it is fine)

# CMTTreeCtrl

def IMPLEMENT_DYNAMIC(arg0, arg1):


    def __init__(self):
        m_pImageList = None
        m_hSelectedItem = None
        m_bDrag = False
        m_pParentView = None

def __del__(self):
    if m_pImageList:
        del m_pImageList
        m_pImageList = None


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CONTEXTMENU():
        def ON_COMMAND(arg0, OnMenuAddFolder):
            def ON_COMMAND(arg0, OnMenuAddScript):
                #ON_NOTIFY_REFLECT(TVN_ITEMEXPANDING, &CMTTreeCtrl::OnTvnItemexpanding)
                def ON_COMMAND(arg0, OnMenuNewScript):
                    def ON_COMMAND(arg0, OnMenuLoadScript):
                        def ON_COMMAND(arg0, OnMenuDeleteFolder):
                            def ON_COMMAND(arg0, OnMenuDeleteScript):
                                def ON_NOTIFY_REFLECT(arg0, OnTvnBegindrag):
                                    def ON_WM_MOUSEMOVE():
                                        def ON_WM_LBUTTONUP():
                                            def ON_COMMAND(arg0, OnMenuRenameFolder):
                                                def ON_NOTIFY_REFLECT(arg0, OnTvnEndlabeledit):
                                                    def ON_COMMAND(arg0, OnMenuScriptSave):
                                                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdateMenuScriptSave):
                                                            def ON_COMMAND(arg0, OnMenuScriptSaveas):
                                                                def ON_COMMAND(arg0, OnMenuScriptRename):
                                                                    def ON_NOTIFY_REFLECT(arg0, OnTvnBeginlabeledit):
                                                                        def ON_WM_SIZE():
                                                                            def END_MESSAGE_MAP():



                                                                                # CMTTreeCtrl message handlers
                                                                                def SetRoot(self, szRootName) -> None:
                                                                                    # 이미지 리스트 설정
                                                                                    m_pImageList = CImageList()
                                                                                    m_pImageList.Create(16, 16, ILC_COLOR32, 4, 4)
                                                                                    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON7))
                                                                                    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON8))
                                                                                    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON6))
                                                                                    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON9))
                                                                                    SetImageList(m_pImageList, TVSIL_NORMAL)

                                                                                    # 트리 컨트롤 초기화
                                                                                    tvStruct: "TV_INSERTSTRUCT" = None
                                                                                    tvStruct.hParent = None
                                                                                    tvStruct.hInsertAfter = TVI_LAST
                                                                                    tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
                                                                                    tvStruct.item.pszText = szRootName
                                                                                    tvStruct.item.iImage = 0
                                                                                    tvStruct.item.iSelectedImage = 1
                                                                                    m_hSelectedItem = InsertItem(tvStruct)


def SetParent(self, pLeftView) -> None:
    m_pParentView = pLeftView


def OnContextMenu(self, pWnd, point) -> None:
    m_hSelectedItem = GetSelectedItem()

    tempPoint = point
    ScreenToClient(tempPoint)
    hItem = HitTest(tempPoint)
    if hItem:
        SelectItem(hItem)
        m_hSelectedItem = hItem
    if m_hSelectedItem:
        nImage = 0
        nSelectedImage = 0
        GetItemImage(m_hSelectedItem, nImage, nSelectedImage)

        menuPopup: "CMenu" = None
        subMenu = None
        menuPopup.LoadMenu(IDR_MENU1)

        if nImage == 0:  # 폴더
            # 메뉴를 연다.
            subMenu = menuPopup.GetSubMenu(0)
            subMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)

        elif nImage == 3:  # 스크립트
            subMenu = menuPopup.GetSubMenu(1)
            subMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)

def OnMenuAddFolder(self) -> None:
    # 새 폴더를 추가한다.

    m_hSelectedItem = GetSelectedItem()

    if not m_hSelectedItem:
        return

    tvStruct: "TV_INSERTSTRUCT" = None
    tvStruct.hParent = m_hSelectedItem
    tvStruct.hInsertAfter = TVI_LAST
    tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    tvStruct.item.pszText = L"새폴더"
    tvStruct.item.iImage = 0
    tvStruct.item.iSelectedImage = 1
    hAddItem = InsertItem(tvStruct)

    Select(hAddItem, TVGN_CARET)
    EditLabel(hAddItem)


def OnMenuAddScript(self) -> None:
    m_hSelectedItem = GetSelectedItem()

    if not m_hSelectedItem:
        return

    tvStruct: "TV_INSERTSTRUCT" = None
    tvStruct.hParent = m_hSelectedItem
    tvStruct.hInsertAfter = TVI_LAST
    tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    tvStruct.item.pszText = L"새스크립트"
    tvStruct.item.iImage = 2
    tvStruct.item.iSelectedImage = 2
    hAddItem = InsertItem(tvStruct)

    Select(hAddItem, TVGN_CARET)
    EditLabel(hAddItem)

def OnTvnItemexpanding(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)

    m_hSelectedItem = GetSelectedItem()
    hItem = GetChildItem(m_hSelectedItem)
    if hItem:
        nImage = 0
        nSelectedImage = 0
        GetItemImage(hItem, nImage, nSelectedImage)
        if nImage == 3:
            *pResult = 1
            return

    *pResult = 0

def SelectScriptName(self) -> "CString":
    m_hSelectedItem = GetSelectedItem()
    if not m_hSelectedItem:
        return L""

    nImage = 0
    nSelectedImage = 0
    GetItemImage(m_hSelectedItem, nImage, nSelectedImage)

    if nImage != 3:  # 스크립트 파일 로드일때만 표시
        return L""

    return GetItemText(m_hSelectedItem)

def SetScriptName(self, sScriptName) -> None:
    m_hSelectedItem = GetSelectedItem()
    if not m_hSelectedItem:
        return

    SetItemText(m_hSelectedItem, sScriptName)

def SelectClumpName(self) -> "CString":
    m_hSelectedItem = GetSelectedItem()
    if not m_hSelectedItem:
        return L""

    nImage = 0
    nSelectedImage = 0
    GetItemImage(m_hSelectedItem, nImage, nSelectedImage)

    if nImage != 2:  # 스크립트 파일 로드일때만 표시
        return L""

    hItem = GetChildItem(m_hSelectedItem)
    while hItem:
        strFileName = GetItemText(hItem)
        if strFileName.MakeUpper().Find(L".DFF") > -1:
            return strFileName
        else:
            hItem = GetNextSiblingItem(hItem)

    return L""

def OnMenuNewScript(self) -> None:
    # 새로운 스크립트를 폴더에 추가한다.
    m_hSelectedItem = GetSelectedItem()

    # 스크립트 항목 추가
    tvStruct: "TV_INSERTSTRUCT" = None
    tvStruct.hParent = m_hSelectedItem
    tvStruct.hInsertAfter = TVI_LAST
    tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    tvStruct.item.pszText = L"New Script"
    tvStruct.item.iImage = 3
    tvStruct.item.iSelectedImage = 3
    hAddItem = InsertItem(tvStruct)

    SelectItem(hAddItem)

    if m_pParentView:
        m_pParentView.OnMenuNewScript()


def OnMenuLoadScript(self) -> None:
    if m_pParentView:
        m_pParentView.OnMenuLoadScript()

def AddItem(self, sScriptName) -> None:
    USES_CONVERSION

    if not sScriptName:
        return

    m_hSelectedItem = GetSelectedItem()

    # 항목 추가
    sTvStruct: "TV_INSERTSTRUCT" = None
    sTvStruct.hParent = m_hSelectedItem
    sTvStruct.hInsertAfter = TVI_LAST
    sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    sTvStruct.item.iImage = 3
    sTvStruct.item.iSelectedImage = 3
    sTvStruct.item.pszText = A2W(sScriptName)
    hItem = InsertItem(sTvStruct)
    SelectItem(hItem)

def OnMenuDeleteFolder(self) -> None:
    if MessageBox(L"정말로 삭제하시겠습니까?", None, MB_OKCANCEL) == IDOK:
        m_hSelectedItem = GetSelectedItem()
        DeleteItem(m_hSelectedItem)

def OnMenuDeleteScript(self) -> None:
    if MessageBox(L"정말로 삭제하시겠습니까?", None, MB_OKCANCEL) == IDOK:
        m_hSelectedItem = GetSelectedItem()
        if m_pParentView:
            m_pParentView.OnMenuDeleteScript(m_hSelectedItem)
        DeleteItem(m_hSelectedItem)

def OnTvnBegindrag(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)

    # 마우스 커서를 드래깅 모드로 변경
    SetClassLong(self.m_hWnd, GCL_HCURSOR, AfxGetApp().LoadCursor(IDC_CURSOR1))
    m_bDrag = True
    SelectItem(pNMTreeView.itemNew.hItem)
    m_hDragItem = pNMTreeView.itemNew.hItem

    *pResult = 0

def OnMouseMove(self, nFlags, point) -> None:
    if m_bDrag:
        m_hCurItem = HitTest(point)
        SelectItem(m_hCurItem)

    CTreeCtrl.OnMouseMove(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    if m_bDrag:
        #커서를 원래대로 변경
        SetClassLong(self.m_hWnd, GCL_HCURSOR, LoadCursor(None, IDC_ARROW))
        m_bDrag = False
        EndDrag(point)

    CTreeCtrl.OnLButtonUp(nFlags, point)

def EndDrag(self, point) -> None:
    # 드래그가 끝난 아이템이 폴더일때만 이동한다.
    nImageIndex = 0, nSelectImageIndex = 0
    GetItemImage(m_hCurItem, nImageIndex, nSelectImageIndex)
    if nImageIndex != 0:
        SelectItem(m_hDragItem)
        return

    strItemName = GetItemText(m_hDragItem)
    # 항목 추가
    sTvStruct: "TV_INSERTSTRUCT" = None
    sTvStruct.hParent = m_hCurItem
    sTvStruct.hInsertAfter = TVI_LAST
    sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    sTvStruct.item.iImage = 3
    sTvStruct.item.iSelectedImage = 3
    sTvStruct.item.pszText = strItemName
    hItem = InsertItem(sTvStruct)

    DeleteItem(m_hDragItem)

    SelectItem(hItem)

def OnMenuRenameFolder(self) -> None:
    m_hSelectedItem = GetSelectedItem()
    EditLabel(m_hSelectedItem)

def SaveTree(self, szRootName, szFileName) -> None:
    if not szFileName:
        return

    xmlSave: "CNtlMTXml" = None
    xmlSave.CreateXML(szRootName)

    vTreeItem: "TREEITEM_VECTOR" = None
    GetAllChildNode(GetRootItem(), vTreeItem)
    for i in range(0, vTreeItem.size()):
        pItem = GetParentItem(vTreeItem[i])
        if not pItem:
            continue
        nImage = 0, nSelectedImage = 0
        GetItemImage(vTreeItem[i], nImage, nSelectedImage)
        sParentName = GetItemText(pItem)
        sItemName = GetItemText(vTreeItem[i])

        if sItemName != "New Script":  # New Script가 아닐때만 저장한다.
            # XML에 추가한다.
            if nImage == 0:  # 폴더
                xmlSave.AddFolderNode(sParentName, sItemName)
            elif nImage == 3:  # 스크립트
                xmlSave.AddScriptNode(sParentName, sItemName)
    xmlSave.Save(szFileName)

def LoadTree(self, szFileName) -> None:
    if not szFileName:
        return



    xmlLoad: "CNtlMTXml" = None
    vItem = xmlLoad.LoadTreeXML(szFileName)
    if vItem.size() == 0:
        return

    DeleteAllItems()
    for i in range(0, vItem.size()):
        sTvStruct: "TV_INSERTSTRUCT" = None
        sTvStruct.hParent = GetItemByName(vItem[i].szParenetName)
        sTvStruct.hInsertAfter = TVI_LAST
        sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
        if vItem[i].nImageKind == 0:
            sTvStruct.item.iImage = 0
            sTvStruct.item.iSelectedImage = 1
        else:
            sTvStruct.item.iImage = 3
            sTvStruct.item.iSelectedImage = 3

        sTvStruct.item.pszText = vItem[i].szNodeName

        hItem = InsertItem(sTvStruct)

    Expand(GetRootItem(), TVE_EXPAND)

def GetItemByName(self, szItemName) -> "HTREEITEM":
    # 모든 트리의 아이템을 검색해서 이름을 찾아낸다.
    vTreeItem: "TREEITEM_VECTOR" = None
    GetAllChildNode(GetRootItem(), vTreeItem)
    for i in range(0, vTreeItem.size()):
        sItemText = GetItemText(vTreeItem[i])
        if sItemText == szItemName:
            return vTreeItem[i]

    return None

def OnTvnEndlabeledit(self, pNMHDR, pResult) -> None:
    pTVDispInfo = LPNMTVDISPINFO(pNMHDR)
    m_hSelectedItem = GetSelectedItem()
    sITemName = pTVDispInfo.item.pszText
    if sITemName != "":
        SetItemText(m_hSelectedItem, pTVDispInfo.item.pszText)

        # 스크립트 라면 파일 이름도 변경한다.
        nImage = 0, nSelectImage = 0
        GetItemImage(m_hSelectedItem, nImage, nSelectImage)
        if nImage == 3 and m_pParentView and m_sPrevScriptName != "":
            m_pParentView.OnMenuScriptRename(m_sPrevScriptName, sITemName)



    *pResult = 0

def GetAllChildNode(self, hItem, vTreeItem) -> None:
    while hItem:
        vTreeItem.push_back(hItem)

        if ItemHasChildren(hItem):
            GetAllChildNode(GetChildItem(hItem), vTreeItem)  #재귀호출

        hItem = GetNextSiblingItem(hItem)

def OnMenuScriptSave(self) -> None:
    if m_pParentView:
        m_pParentView.OnMenuScriptSave()

def OnUpdateMenuScriptSave(self, pCmdUI) -> None:
    pass  # TODO(snake): port the rest of this


def OnMenuScriptSaveas(self) -> None:
    if m_pParentView:
        m_pParentView.OnMenuScriptSaveas()

def OnMenuScriptRename(self) -> None:
    m_sPrevScriptName = GetItemText(GetSelectedItem())
    EditLabel(GetSelectedItem())

def OnTvnBeginlabeledit(self, pNMHDR, pResult) -> None:
    pTVDispInfo = LPNMTVDISPINFO(pNMHDR)
    m_sPrevScriptName = pTVDispInfo.item.pszText
    *pResult = 0

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if GetEditControl() and pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        # 이름 변경시 엔터를 입력하면 적용이 되게 한다.
        sNewName: "CString" = None
        GetEditControl().GetWindowText(sNewName)
        SetItemText(GetSelectedItem(), sNewName)
        SelectItem(GetSelectedItem())
        .TranslateMessage(pMsg)
        .DispatchMessage(pMsg)
        return True

    return CTreeCtrl.PreTranslateMessage(pMsg)

def OnSize(self, nType, cx, cy) -> None:
    CTreeCtrl.OnSize(nType, cx, cy)
