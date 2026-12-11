# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/CheckComboBox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/CheckComboBox.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_CHECKCOMBOBOX_H__66750D93_95DB_11D3_9325_444553540000__INCLUDED_)  (preprocessor? i barely know her)
AFX_CHECKCOMBOBOX_H__66750D93_95DB_11D3_9325_444553540000__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000


class CCheckComboBox(CComboBox):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwStyle, rect, pParentWnd, nID) -> "BOOL": ...

    # Selects all/unselects the specified item
    def SetCheck(self, nIndex, bFlag) -> "INT": ...

    # Returns checked state
    def GetCheck(self, nIndex) -> "BOOL": ...

    # Selects all/unselects all
    def SelectAll(self, bCheck=True) -> None: ...

    # protected:  (we are all consenting adults here)
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CCheckComboBox)
    # protected:  (we are all consenting adults here)
    def DrawItem(self, lpDrawItemStruct) -> None: ...
    def MeasureItem(self, lpMeasureItemStruct) -> None: ...
    #}}AFX_VIRTUAL

    #{{AFX_MSG(CCheckComboBox)
    def OnCtlColorListBox(self, wParam, lParam) -> "afx_msg LRESULT": ...
    def OnGetText(self, wParam, lParam) -> "afx_msg LRESULT": ...
    def OnGetTextLength(self, wParam, lParam) -> "afx_msg LRESULT": ...
    def OnDropDown(self) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    # Routine to update the text
    def RecalcText(self) -> None: ...

    # The subclassed COMBOLBOX window (notice the 'L')
    self.m_hListBox: "HWND" = None

    # The string containing the text to display
    self.m_strText: "CString" = None
    self.m_bTextUpdated: "BOOL" = None

    # A flag used in MeasureItem, see comments there
    self.m_bItemHeightSet: "BOOL" = None

#///////////////////////////////////////////////////////////////////////////

#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ will insert additional declarations immediately before the previous line.

# #endif // !defined(AFX_CHECKCOMBOBOX_H__66750D93_95DB_11D3_9325_444553540000__INCLUDED_)
