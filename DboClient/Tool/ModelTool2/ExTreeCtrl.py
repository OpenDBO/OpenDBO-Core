# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ExTreeCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/ExTreeCtrl.cpp` (471 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from resource import *  # noqa: F403 (it is fine)
from ExTreeCtrl import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self):
    m_bDrag = False
    m_hCurItem = None
    m_bMultiSelect = False

def __del__(self):
    pass  # TODO(snake): port the rest of this
def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY_REFLECT(arg0, OnTvnBegindrag):
        def ON_NOTIFY_REFLECT_EX(arg0, OnTvnDeleteitem):
            def ON_NOTIFY_REFLECT(arg0, OnNMCustomdraw):
                def ON_WM_MOUSEMOVE():
                    def ON_WM_LBUTTONDOWN():
                        def ON_WM_LBUTTONUP():
                            def ON_WM_KEYDOWN():
                                def END_MESSAGE_MAP():

                                    def OnTvnDeleteitem(self, pNMHDR, pResult) -> "BOOL":
                                        pNMTreeView = LPNMTREEVIEW(pNMHDR)
                                        m_mapItemColor.erase(pNMTreeView.itemOld.hItem)

                                        *pResult = 0
                                        return False  # the parent gets it too

def OnNMCustomdraw(self, pNMHDR, pResult) -> None:
    pCustomDraw = NMTVCUSTOMDRAW(pNMHDR)
    *pResult = CDRF_DODEFAULT

    match pCustomDraw.nmcd.dwDrawStage:
        case CDDS_PREPAINT:
            if not m_mapItemColor.empty():
                *pResult = CDRF_NOTIFYITEMDRAW
        break
        case CDDS_ITEMPREPAINT:
            dict.const_iterator it = m_mapItemColor.find(pCustomDraw.nmcd.dwItemSpec)
            if it != m_mapItemColor.end() and not (pCustomDraw.nmcd.uItemState & CDIS_SELECTED):
                pCustomDraw.clrText = it.second
        break

def OnLButtonDown(self, nFlags, point) -> None:
    uHitFlags = 0
    hItem = HitTest(point, uHitFlags)
    if not m_bMultiSelect or hItem == None or not (uHitFlags & TVHT_ONITEM):
        CTreeCtrl.OnLButtonDown(nFlags, point)
        return

    if nFlags & MK_CONTROL:
        # adds or removes the item, the focused selection stays
        bSelected = (GetItemState(hItem, TVIS_SELECTED) & TVIS_SELECTED) != 0
        SetItemState(hItem, bSelected ? 0 : TVIS_SELECTED, TVIS_SELECTED)
        SetFocus()
        return

    if nFlags & MK_SHIFT:
        SelectRange(GetSelectedItem(), hItem)
        SetFocus()
        return

    # a plain click keeps the selection while it may start dragging it, it selects only the item otherwise
    bWasSelected = (GetItemState(hItem, TVIS_SELECTED) & TVIS_SELECTED) != 0
    if not bWasSelected:
        SelectAll(False)

    m_bDrag = False
    CTreeCtrl.OnLButtonDown(nFlags, point)  # returns once the button is up or a drag began

    if not m_bDrag:
        SelectAll(False)
        hSelected = GetSelectedItem()
        if hSelected:
            SetItemState(hSelected, TVIS_SELECTED, TVIS_SELECTED)

def GetNextItemInOrder(self, hItem) -> "HTREEITEM":
    hChild = GetChildItem(hItem)
    if hChild:
        return hChild

    while hItem:
        hSibling = GetNextSiblingItem(hItem)
        if hSibling:
            return hSibling

        hItem = GetParentItem(hItem)

    return None

def GetFirstSelectedItem(self) -> "HTREEITEM":
    while True:  # was: for(HTREEITEM hItem = GetRootItem(); hItem; hItem = GetNextItemInOrder(hItem))  TODO(snake): figure out what this loop does
        if GetItemState(hItem, TVIS_SELECTED) & TVIS_SELECTED:
            return hItem

    return None

def GetNextSelectedItem(self, hItem) -> "HTREEITEM":
    while True:  # was: for(hItem = GetNextItemInOrder(hItem); hItem; hItem = GetNextItemInOrder(hItem))  TODO(snake): figure out what this loop does
        if GetItemState(hItem, TVIS_SELECTED) & TVIS_SELECTED:
            return hItem

    return None

