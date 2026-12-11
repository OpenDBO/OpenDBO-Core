# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DTEditorDoc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/DTEditorDoc.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DTEditorDoc.h : interface of the CDTEditorDoc class
#


# pragma once: Python only imports a module once, so this is now a feature

MAX_DIR_PATH = 2048

CNtlDTContainer = object  # forward declaration (python: "what is a forward declaration")

def DTEditorExceptionHandler(pExceptionInfo) -> "VOID": ...


class CDTEditorDoc(CDocument):
    # protected:  (we are all consenting adults here)  # create from serialization only
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Attributes
        # public:  (we are all consenting adults here)

    self.m_szWorkDir = [None] * MAX_DIR_PATH  # was TCHAR[MAX_DIR_PATH]
    self.m_strWorkFull: "CString" = None
    self.m_strWorkFileName: "CString" = None
    self.m_strWorkFileTitle: "CString" = None
    self.m_strWorkPath: "CString" = None

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # public:  (we are all consenting adults here)
    def OnNewDocument(self) -> "BOOL": ...
    def Serialize(self, ar) -> None: ...

    def LoadPrj(self, strFileName) -> None: ...
    def SavePrj(self, strFileName) -> None: ...

    def ImportPrj(self, strFileName, pDTContainer) -> None: ...
    def OnImportFile(self) -> None: ...

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnFileNew(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnFileSave(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnFileSaveAs(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnFileOpen(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    #	afx_msg void OnEditCopy();
