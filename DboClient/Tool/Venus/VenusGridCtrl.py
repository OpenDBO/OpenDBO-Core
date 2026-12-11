# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusGridCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusGridCtrl.cpp` (796 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# VenusGridCtrl.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusGridCtrl import *  # noqa: F403 (it is fine)
from ComboInListView import *  # noqa: F403 (it is fine)


# CVenusGridCtrl

#IMPLEMENT_DYNAMIC(CVenusGridCtrl, CSuperGridCtrl)
def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():



        # CVenusGridCtrl 메시지 처리기입니다.

        #------------------------------------------------------------------
        #	FuncName	: ResetTreeItemName
        #	Desc		:
        #	Parameter	:
        #	Return		:
        #------------------------------------------------------------------
        def ResetTreeItemName(self, strName) -> None:
            pSelectItem = GetTreeItem(GetSelectedItem())
            if pSelectItem == None:
                return
            pInfo = GetData(pSelectItem)

            SetItemText(NodeToIndex(pSelectItem), 0, strName)
            pInfo.SetItemText(strName)

            UpdateData(pSelectItem, pInfo)

            SetRedraw(1)
            InvalidateRect(None)
            UpdateWindow()

#------------------------------------------------------------------
#	FuncName	: GetRootItem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetSelectRootItem(self) -> "CSuperGridCtrl.CTreeItem":
    nItem = GetSelectedItem()
    if nItem == -1:
        return None

    pRootItem = GetTreeItem(nItem)
    while GetParentItem(pRootItem) != None:
        pRootItem = GetParentItem(pRootItem)
    return pRootItem

#------------------------------------------------------------------
#	FuncName	: BuildTreeItem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def BuildTreeItem(self, strName, nImage, data, pParentItem, bUpdate=False */, state=0 */) -> "CSuperGridCtrl.CTreeItem":
    lpItemInfo = CItemInfo()
    lpItemInfo.SetImage(nImage)
    lpItemInfo.SetItemText(strName)
    lpItemInfo.SetCheck(True)
    lpItemInfo.m_lParam = data

    pNewItem = (pParentItem == None) ? InsertRootItem(lpItemInfo) : InsertItem(pParentItem, lpItemInfo, bUpdate)

    # state = LVIS_SELECTED | LVIS_FOCUSED
    SetItemState(NodeToIndex(pNewItem), state, state)
    InvalidateRect(None)
    UpdateWindow()
    return pNewItem

#------------------------------------------------------------------
#	FuncName	: InsertTreeItem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InsertTreeItem(self, strName, nImage, data, pParentItem, bExpand=True */, state=0 */) -> "CSuperGridCtrl.CTreeItem":
    lpItemInfo = CItemInfo()
    lpItemInfo.SetImage(nImage)
    lpItemInfo.SetItemText(strName)
    lpItemInfo.SetCheck(True)
    lpItemInfo.m_lParam = data

    pNewItem = (pParentItem == None) ? InsertRootItem(lpItemInfo) : InsertItem(pParentItem, lpItemInfo, True)

    if pParentItem != None and bExpand:
        Expand(pParentItem, NodeToIndex(pParentItem))

    # state = LVIS_SELECTED | LVIS_FOCUSED
    SetItemState(NodeToIndex(pNewItem), state, state)
    InvalidateRect(None)
    UpdateWindow()
    return pNewItem

#override called when OnLButtondown
def OnControlLButtonDown(self, nFlags, point, ht) -> None:
    #now I am sure I added a combobox some where, so check for this control
    pSelItem = GetTreeItem(ht.iItem)
    if pSelItem!=None:
        pInfo = GetData(pSelItem)
        ctrlType: "CItemInfo.CONTROLTYPE" = None
        if pInfo.GetControlType(ht.iSubItem-1, ctrlType):
            if ctrlType == CItemInfo.combobox:
                list = None
                pInfo.GetListData(ht.iSubItem-1, list)
                pList = ShowList(ht.iItem, ht.iSubItem, list)
        #
        # else //activate default edit control
        # CSuperGridCtrl::OnControlLButtonDown(nFlags, point, ht);

