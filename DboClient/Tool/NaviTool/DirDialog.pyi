# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/DirDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NaviTool/DirDialog.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(DIRDIALOG_INCLUDED_)  (preprocessor? i barely know her)
DIRDIALOG_INCLUDED_ = True

# #if _MSC_VER >= 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER >= 1000
# DirDialog.h - header for CDirDialog class

# CDlgWnd - intercepts messages from child controls
class CDlgWnd(CWnd):
    # public:  (we are all consenting adults here)
    def CheckDir(self, ss) -> None: ...  # Display directory contents

    # protected:  (we are all consenting adults here)
    def OnOpen(self) -> "afx_msg void": ...  # Open button clicked

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    # CDirEdit - edit control class
    class CDirEdit(CEdit):
        # protected:  (we are all consenting adults here)
        def OnChar(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
        def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
        def OnGetDlgCode(self) -> "afx_msg UINT": ...

        def DECLARE_MESSAGE_MAP(self):
            pass  # TODO(snake): port the rest of this

    # CDirDialog - directory selection dialog
    class CDirDialog(CFileDialog):
        # public:  (we are all consenting adults here)
        def __init__(self, initial=None, filter=None, pParentWnd=None): ...

        def GetPath(self) -> "CString":
            return m_strPath

        # Overriden members of CFileDialog
        def OnInitDone(self) -> None: ...
        def OnFolderChange(self) -> None: ...

        # Disallow selection of files (since we're only selecting directories)
        def OnFileNameOK(self) -> "BOOL":
            return True

        # private:  (we are all consenting adults here)
        self.m_strPath: "CString" = None  # Current directory
        self.m_strFilter: "CString" = None  # The current file filters string (used for string storage
        # for internal use of File Open dialog)

        self.m_DlgWnd: "CDlgWnd" = None  # Subclassed dialog window (parent of CDirDialog window)
        self.m_Edit: "CDirEdit" = None  # Edit control where you can type in a dir. name
        self.m_Open: "CButton" = None  # "Open" button (replaces OK button)

# #endif // DIRDIALOG_INCLUDED_
