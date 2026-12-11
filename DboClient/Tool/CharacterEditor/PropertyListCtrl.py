# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/PropertyListCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/PropertyListCtrl.cpp` (626 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropertyListCtrl.cpp : implementation file
#
#///////////////////////////////////////////////////////////////////////////
#
# Copyright ?1999, Stefan Belopotocan, http://welcome.to/StefanBelopotocan
#
#///////////////////////////////////////////////////////////////////////////

from stdafx import *  # noqa: F403 (it is fine)
from PropertyListCtrl import *  # noqa: F403 (it is fine)

from PropertyItem import *  # noqa: F403 (it is fine)

from UserMessageID import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

PROPERTY_LEFT_BORDER = 16


#///////////////////////////////////////////////////////////////////////////
# CPropertyListCtrl

def __init__(self):
    m_nSelectedItem = -1
    m_pWndInPlaceControl = None
    m_pPropertyItemManager = None

def GetPropertyItem(self, nIndex) -> "CPropertyItem":
    return nIndex >= 0 and nIndex < GetCount() ? CPropertyItem(GetItemData(nIndex)) : None

def SetPropertyItemManager(self, pPropertyItemManager) -> None:
    m_pPropertyItemManager = pPropertyItemManager
    if m_pPropertyItemManager:
        m_pPropertyItemManager.InitControl(self)
    else:
        m_nSelectedItem = -1

def GetItemValueRect(self, rect) -> None:
    rect.left += PROPERTY_LEFT_BORDER
    rect.left += rect.Width() / 2

    rect.DeflateRect(3, 0, 0, 1)

def NoInPlaceControl(self) -> None:
    del m_pWndInPlaceControl
    m_pWndInPlaceControl = None

def ResetContent(self) -> None:
    NoInPlaceControl()

    m_nSelectedItem = -1

    CListBox.ResetContent()