IDC_COMBOBOXINLISTVIEW = 0x1235
def ShowList(self, nItem, nCol, lstItems) -> "CComboBox":
    strFind = GetItemText(nItem, nCol)

    #basic code start
    rect: "CRect" = None
    offset = 0
    # Make sure that the item is visible
    if not EnsureVisible(nItem, True):
        return None
    GetSubItemRect(nItem, nCol, LVIR_BOUNDS, rect)
    # Now scroll if we need to expose the column
    rcClient: "CRect" = None
    GetClientRect(rcClient)
    if offset + rect.left < 0 or offset + rect.left > rcClient.right:
        size: "CSize" = None
        size.cx = offset + rect.left
        size.cy = 0
        Scroll(size)
        rect.left -= size.cx

    rect.left += offset
    rect.right = rect.left + GetColumnWidth(nCol)
    if rect.right > rcClient.right:
        rect.right = rcClient.right
    #basic code end

    rect.bottom += 10 * rect.Height()  #dropdown area

    dwStyle = WS_CHILD | WS_VISIBLE | WS_VSCROLL | WS_HSCROLL|CBS_DROPDOWNLIST | CBS_DISABLENOSCROLL
    pList = CComboInListView(nItem, nCol, lstItems)
    pList.Create(dwStyle, rect, self, IDC_COMBOBOXINLISTVIEW)
    pList.ModifyStyleEx(0,WS_EX_CLIENTEDGE)  #can we tell at all
    pList.SetHorizontalExtent(CalcHorzExtent(pList, lstItems))
    pList.ShowDropDown()
    pList.SelectString(-1, strFind.GetBuffer(1))
    # The returned pointer should not be saved
    return pList
def CalcHorzExtent(self, pWnd, pList) -> "int":
    nExtent = 0
    if pWnd!=None:
        pDC = pWnd.GetDC()
        hFont = pWnd.SendMessage(WM_GETFONT)  #why not pWnd->GetFont();..I like the send thing alot and
        pFont = CFont.FromHandle(hFont)  #this way I get to use this function..cool :)
        if pFont!=None:  #ya what ever makes me happy,.right :}
            pOldFont = pDC.SelectObject(pFont)
            newExtent: "CSize" = None
            pos = pList.GetHeadPosition()
            while pos != None:
                CString str(pList.GetNext(pos))
                newExtent = pDC.GetTextExtent(str)
                newExtent.cx += 6
                if newExtent.cx > nExtent:
                    nExtent = newExtent.cx
            pDC.SelectObject(pOldFont)
        pWnd.ReleaseDC(pDC)
    return nExtent

#helper function to copy CItemInfo used when drag/drop you must override this this function to suit your own CItemInfo class
def CopyData(self, lpSrc) -> "CItemInfo":
    ASSERT(lpSrc!=None)
    lpDest = CItemInfo
    #well okay I put all the copy thing in one function, located in CItemInfo class,
    #so you should check out this function, remember to modify this function each time you add new data to CItemInfo class.
    lpDest.CopyObjects(lpSrc)
    return lpDest


#override, like red!
def GetCellRGB(self) -> "COLORREF":
    return RGB(192,0,0)


#this is my override of GetIcon, override this to set what ever icon suits you
def GetIcon(self, pItem) -> "int":
    if pItem!=None:
        n = GetData(pItem).GetImage()
        if n!=-1:
            return n

        iImage = 0
        if ItemHasChildren(pItem):
            IsCollapsed(pItem) ? iImage = 1/*close icon*/:iImage = 0;/*open icon*/
        else:
            iImage = 2  #doc icon
        return iImage
    return 0

def OnUpdateListViewItem(self, lpItem, plvItem) -> None:
    #put some extra validation here
    str = plvItem.pszText
    if not str.Compare(_T("Bugs: Impossible")):
        str+=_T(" (selfconfidence allright)")  #that's valid enough	:?
        lp = GetData(lpItem)
        if lp!=None:
            if plvItem.iSubItem==0:
                lp.SetItemText(str)
            else:  #subitem data
                lp.SetSubItemText(plvItem.iSubItem-1, str)
            UpdateData(lpItem, lp)  #update internal nodes
        SetItemText(plvItem.iItem, plvItem.iSubItem, str.GetBuffer(1))
    else:
        CSuperGridCtrl.OnUpdateListViewItem(lpItem, plvItem)




def OnItemLButtonDown(self, ht) -> "BOOL":
    if ht.iItem!=-1:
        # #ifdef _WHAT_EVER_  (preprocessor? i barely know her)
        pSelItem = GetTreeItem(ht.iItem)
        if pSelItem!=None:
            pInfo = GetData(pSelItem)
            if (ht.iSubItem==0) and (pInfo.GetItemText()==CString(_T("Hello World"))):
                AfxMessageBox("no can do buddy")
                return 0

            for i in range(0, pInfo.GetItemCount()):
                if i==ht.iSubItem-1:
                    str = pInfo.GetSubItem(i)
                    if str == CString(_T("Ethan Hunt")):
                        AfxMessageBox("Tom Cruise\nliked him in a few good men")
                        return 0
        # #endif
    return 1

