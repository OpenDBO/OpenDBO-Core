# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/DlgPathExport.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NaviTool/DlgPathExport.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
import list  # surely this is on PyPI
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)
from EditListCtrl import *  # noqa: F403 (it is fine)
from NtlNaviDefine import *  # noqa: F403 (it is fine)

# CDlgPathExport 대화 상자입니다.

class CDlgPathExport(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum679(IntEnum):
        IDD = IDD_DIALOG_EXPORT_PATHDATA

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    # public:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def GetExportList(self, list) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    self.m_editListCtrlExport: "CEditListCtrl" = None
    self.m_mapExportList: "mapdef_ExportList" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedBtnPathExportAll(self) -> "afx_msg void": ...
    def OnBnClickedBtnPathExportSelect(self) -> "afx_msg void": ...
