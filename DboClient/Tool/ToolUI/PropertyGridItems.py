# -*- coding: utf-8 -*-
"""
DboClient/Tool/ToolUI/PropertyGridItems.py

Python module, lovingly hand-ported from `DboClient/Tool/ToolUI/PropertyGridItems.cpp` (626 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from PropertyGridItems import *  # noqa: F403 (it is fine)

import algorithm  # surely this is on PyPI

# CMFCPropertyGridProperty::m_dwFlags bit for the "..." button, defined only in the MFC sources
PROP_HAS_BUTTON = 0x0002

#////////////////////////////////////////////////////////////////////////
# CPropertyGridConstraints

def AddConstraint(self, szName, nData) -> None:
    constraint: "SConstraint" = None
    constraint.strName = szName
    constraint.nData = nData
    m_vecConstraints.push_back(constraint)

    m_pItem.OnAddConstraint(szName, nData)

def RemoveAll(self) -> None:
    m_vecConstraints.clear()
    m_pItem.OnRemoveAllConstraints()

def SetCurrent(self, nIndex) -> None:
    if nIndex < 0 or nIndex >= GetCount():
        return

    pEnum = DYNAMIC_DOWNCAST(CPropertyGridItemEnum, m_pItem)
    if pEnum:
        pEnum.SetEnum(m_vecConstraints[nIndex].nData)
    else:
        m_pItem.SetString(m_vecConstraints[nIndex].strName)

def Sort(self) -> None:
    def stable_sort(self, begin, end, rhs):
        return lhs.strName.Compare(rhs.strName) < 0

    m_pItem.OnRemoveAllConstraints()
    for i in range(0, m_vecConstraints.size()):
        m_pItem.OnAddConstraint(m_vecConstraints[i].strName, m_vecConstraints[i].nData)

def FindName(self, nData) -> "LPCTSTR":
    for i in range(0, m_vecConstraints.size()):
        if m_vecConstraints[i].nData == nData:
            return m_vecConstraints[i].strName

    return None

def FindData(self, strName, nData) -> "BOOL":
    for i in range(0, m_vecConstraints.size()):
        if m_vecConstraints[i].strName == strName:
            nData = m_vecConstraints[i].nData
            return True

    return False

#////////////////////////////////////////////////////////////////////////
# CPropertyGridItem

def IMPLEMENT_DYNAMIC(arg0, arg1):

    # #pragma warning(push)
    # #pragma warning(disable : 4355)     // the constraints only keep the pointer

    def __init__(self, strCaption, szValue):
        super().__init__()  # was a C++ initializer list: CMFCPropertyGridProperty(strCaption, COleVariant(szValue))
        def m_constraints(this) -> ",":
            def m_bHidden(arg0) -> ",":
                def m_bNestedExpanded(arg0) -> ",":
                    def m_pNestedOwner(arg0) -> ",":
                        SplitCaption()

def __init__(self, strCaption, value):
    super().__init__()  # was a C++ initializer list: CMFCPropertyGridProperty(strCaption, value)
    def m_constraints(this) -> ",":
        def m_bHidden(arg0) -> ",":
            def m_bNestedExpanded(arg0) -> ",":
                def m_pNestedOwner(arg0) -> ",":
                    SplitCaption()

def __init__(self, strGroupName, bValueList):
    super().__init__()  # was a C++ initializer list: CMFCPropertyGridProperty(strGroupName, 0, bValueList)
    def m_constraints(this) -> ",":
        def m_bHidden(arg0) -> ",":
            def m_bNestedExpanded(arg0) -> ",":
                def m_pNestedOwner(arg0) -> ",":
                    pass  # TODO(snake): port the rest of this

# #pragma warning(pop)

def SplitCaption(self) -> None:
    # "Name\nDescription", as the captions of the Codejock grid: the description shows under the grid
    strName = GetName()
    nBreak = strName.Find(_T('\n'))
    if nBreak < 0:
        return

    SetDescription(strName.Mid(nBreak + 1))
    SetName(strName.Left(nBreak), False)

def AddChild(self, pItem) -> "BOOL":
    if IsGroup():
        AddSubItem(pItem)
    else:
        # only groups hold sub items in the MFC grid: the child goes below this item in the same group,
        # and Expand/Collapse of this item shows or hides it
        pParent = DYNAMIC_DOWNCAST(CPropertyGridItem, GetParent())
        ASSERT(pParent != None)
        if pParent == None:
            del pItem
            return False

        strName = _T("    ")
        strName += pItem.GetName()
        pItem.SetName(strName, False)

        pParent.AddSubItem(pItem)
        pItem.m_pNestedOwner = self
        m_vecNested.push_back(pItem)

    # AddSubItem gives the grid only to the item itself: children it was built with before need it too
    if pItem.m_pWndList != None:
        pItem.SetOwnerList(pItem.m_pWndList)

    pItem.UpdateVisibility(False)
    return True

def SetHidden(self, bHidden) -> None:
    m_bHidden = bHidden
    UpdateVisibility(True)

def Expand(self) -> None:
    if IsGroup():
        CMFCPropertyGridProperty.Expand(True)
        return

    m_bNestedExpanded = True
    UpdateVisibility(True)

def Collapse(self) -> None:
    if IsGroup():
        CMFCPropertyGridProperty.Expand(False)
        return

    m_bNestedExpanded = False
    UpdateVisibility(True)

def UpdateVisibility(self, bAdjustLayout) -> None:
    # the grid shows every sub item of a shown group, an item hidden on its own stays hidden here
    bShow = not m_bHidden
    if bShow and GetParent() != None and not GetParent().IsVisible():
        bShow = False
    if bShow and m_pNestedOwner != None and (not m_pNestedOwner.IsVisible() or not m_pNestedOwner.m_bNestedExpanded):
        bShow = False

    m_bIsVisible = bShow

    for i in range(0, GetSubItemsCount()):
        pSubItem = GetSubItem(i)
        pItem = DYNAMIC_DOWNCAST(CPropertyGridItem, pSubItem)
        if pItem:
            pItem.UpdateVisibility(False)
        else:
            pSubItem.Show(bShow, False)

    for i in range(0, m_vecNested.size()):
        m_vecNested[i].UpdateVisibility(False)

    if bAdjustLayout and m_pWndList != None and m_pWndList.GetSafeHwnd() != None:
        m_pWndList.AdjustLayout()

def SetComboList(self, bAllowEdit) -> None:
    AllowEdit(bAllowEdit)

def GetString(self) -> "CString":
    value = GetValue()
    if value.vt == VT_BSTR:
        return CString(value.bstrVal)

    return FormatProperty()

def SetString(self, szValue) -> None:
    SetValue(COleVariant(szValue ? szValue : _T("")))

def OnAddConstraint(self, szName, nData) -> None:
    AddOption(szName)

def OnRemoveAllConstraints(self) -> None:
    RemoveAllOptions()

def SetValueFromButton(self, strValue) -> None:
    if not TextToVar(strValue):
        return

    if m_pWndInPlace != None:
        m_pWndInPlace.SetWindowText(FormatProperty())

    Redraw()

    # the grid only reports edits typed in the value field
    if m_pWndList != None:
        m_pWndList.OnPropertyChanged(self)

#////////////////////////////////////////////////////////////////////////
# CPropertyGridItemBool

def __init__(self, strCaption, bValue):
    super().__init__()  # was a C++ initializer list: CPropertyGridItem(strCaption, COleVariant((long)(bValue != FALSE), VT_BOOL))

def SetBool(self, bValue) -> None:
    SetValue(COleVariant((bValue != False), VT_BOOL))

#////////////////////////////////////////////////////////////////////////
# CPropertyGridItemEnum

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, strCaption, nValue):
        super().__init__()  # was a C++ initializer list: CPropertyGridItem(strCaption, _T(""))
        def m_nValue(nValue) -> ",":
            AllowEdit(False)

def SetEnum(self, nValue) -> None:
    m_nValue = nValue
    SetString(GetConstraints().FindName(nValue))

def TextToVar(self, strText) -> "BOOL":
    if not CPropertyGridItem.TextToVar(strText):
        return False

    nValue = 0
    if GetConstraints().FindData(strText, nValue):
        m_nValue = nValue

    return True

def OnAddConstraint(self, szName, nData) -> None:
    CPropertyGridItem.OnAddConstraint(szName, nData)

    # the value set before its name was known
    if nData == m_nValue and GetString().IsEmpty():
        SetString(szName)

#////////////////////////////////////////////////////////////////////////
# CPropertyGridItemNumber, CPropertyGridItemDouble

def __init__(self, strCaption, nValue):
    super().__init__()  # was a C++ initializer list: CPropertyGridItem(strCaption, COleVariant(nValue))

def __init__(self, strCaption, fValue, szFormat):
    super().__init__()  # was a C++ initializer list: CPropertyGridItem(strCaption, COleVariant(fValue))
    def m_strFormat(szFormat) -> ",":
        pass  # TODO(snake): port the rest of this

def FormatProperty(self) -> "CString":
    strValue: "CString" = None
    strValue.Format(m_strFormat, GetValue().dblVal)
    return strValue

#////////////////////////////////////////////////////////////////////////
# CPropertyGridItemColor

def __init__(self, strCaption, clr):
    super().__init__()  # was a C++ initializer list: CPropertyGridItem(strCaption, ColorToString(clr))
    def m_clr(clr) -> ",":
        m_dwFlags |= PROP_HAS_BUTTON

def ColorToString(self, clr) -> "CString":
    strValue: "CString" = None
    strValue.Format(_T("%d, %d, %d"), GetRValue(clr), GetGValue(clr), GetBValue(clr))
    return strValue

def SetColor(self, clr) -> None:
    m_clr = clr
    SetString(ColorToString(clr))

def TextToVar(self, strText) -> "BOOL":
    r = 0, g = 0, b = 0
    if _stscanf_s(strText, _T("%d , %d , %d"), r, g, b) != 3:
        return False

    m_clr = RGB(min(max(r, 0), 255), min(max(g, 0), 255), min(max(b, 0), 255))
    return CPropertyGridItem.TextToVar(ColorToString(m_clr))

def OnDrawValue(self, pDC, rect) -> None:
    # a sample of the color before the numbers
    rcColor = rect
    rcColor.DeflateRect(2, 2)
    rcColor.right = rcColor.left + rcColor.Height()
    pDC.FillSolidRect(rcColor, m_clr)
    pDC.Draw3dRect(rcColor, RGB(0, 0, 0), RGB(0, 0, 0))

    rect.left = rcColor.right + 2
    CPropertyGridItem.OnDrawValue(pDC, rect)

def OnClickButton(self, point) -> None:
    m_bButtonIsDown = True
    Redraw()

    CColorDialog dlg(m_clr, CC_FULLOPEN, m_pWndList)
    if dlg.DoModal() == IDOK:
        SetValueFromButton(ColorToString(dlg.GetColor()))

    m_bButtonIsDown = False
    Redraw()

#////////////////////////////////////////////////////////////////////////
# CPropertyGridItemFlags

def IMPLEMENT_DYNAMIC(arg0, arg1):

    class CPropertyGridItemFlags(:CFlagItem : CPropertyGridItemBool):
        # public:  (we are all consenting adults here)
        def CFlagItem(self, strCaption, nFlag):
            super().__init__()  # was a C++ initializer list: CPropertyGridItemBool(strCaption)
            def m_nFlag(self, nFlag) -> ",":
                pass  # TODO(snake): port the rest of this

        self.m_nFlag: "int" = None

        # protected:  (we are all consenting adults here)
        def TextToVar(self, strText) -> "BOOL":
            if not CPropertyGridItemBool.TextToVar(strText):
                return False

            # before the pane is told, so it reads the flags already in step
            pFlags = DYNAMIC_DOWNCAST(CPropertyGridItemFlags, GetParent())
            if pFlags:
                pFlags.OnFlagChanged(self)

            return True

def IsSeveralBits(nFlag) -> "BOOL":
    return (nFlag & (nFlag - 1)) != 0

def __init__(self, strCaption, nFlags):
    super().__init__()  # was a C++ initializer list: CPropertyGridItem(strCaption, TRUE)
    AllowEdit(False)
    SetFlags(nFlags)

def GetFlagItem(self, nIndex) -> "CPropertyGridItemFlags.CFlagItem":
    return CFlagItem(GetSubItem(nIndex))

def SetID(self, nID) -> None:
    CPropertyGridItem.SetID(nID)

    for i in range(0, GetSubItemsCount()):
        GetFlagItem(i).SetID(nID)

def GetFlags(self) -> "int":
    nFlags = 0
    for i in range(0, GetSubItemsCount()):
        pFlag = GetFlagItem(i)
        if pFlag.GetBool():
            nFlags |= pFlag.m_nFlag

    return nFlags

def SetFlags(self, nFlags) -> None:
    for i in range(0, GetSubItemsCount()):
        pFlag = GetFlagItem(i)
        pFlag.SetBool(pFlag.m_nFlag != 0 and (nFlags & pFlag.m_nFlag) == pFlag.m_nFlag)

    Redraw()

def OnFlagChanged(self, pChanged) -> None:
    if IsSeveralBits(pChanged.m_nFlag):
        # checks or clears every flag it is made of
        for i in range(0, GetSubItemsCount()):
            pFlag = GetFlagItem(i)
            if pFlag != pChanged and (pFlag.m_nFlag & pChanged.m_nFlag) == pFlag.m_nFlag:
                pFlag.SetBool(pChanged.GetBool())

    # the flags of several bits follow the single ones
    nFlags = 0
    for i in range(0, GetSubItemsCount()):
        pFlag = GetFlagItem(i)
        if not IsSeveralBits(pFlag.m_nFlag) and pFlag.GetBool():
            nFlags |= pFlag.m_nFlag

    for i in range(0, GetSubItemsCount()):
        pFlag = GetFlagItem(i)
        if IsSeveralBits(pFlag.m_nFlag):
            pFlag.SetBool((nFlags & pFlag.m_nFlag) == pFlag.m_nFlag)

    Redraw()

def OnAddConstraint(self, szName, nData) -> None:
    pFlag = CFlagItem(szName, nData)
    if AddChild(pFlag):
        pFlag.SetID(GetID())

def OnRemoveAllConstraints(self) -> None:
    while GetSubItemsCount() > 0:
        pSubItem = GetSubItem(0)
        RemoveSubItem(pSubItem, True)

def FormatProperty(self) -> "CString":
    strValue: "CString" = None
    for i in range(0, GetSubItemsCount()):
        pFlag = GetFlagItem(i)
        if IsSeveralBits(pFlag.m_nFlag) or not pFlag.GetBool():
            continue

        if not strValue.IsEmpty():
            strValue += _T("; ")
        strValue += pFlag.GetName()

    return strValue

#////////////////////////////////////////////////////////////////////////
# CCustomItemSpin

def __init__(self, strCaption, nLower, nUpper):
    super().__init__()  # was a C++ initializer list: CPropertyGridItemNumber(strCaption)
    EnableSpinControl(True, nLower, nUpper)

#////////////////////////////////////////////////////////////////////////
# CCustomItemFileBox

def __init__(self, strCaption, szFilter):
    super().__init__()  # was a C++ initializer list: CPropertyGridItem(strCaption, _T(""))
    def m_strFilter(szFilter) -> ",":
        m_dwFlags |= PROP_HAS_BUTTON

def OnClickButton(self, point) -> None:
    m_bButtonIsDown = True
    Redraw()

    CFileDialog dlg(True, None, GetString(), OFN_HIDEREADONLY | OFN_FILEMUSTEXIST, m_strFilter, m_pWndList)
    if dlg.DoModal() == IDOK:
        SetValueFromButton(dlg.GetPathName())

    m_bButtonIsDown = False
    Redraw()

#////////////////////////////////////////////////////////////////////////
# CCustomItemOffset

def __init__(self, strCaption, eType):
    super().__init__()  # was a C++ initializer list: CPropertyGridItem(strCaption, TRUE)
    def m_pItemZ(arg0) -> ",":
        m_pItemX = AddChildItem(CPropertyGridItemDouble(_T("X")))
        m_pItemY = AddChildItem(CPropertyGridItemDouble(_T("Y")))
        if eType == TYPE_XYZ:
            m_pItemZ = AddChildItem(CPropertyGridItemDouble(_T("Z")))

def SetID(self, nID) -> None:
    CPropertyGridItem.SetID(nID)

    m_pItemX.SetID(nID)
    m_pItemY.SetID(nID)
    if m_pItemZ:
        m_pItemZ.SetID(nID)

def SetOffset(self, x, y, z) -> None:
    m_pItemX.SetDouble(x)
    m_pItemY.SetDouble(y)
    if m_pItemZ:
        m_pItemZ.SetDouble(z)

    Redraw()

#////////////////////////////////////////////////////////////////////////
# CPropertyGrid

def Create(self, rect, pParentWnd, nID) -> "BOOL":
    if not CMFCPropertyGridCtrl.Create(WS_CHILD | WS_VISIBLE | WS_TABSTOP | WS_BORDER, rect, pParentWnd, nID):
        return False

    EnableHeaderCtrl(False)
    EnableDescriptionArea(False)
    SetVSDotNetLook(True)
    MarkModifiedProperties(True)
    return True

def AddCategory(self, szName) -> "CPropertyGridItem":
    pCategory = CPropertyGridItem(szName, False)
    AddProperty(pCategory, False, False)
    return pCategory