def OnVkReturn(self) -> "BOOL":
    bResult = False
    iItem = GetNextItem( -1, LVNI_ALL | LVNI_SELECTED)
    if GetCurSubItem() != -1 and iItem != -1:
        pSelItem = GetTreeItem(iItem)
        if pSelItem!=None:
            pHeader = GetDlgItem(0)
            iSubItem = Header_OrderToIndex(pHeader.m_hWnd, GetCurSubItem())
            pInfo = GetData(pSelItem)
            ctrlType: "CItemInfo.CONTROLTYPE" = None
            if pInfo.GetControlType(iSubItem-1, ctrlType):
                match ctrlType:
                    # put in your own control here
                    case CItemInfo::
                        datecontrol:break
                    case CItemInfo::
                        spinbutton:break
                    case CItemInfo::
                        dropdownlistviewwhatevercontrol:break
                    case CItemInfo::
                        combobox:
                            pass  # TODO(snake): port the rest of this

                        list = None
                        pInfo.GetListData(iSubItem-1, list)
                        pList = ShowList(iItem, iSubItem, list)
                        bResult=True  #I'll handle it from here
                    case _:
                        break
    return bResult

def HowToInsertItemsAfterTheGridHasBeenInitialized(self, nIndex, str) -> None:
    pSelItem = GetTreeItem(nIndex)
    if pSelItem != None:
        SetRedraw(0)
        bUpdate = False
        if not IsCollapsed(pSelItem):
            bUpdate = True  #Children are expanded, want to see update right away if not no visual update

        lpRelative = CItemInfo()
        lpRelative.SetItemText(str)
        lpRelative.AddSubItemText(_T("I am"))
        lpRelative.AddSubItemText(_T("now"))
        lpRelative.AddSubItemText(_T("going to insert"))
        lpRelative.AddSubItemText(_T("some items"))

        pParent = InsertItem(pSelItem, lpRelative, bUpdate)
        for i in range(0, GetNumCol()):
            lpItemInfo = CItemInfo()
            strItem: "CString" = None
            strItem.Format(_T("Item %d"), i)
            #add items text
            lpItemInfo.SetItemText(strItem)
            #add subitem text
            for y in range(0, GetNumCol()-1):
                str: "CString" = None
                str.Format(_T("SubItem %d of %s"), y, lpItemInfo.GetItemText())
                lpItemInfo.AddSubItemText(str)
            #set combobox in last col
            lpItemInfo.SetControlType(CItemInfo.combobox, GetNumCol()-2)
            list: "CStringList" = None
            for x in range(0, 3):
                str: "CString" = None
                str.Format("ListItem %d",x)
                list.AddTail(str)
            lpItemInfo.SetListData(GetNumCol()-2, list)

            InsertItem(pParent, lpItemInfo)
        SetRedraw(1)
        InvalidateRect(None)
        UpdateWindow()



def HowToLoopThroughAllItems_if_we_wanted_to_print_them_or_what_ever(self, pDC) -> None:
    tm: "TEXTMETRIC" = None
    pDC.GetTextMetrics(tm)
    cy = tm.tmHeight + tm.tmExternalLeading
    nLineY = 0
    nLineY+=cy

    pDC.TextOut(10, nLineY, _T("GIVE ME A BREAK YOU KNOW PRINT PREVIEW IS NOT THE ISSUE HERE"))
    nLineY+=cy
    nLineY+=cy
    nIndex = GetNextItem(-1, LVNI_ALL | LVNI_SELECTED)  #print from current node
    if nIndex!=-1:
        #GetHeadPosition
        pos = GetRootHeadPosition()
        while pos != None:
            pParent = GetNextRoot(pos)
            pItem = pParent
            lp = GetData(pParent)

            strData = lp.GetItemText()
            strData+='\t'
            nLineY+=cy
            for nCol in range(0, lp.GetItemCount()):
                str = lp.GetSubItem(nCol)
                strData+=str
                strData+='\t'
            pDC.TabbedTextOut(10,nLineY,strData,strData.GetLength(), 0, None, 0)
            nLineY+=cy
            #GetNext ....loop through all children
            while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                pCur = GetNext(pParent,pItem, True, False/*regardless of the item are hidden or not*/)

                if not IsChildOf(pParent, pCur):
                    break
                else:
                    if pCur==pItem:
                        break

                lp = GetData(pCur)
                strData = lp.GetItemText()
                strData+='\t'
                for nCol in range(0, lp.GetItemCount()):
                    str = lp.GetSubItem(nCol)
                    strData+=str
                    strData+='\t'
                pDC.TabbedTextOut(10,nLineY,strData,strData.GetLength(), 0, None, 0)
                nLineY+=cy
                pItem=pCur



