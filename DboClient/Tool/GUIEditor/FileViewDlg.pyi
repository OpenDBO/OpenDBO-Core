# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/FileViewDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/FileViewDlg.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from DirTreeCtrl import *  # noqa: F403 (it is fine)
from ExtFilter import *  # noqa: F403 (it is fine)

# FileViewDlg 대화 상자입니다.

class CFileViewDlg(CDialog):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum4427(IntEnum):
        IDD = IDD_FILEVIEWDLG

    # variables
    self.m_FileTree: "CDirTreeCtrl" = None
    self.m_ExtFilter: "CExtFilter" = None

    # protected:  (we are all consenting adults here)
    self.m_bInitialized: "BOOL" = None

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnTvnSelchangedTree1(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