def PreSubclassWindow(self) -> None:
    CListBox.PreSubclassWindow()

    ModifyStyle(0, LBS_OWNERDRAWFIXED|LBS_NOINTEGRALHEIGHT|LBS_NOTIFY)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CPropertyListCtrl)
    def ON_WM_LBUTTONDOWN():
        def ON_WM_LBUTTONDBLCLK():
            def ON_CONTROL_REFLECT(arg0, arg1):
                def ON_MESSAGE(arg0, arg1):
                    #}}AFX_MSG_MAP
                    def END_MESSAGE_MAP():

                        #///////////////////////////////////////////////////////////////////////////
                        # CPropertyListCtrl message handlers

                        def DrawItem(self, lpDrawItemStruct) -> None:
                            # #if 1
                            if lpDrawItemStruct.itemAction & ODA_FOCUS:
                                return
                            # #endif

                            pPropertyItem = lpDrawItemStruct.itemData
                            ASSERT(pPropertyItem != None)

                            dc: "CDC" = None
                            dc.Attach(lpDrawItemStruct.hDC)

                            # R??k
                            rect: "CRect" = None
                            GetClientRect(rect)

                            nLeftBorder = rect.left + PROPERTY_LEFT_BORDER

                            # + / -
                            bTabItem = ToBool(pPropertyItem.IsKindOf(RUNTIME_CLASS(CPropertyItemCategory)))

                            if bTabItem:
                                CRect rcSign(lpDrawItemStruct.rcItem)
                                rcSign.right = nLeftBorder

                                rcSign.DeflateRect(4, 4)

                                rcSign.right += 1
                                rcSign.bottom += 1

                                dc.FillRect(rcSign, CBrush.FromHandle(GetStockObject(WHITE_BRUSH)))
                                dc.FrameRect(rcSign, CBrush.FromHandle(GetStockObject(BLACK_BRUSH)))

                                CPoint ptCenter(rcSign.CenterPoint())

                                # minus
                                dc.MoveTo(ptCenter.x - 2, ptCenter.y)
                                dc.LineTo(ptCenter.x + 3, ptCenter.y)

                                if not CPropertyItemCategory(pPropertyItem).GetChildrenVisible():
                                    # plus
                                    dc.MoveTo(ptCenter.x, ptCenter.y - 2)
                                    dc.LineTo(ptCenter.x, ptCenter.y + 3)

                            # Vertik?a v 푔vo
                            CPen pen(PS_SOLID, 1, RGB(198, 198, 198))
                            pOldPen = dc.SelectObject(pen)

                            dc.MoveTo(nLeftBorder, rect.top)
                            dc.LineTo(nLeftBorder, rect.bottom)

                            # Spodn??ara
                            rect = lpDrawItemStruct.rcItem
                            rect.left += PROPERTY_LEFT_BORDER

                            nBottom = rect.bottom - 1

                            dc.MoveTo(nLeftBorder, nBottom)
                            dc.LineTo(rect.right, nBottom)

                            # Odde푥va?st?cov
                            nLeftBorder += rect.Width() / 2

                            dc.MoveTo(nLeftBorder, rect.top)
                            dc.LineTo(nLeftBorder, nBottom)

                            # Text polo엒y
                            rect.left += 1
                            rect.bottom -= 1
                            rect.right = nLeftBorder

                            int nCrBackground, nCrText

                            if (lpDrawItemStruct.itemAction | ODA_SELECT) and (lpDrawItemStruct.itemState & ODS_SELECTED):
                                nCrBackground = COLOR_HIGHLIGHT
                                nCrText = COLOR_HIGHLIGHTTEXT
                            else:
                                nCrBackground = COLOR_WINDOW
                                nCrText = COLOR_WINDOWTEXT

                            crBackground = .GetSysColor(nCrBackground)
                            crText = .GetSysColor(nCrText)

                            dc.FillSolidRect(rect, crBackground)
                            crOldBkColor = dc.SetBkColor(crBackground)
                            crOldTextColor = dc.SetTextColor(crText)

                            rect.left += 3
                            rect.right -= 3

                            pOldFont = None
                            fontLabel: "CFont" = None

                            if bTabItem:
                                logFont: "LOGFONT" = None
                                pFont = GetFont()
                                pFont.GetLogFont(logFont)

                                logFont.lfWeight = FW_BOLD
                                fontLabel.CreateFontIndirect(logFont)

                                pOldFont = dc.SelectObject(fontLabel)

                            # Popis polo엒y
                            dc.DrawText(pPropertyItem.GetName(), rect, DT_SINGLELINE|DT_VCENTER)

                            dc.SelectObject(pOldPen)
                            dc.SetTextColor(crOldTextColor)
                            dc.SetBkColor(crOldBkColor)
                            #dc.SetBkMode(TRANSPARENT);

                            if pOldFont != None:
                                dc.SelectObject(pOldFont)

                            # Hodnota polo엒y
                            if not (lpDrawItemStruct.itemState & ODS_SELECTED):
                                rect = lpDrawItemStruct.rcItem
                                GetItemValueRect(rect)
                                pPropertyItem.DrawValue(dc, rect)

                                TRACE("\nDraw value of %s", pPropertyItem.GetName())

                            dc.Detach()

def DoCollapse(self, pPropertyItemTab, nItem) -> None:
    ASSERT(pPropertyItemTab.GetChildrenVisible())

    nItem += 1

    while True:  # was: for(int nNumber = pPropertyItemTab->GetNumberEnabledItems(); nNumber > 0; nNumber--)  TODO(snake): figure out what this loop does
        DeleteString(nItem)

    pPropertyItemTab.SetChildrenVisible(False)

def DoExpand(self, pPropertyItemTab, nItem) -> None:
    pos = pPropertyItemTab.GetHeadPosition()

    while pos != None:
        pPropertyItem = pPropertyItemTab.GetNext(pos)

        if pPropertyItem.GetEnabled():
            InsertPropertyItem(pPropertyItem, nItem += 1)

    pPropertyItemTab.SetChildrenVisible()

def DoCollapseExpand(self, nItem, pPropertyItem) -> None:
    if pPropertyItem == None:
        pPropertyItem = GetPropertyItem(nItem)

    ASSERT(pPropertyItem != None)

    if pPropertyItem.IsKindOf(RUNTIME_CLASS(CPropertyItemCategory)):
        if SetCurrentData():
            NoInPlaceControl()

        pPropertyItemTab = CPropertyItemCategory(pPropertyItem)

        if pPropertyItemTab.GetChildrenVisible():
            DoCollapse(pPropertyItemTab, nItem)
        else:
            DoExpand(pPropertyItemTab, nItem)