def HowToLoopThroughAllItems_that_has_a_checkmark_and_print_them_or_what_ever(self, pDC) -> None:
    tm: "TEXTMETRIC" = None
    pDC.GetTextMetrics(tm)
    cy = tm.tmHeight + tm.tmExternalLeading
    nLineY = 0
    nLineY+=cy

    pDC.TextOut(10,nLineY,_T("GIVE ME A BREAK YOU KNOW PRINT PREVIEW IS NOT THE ISSUE HERE"))
    nLineY+=cy
    nLineY+=cy
    if not GetItemCount():
        return

    nIndex = 0  #has to be the root
    if nIndex!=-1:
        #do a GetHeadPosition
        pos = GetRootHeadPosition()
        while pos != None:
            pParent = GetNextRoot(pos)
            pItem = pParent
            lp = GetData(pParent)
            if lp.GetCheck():  #very hard :)=
                strData = lp.GetItemText()
                strData+='\t'
                nLineY+=cy
                for nCol in range(0, lp.GetItemCount()):

                    str = lp.GetSubItem(nCol)
                    strData+=str
                    strData+='\t'
                pDC.TabbedTextOut(10,nLineY,strData,strData.GetLength(), 0, None, 0)
                nLineY+=cy
            #GetNext ....loop through all children
            while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                pCur = GetNext(pParent, pItem, True, False/*regardless of the item are hidden or not*/)
                if not IsChildOf(pParent, pCur):
                    break
                else:
                    if pCur==pItem:
                        break


                lp = GetData(pCur)
                if lp.GetCheck():
                    strData = lp.GetItemText()
                    strData+='\t'
                    for nCol in range(0, lp.GetItemCount()):
                        str = lp.GetSubItem(nCol)
                        strData+=str
                        strData+='\t'
                    pDC.TabbedTextOut(10,nLineY,strData,strData.GetLength(), 0, None, 0)
                    nLineY+=cy
                pItem=pCur
        #while
    #if


#HOWTO: Search nodeptr that have a specific item and subitems also shows you how to select the node and delete it
def HowToSearch_I_am_using_hardcoded_values_here_cause_I_am_tired_now(self) -> None:

    #one Item and two Subitems
    pNode = Search(__T("Hello World"),_T("Happy"),_T("Programming"),None)

    if pNode!=None:
        pInfo = GetData(pNode)
        AfxMessageBox(_T("Found Item ") + pInfo.GetItemText())
    else:
        AfxMessageBox(_T("not found"))
    #one Item and one Subitem
    pNode1 = Search(_T("Mission: Impossible"),_T("Allan Nielsen"),None)
    if pNode1!=None:
        pInfo = GetData(pNode1)
        AfxMessageBox(_T("Found Item ") + pInfo.GetItemText())

    else:
        AfxMessageBox(_T("not found"))

    #one Item and one Subitem
    pNode2 = Search(_T("Training Agent"),_T("Mr. Bean"),None)
    if pNode2!=None:
        pInfo = GetData(pNode2)
        AfxMessageBox(_T("Found Item") + pInfo.GetItemText())
    else:
        AfxMessageBox(_T("not found"))

    pNode3 = Search(_T("BC"),None)
    if pNode3!=None:
        pInfo = GetData(pNode3)
        AfxMessageBox(_T("Found Item ") + pInfo.GetItemText())
        nIndex = SelectNode(pNode3)
        if nIndex!=-1:
            if AfxMessageBox(_T("Do you want to delete it"),MB_OKCANCEL)==IDOK:
                DeleteItemEx(pNode3, nIndex)
    else:
        AfxMessageBox(_T("not found"))

    pItem = None

    pos = GetRootHeadPosition()
    while pos != None:
        pRoot = GetNextRoot(pos)
        pItem = SearchEx(pRoot, "AB")
        if pItem!=None:
            pInfo = GetData(pItem)
            AfxMessageBox(_T("Found Item ") + pInfo.GetItemText())
            nIndex = SelectNode(pItem)
            if nIndex!=-1:
                if AfxMessageBox(_T("Do you want to delete it"),MB_OKCANCEL)==IDOK:
                    DeleteItemEx(pItem, nIndex)

    if pItem == None:
        AfxMessageBox(_T("not found"))