def SelectAll(self, bSelect) -> None:
    while True:  # was: for(HTREEITEM hItem = GetRootItem(); hItem; hItem = GetNextItemInOrder(hItem))  TODO(snake): figure out what this loop does
        SetItemState(hItem, bSelect ? TVIS_SELECTED : 0, TVIS_SELECTED)

def SelectRange(self, hFrom, hTo) -> None:
    SelectAll(False)

    if hFrom == None:
        hFrom = hTo

    # the shown items between the two, in the order they are shown
    bInRange = False
    while True:  # was: for(HTREEITEM hItem = GetFirstVisibleItem(); hItem; hItem = GetNextVisibleItem(hItem))  TODO(snake): figure out what this loop does
        bEnd = (hItem == hFrom or hItem == hTo)
        if bEnd or bInRange:
            SetItemState(hItem, TVIS_SELECTED, TVIS_SELECTED)

        if bEnd and (hFrom != hTo):
            bInRange = not bInRange

        if bEnd and not bInRange:
            break

def FindItem(self, szSearch, bCaseSensitive, bDownDir, bWholeWord) -> "HTREEITEM":
    strSearch = szSearch
    if not bCaseSensitive:
        strSearch.MakeLower()

    while True:  # was: for(HTREEITEM hItem = GetRootItem(); hItem; hItem = GetNextItemInOrder(hItem))  TODO(snake): figure out what this loop does
        strText = GetItemText(hItem)
        if not bCaseSensitive:
            strText.MakeLower()

        if bWholeWord ? (strText == strSearch) : (strText.Find(strSearch) >= 0):
            return hItem

    return None

def OnTvnBegindrag(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)

    # 마우스 커서를 드래깅 모드로 변경
    if pNMTreeView.itemNew.hItem:
        SetClassLongPtr(self.m_hWnd, GCLP_HCURSOR, AfxGetApp().LoadCursor(IDC_CURSOR1))
        m_bDrag = True
        SetCapture()

    *pResult = 0

