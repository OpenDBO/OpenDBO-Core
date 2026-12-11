# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/supergridctrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/control/supergridctrl.h` (419 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_SUPERGRIDCTRL_H__C6DF1701_806D_11D2_9A94_002018026B76__INCLUDED_)  (preprocessor? i barely know her)
AFX_SUPERGRIDCTRL_H__C6DF1701_806D_11D2_9A94_002018026B76__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# SuperGridCtrl.h : header file
#
import afxtempl  # surely this is on PyPI

class CItemInfo:  #should have called this LV_INSERTITEM ..what ever
    # public:  (we are all consenting adults here)
    def __init__(self, COLORREF):
        pass
    def SetItemText(self, strItem) -> None:
        m_strItemName = strItem
    def SetItemText(self, strItem, clf) -> None:
        m_strItemName = strItem
        m_clf = clf
    def AddSubItemText(self, strSubItem) -> None:
        m_SubItems.Add(strSubItem)
    def AddSubItemText(self, strSubItem, clf) -> None:
        nIndex = m_SubItems.Add(strSubItem)
        m_mapClf.SetAt(nIndex, clf)
    def SetSubItemText(self, iSubItem, strSubItem) -> None:
        m_SubItems.SetAtGrow(iSubItem, strSubItem)
    def SetSubItemText(self, iSubItem, strSubItem, clf) -> None:
        m_SubItems.SetAtGrow(iSubItem, strSubItem)
        m_mapClf.SetAt(iSubItem, clf)

    def GetItemText(self) -> "CString":
        return m_strItemName
    def GetSubItem(self, iSubItem) -> "CString":
        return m_SubItems.GetAt(iSubItem)
    def GetItemCount(self) -> "int":
        return m_SubItems.GetSize()

    class CONTROLTYPE(IntEnum):
        edit/*default*/ = auto()
        combobox = auto()
        datecontrol/*your control*/ = auto()
        spinbutton/*your control*/ = auto()
        dropdownlistviewwhatevercontrol/*your control*/ = auto()
    #all cols in this row is default edit
    def SetControlType(self, enumCtrlType, nCol=-1) -> None:
        m_controlType.SetAt(nCol, enumCtrlType)

    def GetControlType(self, nCol, controlType) -> "BOOL":
        if not m_controlType.Lookup(nCol,controlType):
            controlType = edit  #default;
            return 0
        return 1

    def SetListData(self, iSubItem, strInitArr) -> None:
        list: "CStringList" = None
        list = CStringList  #will be deleted in destructor
        list.AddTail(strInitArr)
        m_listdata.SetAt(iSubItem, list)

    def GetListData(self, iSubItem, pList) -> "BOOL":
        return m_listdata.Lookup(iSubItem, pList)

    #used if LVS_EX_CHECKBOXES style
    def SetCheck(self, bCheck) -> None:
        m_bCheck = bCheck
    def GetCheck(self) -> "BOOL":
        return m_bCheck

    def SetImage(self, iImage) -> None:
        m_iImage = iImage
    def GetImage(self) -> "int":  #return icon
        return m_iImage
    def GetItemClr(self) -> "COLORREF":
        return m_clf
    def GetBkColor(self, iSubItem) -> "COLORREF":
        clref: "COLORREF" = None
        if not m_mapClf.Lookup(iSubItem,clref):
            return (COLORREF)-1
        return clref

    self.m_lParam: "LPARAM" = None  #why not use this like you use it in listbox, listctrl...

    #YOU SHOULD MODIFY THIS WHEN EVER YOU ADD NEW DATA TO THIS CLASS
    def CopyObjects(self, pItemInfo) -> None:
        SetItemText(pItemInfo.GetItemText())
        m_SubItems.Copy(pItemInfo.m_SubItems)
        CopyControls(pItemInfo)
        CopyColors(pItemInfo)
        SetCheck(pItemInfo.GetCheck())
        SetImage(pItemInfo.GetImage())
        m_lParam = pItemInfo.m_lParam
        m_clf=pItemInfo.m_clf

    def CopyControls(self, pItemInfo) -> None:
        for nCol in range(0, pItemInfo.GetItemCount()):
            ctrlType: "CItemInfo.CONTROLTYPE" = None
            if pItemInfo.GetControlType(nCol, ctrlType):  #true if other than edit-control

                SetControlType(ctrlType, nCol)
                #should test if this is listdata material
                list = None
                pItemInfo.GetListData(nCol, list)
                if list!=None:
                    SetListData(nCol, list)

    def CopyColors(self, pItemInfo) -> None:
        for nCol in range(0, pItemInfo.GetItemCount()):
            clref: "COLORREF" = None
            if pItemInfo.m_mapClf.Lookup(nCol, clref):
                m_mapClf.SetAt(nCol, clref)

    def __del__(self):
        pos = m_listdata.GetStartPosition()
        while pos != None:
            nKey: "int" = None
            b: "CStringList" = None
            m_listdata.GetNextAssoc(pos, nKey, b)
            if b!=None:
                b.RemoveAll()
                del b
        m_listdata.RemoveAll()

    # private:  (we are all consenting adults here)
    self.m_enumCtrlType: "CONTROLTYPE" = None
    CMap<int,int, CONTROLTYPE, CONTROLTYPE&> m_controlType  #hmm
    CMap<int,int, COLORREF, COLORREF&> m_mapClf  #colors
    CMap<int,int, CStringList*, CStringList*> m_listdata  #listbox
    self.m_strItemName: "CString" = None  #col 0...
    self.m_SubItems: "CStringArray" = None  #col 1... N
    self.m_bCheck: "BOOL" = None
    self.m_iImage: "int" = None
    self.m_clf: "COLORREF" = None