def OnLButtonDown(self, nFlags, point) -> None:
    CListBox.OnLButtonDown(nFlags, point)

    if point.x <= PROPERTY_LEFT_BORDER:
        DoCollapseExpand(GetCurSel())

    nItem = GetCurSel()
    pPropertyItem = GetPropertyItem(nItem)
    #ASSERT(pPropertyItem != NULL);

    if pPropertyItem != None:
        rect: "CRect" = None

        GetItemRect(nItem, rect)
        GetItemValueRect(rect)

        pPropertyItem.CreateInPlaceControl(self, rect, m_pWndInPlaceControl)

        m_nSelectedItem = nItem
        pPropertyItem.SetData(m_pWndInPlaceControl)
        m_pPropertyItemManager.OnLButtonDown(pPropertyItem, self, nItem)

def OnLButtonDblClk(self, nFlags, point) -> None:
    CListBox.OnLButtonDblClk(nFlags, point)

    DoCollapseExpand(GetCurSel())

    nItem = GetCurSel()
    pPropertyItem = GetPropertyItem(nItem)
    ASSERT(pPropertyItem != None)
    m_pPropertyItemManager.OnLButtonDown(pPropertyItem, self, nItem)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN:
        nItem = GetCurSel()
        nChar = char(pMsg.wParam)
        bDone = True

        pPropertyItem = GetPropertyItem(nItem)

        if pPropertyItem != None:
            if pPropertyItem.IsKindOf(RUNTIME_CLASS(CPropertyItemCategory)):
                bChildrenVisible = CPropertyItemCategory(pPropertyItem).GetChildrenVisible()

                match nChar:
                    case VK_RETURN:
                        DoCollapseExpand(nItem, pPropertyItem)
                    break
                    case VK_ADD:
                        if not bChildrenVisible:
                            DoExpand(pPropertyItem, nItem)
                    break
                    case VK_SUBTRACT:
                        if bChildrenVisible:
                            DoCollapse(pPropertyItem, nItem)
                    break
                    case _:
                        bDone = False
            else:
                match nChar:
                    case VK_RETURN:
                        case VK_TAB:
                            if m_pWndInPlaceControl != None:
                                m_pWndInPlaceControl.SetFocus()
                    break
                    case _:
                        bDone = False
        else:
            bDone = False

        if bDone:
            return True
        else:
            if GetFocus() == self and IsCharAlpha(nChar):
                if LookupPropertyItem(nChar):
                    OnSelChange()

                return True

    return CListBox.PreTranslateMessage(pMsg)

def FindPropertyItem(self, nStartChar, nFromIndex, nCount) -> "int":
    const CString strStartChar(nStartChar)

    while nCount -= 1:
        pPropertyItem = CPropertyItem(GetItemData(nFromIndex))
        ASSERT(pPropertyItem != None)

        if pPropertyItem.GetName().Left(1).CompareNoCase(strStartChar) == 0:
            return nFromIndex

        nFromIndex += 1

    return -1

def LookupPropertyItem(self, nStartChar) -> "bool":
    nCount = GetCount()

    if nCount:
        nCurrItem = GetCurSel() + 1

        if nCurrItem == nCount:
            nCurrItem = 0

        nFindIndex = FindPropertyItem(nStartChar, nCurrItem, nCount - nCurrItem)

        if nFindIndex == -1 and nCurrItem > 0:
            nFindIndex = FindPropertyItem(nStartChar, 0, nCurrItem)

        if nFindIndex != -1:
            SetCurSel(nFindIndex)
            return True

    return False

def SetCurrentData(self) -> "bool":
    if m_pWndInPlaceControl != None and m_nSelectedItem != -1:
        pPropertyItemEdited = GetPropertyItem(m_nSelectedItem)
        ASSERT(pPropertyItemEdited != None)

        pPropertyItemEdited.SetData(m_pWndInPlaceControl)
        m_pPropertyItemManager.OnDataChanged(pPropertyItemEdited, self, m_nSelectedItem)

        return True

    return False

def OnSetData(self, wParam, lParam) -> "LRESULT":
    SetCurrentData()

    return True