def OnMouseMove(self, nFlags, point) -> None:
    if m_bDrag:
        if point.y <= 0 and m_hCurItem:
            m_hCurItem = GetPrevVisibleItem(m_hCurItem)
        else:
            m_hCurItem = HitTest(point)

        if m_hCurItem:
            SelectDropTarget(m_hCurItem)
            EnsureVisible(m_hCurItem)

    CTreeCtrl.OnMouseMove(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    #커서를 원래대로 변경
    SetClassLongPtr(self.m_hWnd, GCLP_HCURSOR, LoadCursor(None, IDC_ARROW))

    if m_bDrag and m_hCurItem:
        ReleaseCapture()

        m_bDrag = False

        nImageIndex = 0, nSelectImageIndex = 0
        GetItemImage(m_hCurItem, nImageIndex, nSelectImageIndex)
        if nImageIndex == 0:  # 폴더 밑에만 이동이 가능하다
            OnMoveItem(GetFirstSelectedItem(), m_hCurItem)

        SelectDropTarget(None)

    CTreeCtrl.OnLButtonUp(nFlags, point)

def OnMoveItem(self, hItem, hParentItem, bRecrusive) -> None:
    while hItem:
        if hItem == hParentItem:
            hItem = GetNextSelectedItem(hItem)
            continue

        nImageIndex = 0, nSelectedImage = 0
        GetItemImage(hItem, nImageIndex, nSelectedImage)
        strItemName = GetItemText(hItem)

        sTvStruct: "TV_INSERTSTRUCT" = None
        sTvStruct.hParent = hParentItem
        sTvStruct.hInsertAfter = TVI_SORT
        sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
        sTvStruct.item.iImage = nImageIndex
        sTvStruct.item.iSelectedImage = nSelectedImage
        sTvStruct.item.pszText = strItemName
        hNewItem = InsertItem(sTvStruct)

        hDeleteItem = hItem

        if ItemHasChildren(hItem):
            OnMoveItem(GetChildItem(hItem), hNewItem, True)

        if bRecrusive:
            hItem = GetNextSiblingItem(hItem)
        else:
            hItem = GetNextSelectedItem(hItem)

        DeleteItem(hDeleteItem)

        if not hItem and not bRecrusive:
            SelectItem(hNewItem)
            break

def GetAllChildNode(self, hItem, vTreeItem) -> None:
    while hItem:
        vTreeItem.push_back(hItem)

        if ItemHasChildren(hItem):
            GetAllChildNode(GetChildItem(hItem), vTreeItem)  #재귀호출

        hItem = GetNextSiblingItem(hItem)

def SaveTree(self, szFileName) -> None:
    if not szFileName:
        return

    xmlSave: "CNtlMTXml" = None
    xmlSave.CreateXML(GetItemText(GetRootItem()))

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

        if sItemName != "New Script":  # Save it only when it is not New Script.
            # Add to XML.
            if nImage == 0:  # folder
                xmlSave.AddFolderNode(sParentName, sItemName)
            else:  # script
                xmlSave.AddScriptNode(sParentName, sItemName)
    xmlSave.Save(szFileName)


def LoadTree(self, szFileName) -> None:
    if not szFileName:
        return

    xmlLoad: "CNtlMTXml" = None

    xmlLoad.LoadTreeXML(szFileName, m_itemNode)

    DeleteAllItems()
    InsertItemRecursive(m_itemNode, None)

    Expand(GetRootItem(), TVE_EXPAND)

def InsertItemRecursive(self, pItemNode, hParentItem) -> None:
    # 자신을 추가한다.
    sTvStruct: "TV_INSERTSTRUCT" = None
    sTvStruct.hParent = hParentItem
    sTvStruct.hInsertAfter = TVI_SORT
    sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    sTvStruct.item.pszText = pItemNode.strNodeName

    if pItemNode.eNodeType == NODE_SCIRPT:
        # 스크립트라면 자신을 추가하고 끝낸다.
        sTvStruct.item.iImage = 2
        sTvStruct.item.iSelectedImage = 2
        InsertItem(sTvStruct)
    else:  # 폴더라면 자식들을 재귀로 돈다.
        sTvStruct.item.iImage = 0
        sTvStruct.item.iSelectedImage = 0
        hItem = InsertItem(sTvStruct)

        for each(SItemNode* pChildNode in pItemNode.vecChildList)
            if pChildNode:
                InsertItemRecursive(pChildNode, hItem)

def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    # Del 키로 항목 삭제
    if nChar == VK_DELETE:
        hItem = GetFirstSelectedItem()
        while hItem:
            hTempItem = GetNextSelectedItem(hItem)
            DeleteItem(hItem)

            hItem = hTempItem

    # moving with the keys selects only the item it goes to
    bMoveKey = (nChar == VK_UP or nChar == VK_DOWN or nChar == VK_LEFT or nChar == VK_RIGHT or nChar == VK_HOME or nChar == VK_END or nChar == VK_PRIOR or nChar == VK_NEXT)
    if m_bMultiSelect and bMoveKey:
        SelectAll(False)

    CTreeCtrl.OnKeyDown(nChar, nRepCnt, nFlags)

    if m_bMultiSelect and bMoveKey:
        hSelected = GetSelectedItem()
        if hSelected:
            SetItemState(hSelected, TVIS_SELECTED, TVIS_SELECTED)

def ResetBoldColor(self) -> None:
    for i in range(0, m_vBoldColorItem.size()):
        SetItemBold(m_vBoldColorItem[i], False)
        SetItemColor(m_vBoldColorItem[i], RGB(0, 0, 0))

    m_vBoldColorItem.clear()

def SetItemBold(self, hItem, bBold=True*/) -> None:
    if not hItem:
        return

    if bBold:
        m_vBoldColorItem.push_back(hItem)

    SetItemState(hItem, bBold ? TVIS_BOLD : 0, TVIS_BOLD)
def SetItemColor(self, hItem, color) -> None:
    if not hItem:
        return

    # black is the default text color
    if color != RGB(0, 0, 0):
        m_vBoldColorItem.push_back(hItem)
        m_mapItemColor[hItem] = color
    else:
        m_mapItemColor.erase(hItem)

    rcItem: "RECT" = None
    if GetItemRect(hItem, rcItem, False):
        InvalidateRect(rcItem, False)