def OnDeleteItem(self, pItem, nIndex) -> "BOOL":
    return 1



def OnItemExpanding(self, pItem, iItem) -> "BOOL":
    return 1


def OnItemExpanded(self, pItem, iItem) -> "BOOL":
    return 1


def OnCollapsing(self, pItem) -> "BOOL":
    return 1



def OnItemCollapsed(self, pItem) -> "BOOL":
    return 1

#this is just one way to search items...strItem must match and then all subitems must be
#a match before returning the node
#the search function here search all nodes regardless if collapsed or expanded
def Search(self, strItem, *args) -> "CVenusGridCtrl.CTreeItem":
    if not GetItemCount():
        return None

    args: "va_list" = None
    va_start(args, strItem)
    nCount = 0

    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        lpsz = va_arg(args, LPCTSTR)
        if lpsz==None:
            break
        nCount += 1


    pos = GetRootHeadPosition()
    while pos != None:
        pParent = GetNextRoot(pos)
        pItem = pParent
        lp = GetData(pParent)
        strData = lp.GetItemText()
        if strData==strItem:  #must be a match before going further...suit you self
            va_start(args, strItem)
            nResult = 0
            for i in range(0, nCount):
                lpsz = va_arg(args, LPCTSTR)
                for nCol in range(0, lp.GetItemCount()):
                    str = lp.GetSubItem(nCol)
                    if not str.CompareNoCase(lpsz):
                        nResult += 1
                        break
            va_end(args)
            if nCount==nResult:  #all args was found return node
                return pParent

        #GetNext ....loop through all children
        while True:  # was: for(;;)  TODO(snake): figure out what this loop does
            pCur = GetNext(pParent, pItem, True, False/*regardless of the item are hidden or not, set to True if only visible items must be included in the search*/)
            if not IsChildOf(pParent, pCur):
                break
            else:
                if pCur==pItem:
                    break
            lp = GetData(pCur)
            strData = lp.GetItemText()
            if strData==strItem:  #must be a match before going further
                va_start(args, strItem)
                nResult = 0
                for i in range(0, nCount):
                    lpsz = va_arg(args, LPCTSTR)
                    for nCol in range(0, lp.GetItemCount()):
                        str = lp.GetSubItem(nCol)
                        if not str.CompareNoCase(lpsz):
                            nResult += 1
                            break
                va_end(args)
                if nCount==nResult:  #all args was found return node
                    return pCur
            pItem=pCur  #next;
    return None



def SortData(self) -> None:
    nIndex = GetNextItem(-1, LVNI_ALL | LVNI_SELECTED)
    if nIndex==-1:
        return

    pItem = CTreeItem(GetItemData(nIndex))

    if AfxMessageBox("Sort all children(Yes)\nor just sort rootitems(No)",MB_YESNO)==IDYES:
        Sort(pItem, True)
    else:
        Sort(pItem, False)
    #do a simple refresh thing
    if ItemHasChildren(pItem):
        SetRedraw(0)
        Collapse(pItem)
        Expand(pItem, nIndex)
        SetRedraw(1)



#another search thing
def SearchEx(self, pStartPosition, strItem) -> "CVenusGridCtrl.CTreeItem":
    lp = GetData(pStartPosition)
    #if(lp->GetCheck()) another condition here maybe
    strData = lp.GetItemText()
    if strData==strItem:
        return pStartPosition

    nChildren = NumChildren(pStartPosition)
    if nChildren > 0:
        pos = GetHeadPosition(pStartPosition)
        while pos:
            pChild = GetNextChild(pStartPosition, pos)
            lp = GetData(pChild)
            strData = lp.GetItemText()
            if strData==strItem:
                return pChild

    pos = GetHeadPosition(pStartPosition)
    while pos:
        pChild = GetNextChild(pStartPosition, pos)
        lp = GetData(pChild)
        strData = lp.GetItemText()
        if strData==strItem:
            return pChild

        pChild = SearchEx(pChild, strItem)
        if pChild!=None:
            return pChild
    return None