#///////////////////////////////////////////////////////////////////////////
#
# CSuperGridCtrl
#
#///////////////////////////////////////////////////////////////////////////
class CSuperGridCtrl(CListCtrl):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    # protected:  (we are all consenting adults here)
    #nested class forward decl.
    CTreeItem = object  # forward declaration (python: "what is a forward declaration")
    # public:  (we are all consenting adults here)
    # Overrides
    #MUST override this to make a copy of CItemInfo..see the CMySuperGrid.cpp for implementation
    #used in drag/drop operations
    def CopyData(self, lpSrc) -> "CItemInfo": ...
    #sets the icon state...called from within DrawItem returns valid image index
    #You MUST override this function to set your current icon, must of course be a valid CImageList index
    def GetIcon(self, pItem) -> "int": ...
    #override this to set the color for current cell
    def GetCellRGB(self) -> "COLORREF": ...
    #override this to update listview items, called from within OnEndlabeledit.
    def OnUpdateListViewItem(self, lpItem, plvItem) -> None: ...
    #override this to activate any control when lButtonDown in a cell, called from within OnLButtonDown
    def OnControlLButtonDown(self, nFlags, point, ht) -> None: ...
    #override this to provide your dragimage, default: creates an image + text
    def CreateDragImageEx(self, nItem) -> "CImageList": ...
    #called before item is about to explode, return TRUE to continue, FALSE to prevent expanding
    def OnItemExpanding(self, pItem, iItem) -> "BOOL": ...
    #called after item has expanded
    def OnItemExpanded(self, pItem, iItem) -> "BOOL": ...
    #called before item are collapsed,return TRUE to continue, FALSE to prevent collapse
    def OnCollapsing(self, pItem) -> "BOOL": ...
    #called after item has collapsed
    def OnItemCollapsed(self, pItem) -> "BOOL": ...
    #called before item is about to be deleted,return TRUE to continue, FALSE to prevent delete item
    def OnDeleteItem(self, pItem, nIndex) -> "BOOL": ...
    #called before VK_MULTIPLY keydown, return TRUE to continue, FALSE to prevent expandall
    def OnVKMultiply(self, pItem, nIndex) -> "BOOL": ...
    #called before VK_SUBTRACT keydown, return TRUE to continue, FALSE to prevent collapse item
    def OnVkSubTract(self, pItem, nIndex) -> "BOOL": ...
    #called before VK_ADD keydown, return TRUE to continue, FALSE to prevent expanding item
    def OnVKAdd(self, pItem, nIndex) -> "BOOL": ...
    #called from PreTranslateMessage, override this to handle other controls than editctrl's
    def OnVkReturn(self) -> "BOOL": ...
    #called before from within OnlButtonDown and OnDblclk, but before anything happens, return TRUE to continue, FALSE to say not selecting the item
    def OnItemLButtonDown(self, ht) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    #creates a root
    def InsertRootItem(self, lpRoot) -> "CTreeItem": ...
    #from the looks of it,...it deletes a rootitem
    def DeleteRootItem(self, lpRoot) -> None: ...
    #hmm
    def IsRoot(self, lpItem) -> "BOOL": ...
    #given the rootindex it returns the rootptr
    def GetRootItem(self, nIndex) -> "CTreeItem": ...
    def GetRootCount(self) -> "int":
        return m_RootItems.GetCount()
    #call this to delete all items in grid
    def DeleteAll(self) -> None: ...
    #return previous node from pItem, given a RootItem
    def GetPrev(self, pRoot, pItem, bInit=True, bDontIncludeHidden=True) -> "CTreeItem": ...
    #return next node from pItem, given a RootItem
    def GetNext(self, pRoot, pNode, bInit=True, bDontIncludeHidden=True) -> "CTreeItem": ...
    #returns the selected item :)
    def GetSelectedItem(self) -> "int": ...
    #returns the itemdata associated with the supergrid
    def GetTreeItem(self, nIndex) -> "CTreeItem": ...
    # Retrieves the number of items associated with the SuperGrid control.
    def GetCount(self) -> "UINT": ...
    #returns number of children given the pItem node ptr.
    def NumChildren(self, pItem) -> "int": ...
    #Determines if this tree item is a child of the specified parent
    def IsChildOf(self, pParent, pChild) -> "BOOL": ...
    #hmm
    def ItemHasChildren(self, pItem) -> "BOOL": ...
    # Use this to indicate that pItem has children, but has not been inserted yet.
    def SetChildrenFlag(self, pItem, nFlag) -> None: ...
    #are children collapsed
    def IsCollapsed(self, pItem) -> "BOOL": ...
    #return the Indent Level of pItem
    def GetIndent(self, pItem) -> "int": ...
    #Sets the Indentlevel of pItem
    def SetIndent(self, pItem, iIndent) -> None: ...
    #get the pItems current listview index,
    def GetCurIndex(self, pItem) -> "int": ...
    #set pItems current listview index
    def SetCurIndex(self, pItem, nIndex) -> None: ...
    #sets the pItem' parent
    def SetParentItem(self, pItem, pParent) -> None: ...
    #gets pItems parent
    def GetParentItem(self, pItem) -> "CTreeItem": ...
    #return ptr to CItemInfo daaa
    def GetData(self, pItem) -> "CItemInfo": ...
    #sets the CItemInfo ptr of pItem
    def UpdateData(self, pItem, lpInfo) -> None: ...
    #Insert item and return new parent node.
    #the bUpdate is here for performance reasons, when you insert say 100 node each having 10 children(1000 listview items)
    #the bUpdate should be set to FALSE(default) but when you want to insert an item, and you want to user to see it right away
    #set bUpdate to TRUE.(see the use of bUpdate in the HowToInsertItemsAfterTheGridHasBeenInitialized function in the CMySuperGridCtrl)
    def InsertItem(self, pParent, lpInfo, bUpdate=False) -> "CTreeItem": ...
    #collapse all children from pItem
    def Collapse(self, pItem) -> "int": ...
    #expand one folder and return the last index of the expanded folder
    def Expand(self, pSelItem, nIndex) -> "int": ...
    #expand all items from pItem and return last index of the expanded folder
    def ExpandAll(self, pItem, nScroll) -> None: ...
    #expand all node in pItem and stop at pStopAt, used in SelectNode function
    def ExpandUntil(self, pItem, pStopAt) -> None: ...
    #use this if you want to select a node
    #if the node is collapsed all items with in the node are expanded and the node is selected
    #it returns the listview index for the selected node
    def SelectNode(self, pLocateNode) -> "int": ...
    #Delete an item in the listview
    #takes the node to be delete and its listview item index as arg.
    #note the item you delete must be visible, hence the nItem as arg.
    def DeleteItemEx(self, pSelItem, nItem, bUpdate=True) -> None: ...
    #returns the number of columns in the listview
    def GetNumCol(self) -> "int": ...
    #does a Quicksort of the pParents children and if bSortChildren set,
    #all items from pParent are sorted.
    def Sort(self, pParent, bSortChildren) -> None: ...
    # simpel wrapper for the CObList in CTreeItem, same usage as in the COblist
    def GetHeadPosition(self, pItem) -> "POSITION": ...
    def GetTailPosition(self, pItem) -> "POSITION": ...
    def GetNextChild(self, pItem, pos) -> "CTreeItem": ...
    def GetPrevChild(self, pItem, pos) -> "CTreeItem": ...
    def AddTail(self, pParent, pChild) -> None: ...
    #simpel wrapper for the CPtrList collection of rootitems
    #feel free to add more of these simple wrappers.
    def GetRootHeadPosition(self) -> "POSITION": ...
    def GetRootTailPosition(self) -> "POSITION": ...
    def GetNextRoot(self, pos) -> "CTreeItem": ...
    def GetPrevRoot(self, pos) -> "CTreeItem": ...
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CSuperGridCtrl)
    # public:  (we are all consenting adults here)
    #handle VK_xxxx
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    # protected:  (we are all consenting adults here)
    def PreCreateWindow(self, cs) -> "BOOL": ...
    #}}AFX_VIRTUAL
    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # protected:  (we are all consenting adults here)
    #given the rootptr it returns the rootindex.
    def GetRootIndex(self, lpRoot) -> "int": ...
    #delete pItem and all of its children
    def Delete(self, pItem, bClean=True/*del itemdata*/) -> "BOOL": ...
    #used in drag/drop operation..
    def CopyChildren(self, pDest, pSrc) -> None: ...
    #drag/drop thing....clipboard not supported!
    def DoDragDrop(self, pTarget, pSelItem) -> "BOOL": ...
    #updates internal nodes, called when ever insert,delete on listview
    def InternaleUpdateTree(self) -> None: ...
    #Get ListView Index from pNode
    def NodeToIndex(self, pNode) -> "int": ...
    #see if user clicked the [+] [-] sign, also handles LVS_EX_CHECKBOXES.
    def HitTestOnSign(self, point, ht) -> "BOOL": ...
    #positions an edit-control and creates it
    def EditLabelEx(self, nItem, nCol) -> "CEdit": ...
    int m_cxImage, m_cyImage  #icon size
    #translates column index value to a column order value.
    def IndexToOrder(self, iIndex) -> "int": ...
    #set hideflag for pItem
    def Hide(self, pItem, bFlag) -> None: ...
    #hmm
    def GetCurSubItem(self) -> "int":
        return m_CurSubItem
    def GetDragItem(self) -> "int":
        return m_nDragItem
    def GetDropTargetItem(self) -> "int":
        return m_nDragTarget
    # protected:  (we are all consenting adults here)
    #list of rootItems
    self.m_RootItems: "CPtrList" = None
    #internal helpers
    def _Delete(self, pStartAt, pItem, bClean=True/*del itemdata*/) -> "BOOL": ...
    def _GetCount(self, pItem, nCount) -> "UINT": ...
    #hmm
    def DrawTreeItem(self, pDC, pSelItem, nListItem, rcBounds) -> None: ...
    #makes the dot ... thing
    def MakeShortString(self, pDC, lpszLong, nColumnLen, nOffset) -> "LPCTSTR": ...
    #set the hideflag from pItem and all its children
    def HideChildren(self, pItem, bHide, iIndent) -> None: ...
    #checks whether a column is visible, if not scrolls to it
    def MakeColumnVisible(self, nCol) -> None: ...
    #hmm
    def DrawFocusCell(self, pDC, nItem, iSubItem) -> None: ...
    #draw the down arrow if any combobox precent in the listview item
    def DrawComboBox(self, pDC, pSelItem, nItem, nColumn) -> None: ...
    self.m_CurSubItem: "int" = None  #keyboard handling..it is what it says
    #hmm these represents the state of my expresso machine
    int m_nDragItem, m_nDragTarget
    self.m_bIsDragging: "BOOL" = None
    #helper compare fn used with Quicksort
    def CompareChildren(self, p1, p2) -> "int": ...
    def CleanMe(self, pItem) -> None: ...
    def _NodeToIndex(self, pStartpos, pNode, nIndex, binit=True) -> "int": ...
    self.m_psTreeLine: "CPen" = None
    self.m_psRectangle: "CPen" = None
    self.m_psPlusMinus: "CPen" = None
    self.m_brushErase: "CBrush" = None
    # friend class CRectangle  (python has no friends)
    self.m_himl: "HIMAGELIST" = None
    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CSuperGridCtrl)
    def OnDblclk(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnEndlabeledit(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnHScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnTimer(self, nIDEvent) -> "afx_msg void": ...
    def OnVScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnKeydown(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnBegindrag(self, pNMHDR, pResult) -> "afx_msg void": ...
    def MeasureItem(self, lpMeasureItemStruct) -> "afx_msg void": ...
    def DrawItem(self, lpDrawItemStruct) -> "afx_msg void": ...
    def OnSysColorChange(self) -> "afx_msg void": ...
    #}}AFX_MSG
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this


    class CRectangle:
        # public:  (we are all consenting adults here)
        def __init__(self, pCtrl, pDC, iIndent, rcBounds): ...
        def __del__(self): ...
        def DrawRectangle(self, pCtrl) -> None: ...
        def HitTest(self, pt) -> "BOOL": ...
        def DrawPlus(self) -> None: ...
        def DrawMinus(self) -> None: ...
        def GetLeft(self) -> "int":
            return m_left
        def GetTop(self) -> "int":
            return m_top
        def GetHitTestRect(self) -> "CRect":
            return CRect(m_left_top, m_right_bottom)
        # private:  (we are all consenting adults here)
        self.m_pDC: "CDC" = None
        self.m_right_bottom: "SIZE" = None
        self.m_left: "int" = None
        self.m_top: "int" = None
        self.m_left_top: "POINT" = None
        self.m_topdown: "int" = None

#the nested class
class CSuperGridCtrl(:CTreeItem : CObject):
    # public:  (we are all consenting adults here)
    def CTreeItem(self, m_bSetChildFlag):
        pass
    def __del__(self): ...
    self.m_listChild: "CObList" = None
    self.m_pParent: "CTreeItem" = None
    self.m_lpNodeInfo: "CItemInfo" = None
    self.m_bHideChildren: "BOOL" = None
    self.m_nIndex: "int" = None  #CListCtrl index
    self.m_nIndent: "int" = None
    self.m_bSetChildFlag: "int" = None
    # friend class CSuperGridCtrl  (python has no friends)
#///////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////
#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ will insert additional declarations immediately before the previous line.

# #endif // !defined(AFX_SUPERGRIDCTRL_H__C6DF1701_806D_11D2_9A94_002018026B76__INCLUDED_)