def OnSelChange(self) -> None:
    nItem = GetCurSel()

    if m_nSelectedItem != nItem:
        #SetCurrentData();

        pPropertyItem = GetPropertyItem(nItem)
        ASSERT(pPropertyItem != None)

        rect: "CRect" = None

        GetItemRect(nItem, rect)
        GetItemValueRect(rect)

        pPropertyItem.CreateInPlaceControl(self, rect, m_pWndInPlaceControl)

        m_nSelectedItem = nItem

def ShowInPlaceControl(self, bShow) -> None:
    if m_pWndInPlaceControl:
        if bShow:
            pPropertyItem = GetPropertyItem(m_nSelectedItem)
            ASSERT(pPropertyItem != None)

            rect: "CRect" = None

            GetItemRect(m_nSelectedItem, rect)
            GetItemValueRect(rect)

            pPropertyItem.CreateInPlaceControl(self, rect, m_pWndInPlaceControl)


        m_pWndInPlaceControl.ShowWindow(bShow ? SW_SHOW : SW_HIDE)

def Refresh(self) -> None:
    ShowInPlaceControl(False)

    rect: "CRect" = None

    dc: "CDC" = None
    dc.Attach(*GetDC())
    dc.SelectObject(GetFont())

    nItems = GetCount()
    crBkColor = dc.GetBkColor()

    for i in range(0, nItems):
        pPropertyItem = CPropertyItem(GetItemData(i))

        if not pPropertyItem.IsKindOf(RUNTIME_CLASS(CPropertyItemCategory)):
            GetItemRect(i, rect)
            GetItemValueRect(rect)

            rect.DeflateRect(1, 1)
            dc.FillSolidRect(rect, crBkColor)
            rect.InflateRect(1, 1)

            pPropertyItem.DrawValue(dc, rect)

    dc.Detach()

    ShowInPlaceControl()

#///////////////////////////////////////////////////////////////////////////
# CPropertyItemManager

def GetCategoryTab(self, nIndex) -> "CPropertyItemCategory":
    pos = m_listPropertyItemTabs.FindIndex(nIndex)
    ASSERT(pos != None)

    return m_listPropertyItemTabs.GetAt(pos)

def AddNewTab(self, pStrTabName) -> "CPropertyItemCategory":
    pNewTab = CPropertyItemCategory(pStrTabName)

    m_listPropertyItemTabs.AddTail(pNewTab)

    return pNewTab

def InitControl(self, pWndPropertyListCtrl) -> None:
    nItem = 0
    pos = m_listPropertyItemTabs.GetHeadPosition()

    while pos != None:
        pPropertyItemTab = m_listPropertyItemTabs.GetNext(pos)

        if pPropertyItemTab.GetEnabled():
            pWndPropertyListCtrl.InsertPropertyItem(pPropertyItemTab, nItem)
            pWndPropertyListCtrl.DoExpand(pPropertyItemTab, nItem)

            nItem += 1

#///////////////////////////////////////////////////////////////////////////
# CPropertyItemManagerAdaptable

def CheckState(self, pWndPropertyListCtrl, nFromControlIndex, nFromPropertyItemID) -> None:
    bDoInsert = False

    pos = m_listPropertyItemTabs.GetHeadPosition()

    while pos != None:
        pPropertyItemTab = m_listPropertyItemTabs.GetNext(pos)
        posTab = pPropertyItemTab.GetHeadPosition()

        if bDoInsert:
            if pPropertyItemTab.GetEnabled():
                pWndPropertyListCtrl.InsertPropertyItem(pPropertyItemTab, nFromControlIndex += 1)
                pPropertyItemTab.SetChildrenVisible()
            else:
                # T?o z?o엒a nieje pr?tupn?
                continue

        while posTab != None:
            pPropertyItem = pPropertyItemTab.GetNext(posTab)

            if bDoInsert:
                if pPropertyItem.GetEnabled():
                    pWndPropertyListCtrl.InsertPropertyItem(pPropertyItem, nFromControlIndex += 1)
            elif nFromPropertyItemID == pPropertyItem.GetPropertyID():
                # Na쉏el si polo엒u od ktorej by mali nasledova?zmeny
                nItems = pWndPropertyListCtrl.GetCount()

                if nItems != nFromControlIndex + 1:
                    # Zma?v쉋tky polo엒y
                    i = nItems - 1
                    nItems -= (nFromControlIndex + 1)

                    while nItems -= 1 > 0:
                        pWndPropertyListCtrl.DeleteString(i -= 1)

                bDoInsert = True
