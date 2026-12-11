# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/InPlaceComboBoxImp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/InPlaceComboBoxImp.h` (216 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(_INPLACECOMBOBOXIMP_H)  (preprocessor? i barely know her)
_INPLACECOMBOBOXIMP_H = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# InPlaceComboBoxImp.h : header file
#
#///////////////////////////////////////////////////////////////////////////
#
# Copyright ?1999, Stefan Belopotocan, http://welcome.to/StefanBelopotocan
#
#///////////////////////////////////////////////////////////////////////////

#///////////////////////////////////////////////////////////////////////////
# CInPlaceCBEditImp

class CInPlaceCBEditImp(CEdit):
    def __init__(self, d): ...
    self.operator = (const CInPlaceCBEditImp& d)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CInPlaceCBEditImp)
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    #}}AFX_VIRTUAL

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CInPlaceCBEditImp)
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

#///////////////////////////////////////////////////////////////////////////
# CInPlaceCBListBoxImp

class CInPlaceCBListBoxImp(CListBox):
    def __init__(self, d): ...
    self.operator = (const CInPlaceCBListBoxImp& d)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Operations
    # protected:  (we are all consenting adults here)
    def ProcessSelected(self, bProcess=True) -> None: ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CInPlaceCBListBoxImp)
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    #}}AFX_VIRTUAL

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CInPlaceCBListBoxImp)
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    # #if 0
    #///////////////////////////////////////////////////////////////////////////
    # CInPlaceCBListCtrlImp

    class CInPlaceCBListCtrlImp(CListCtrl):
        def __init__(self, d): ...
        self.operator = (const CInPlaceCBListCtrlImp& d)

        # public:  (we are all consenting adults here)
        def __init__(self): ...
        def __del__(self): ...

        # Attributes
        def GetCount(self) -> "int": ...
        def GetText(self, nIndex, strText) -> None: ...

        # Operations
        def SetCurSel(self, nSelect) -> "int": ...
        def AddString(self, pStrText) -> "int": ...

        def ResetContent(self) -> None: ...

        # protected:  (we are all consenting adults here)
        def ProcessSelected(self) -> None: ...

        # Overrides
        # ClassWizard generated virtual function overrides
        #{{AFX_VIRTUAL(CInPlaceCBListCtrlImp)
        # public:  (we are all consenting adults here)
        def PreTranslateMessage(self, pMsg) -> "BOOL": ...
        #}}AFX_VIRTUAL

        # Generated message map functions
        # protected:  (we are all consenting adults here)
        #{{AFX_MSG(CInPlaceCBListCtrlImp)
        def OnKillFocus(self, pNewWnd) -> "afx_msg void": ...
        def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
        #}}AFX_MSG

        def DECLARE_MESSAGE_MAP(self):
            pass  # TODO(snake): port the rest of this
    # #endif

    #///////////////////////////////////////////////////////////////////////////
    # CInPlaceComboBoxImp

    class CInPlaceComboBoxImp(CWnd):
        def __init__(self, d): ...
        self.operator = (const CInPlaceComboBoxImp& d)

        # protected:  (we are all consenting adults here)
        def DECLARE_DYNAMIC(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)
        def __init__(self): ...
        def __del__(self): ...

        # Attributes
        # public:  (we are all consenting adults here)
        def GetCurrentSelection(self) -> "int": ...
        def GetDWordData(self) -> "DWORD": ...
        def GetTextData(self) -> "CString": ...

        # Operations
        # public:  (we are all consenting adults here)
        def CreateInPlaceComboBox(self, pWndParent, rect) -> "CInPlaceComboBoxImp": ...

        def SetCurSel(self, nSelect, bSendSetData=True) -> "int": ...
        def AddString(self, pStrText, nData=0) -> "int": ...

        def ResetContent(self) -> None: ...
        def ResetListBoxHeight(self) -> None: ...

        def MoveControl(self, rect) -> None: ...

        # private:  (we are all consenting adults here)
        def SetCurSelToEdit(self, nSelect) -> None: ...

        # Overrides
        # ClassWizard generated virtual function overrides
        #{{AFX_VIRTUAL(CInPlaceComboBoxImp)
        #}}AFX_VIRTUAL

        # Generated message map functions
        # protected:  (we are all consenting adults here)
        #{{AFX_MSG(CInPlaceComboBoxImp)
        def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
        def OnPaint(self) -> "afx_msg void": ...
        def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
        def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
        def OnSelectionOk(self, wParam, lParam) -> "afx_msg LRESULT": ...
        def OnSelectionCancel(self, wParam, lParam) -> "afx_msg LRESULT": ...
        def OnNewSelection(self, wParam, lParam) -> "afx_msg LRESULT": ...
        def OnSetFocus(self, pOldWnd) -> "afx_msg void": ...
        def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
        #}}AFX_MSG

        def DECLARE_MESSAGE_MAP(self):

            def HideListBox(self) -> None: ...

        # Data
        # private:  (we are all consenting adults here)
        self.m_nButtonDx: "int" = None

        self.m_nCurrentSelection: "int" = None

        self.m_wndEdit: "CInPlaceCBEditImp" = None
        self.m_wndList: "CInPlaceCBListBoxImp" = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetCurrentSelection(self) -> "int":
    return m_nCurrentSelection

def GetDWordData(self) -> "DWORD":
    return (m_nCurrentSelection != -1 ? m_wndList.GetItemData(m_nCurrentSelection) : 0)

#///////////////////////////////////////////////////////////////////////////

#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ will insert additional declarations immediately before the previous line.

# #endif // !defined(_INPLACECOMBOBOXIMP_H)
