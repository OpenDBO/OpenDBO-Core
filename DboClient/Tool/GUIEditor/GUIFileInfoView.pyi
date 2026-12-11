# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/GUIFileInfoView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/GUIFileInfoView.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# CGUIFileInfoView form view
from resource import *  # noqa: F403 (it is fine)

class CGUIFileInfoView(CFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum9738(IntEnum):
        IDD = IDD_FILEINFOVIEW

    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    def SetRsrText(self, strFilename) -> None: ...
    def SetSrfText(self, strFilename) -> None: ...
    def SetFrmText(self, strFilename) -> None: ...
    def SetWorkDirText(self, strPath) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        def OnInitialUpdate(self) -> None: ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)

    self.m_strRsrFilename: "CString" = None
    self.m_strSrfFilename: "CString" = None
    self.m_strFrmFilename: "CString" = None
    self.m_strWorkDir: "CString" = None

g_pFileInfoView: "CGUIFileInfoView" = None
