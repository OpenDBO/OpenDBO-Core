# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteSpawnPath.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteSpawnPath.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from afxcmn import *  # noqa: F403 (it is fine)
from PathHandler import *  # noqa: F403 (it is fine)


# CPaletteSpawnPath 대화 상자입니다.

class CPaletteSpawnPath(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum2987(IntEnum):
        IDD = IDD_SPAWN_PATH

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def OnBnClickedSave(self) -> "afx_msg void": ...
    def OnBnClickedLoad(self) -> "afx_msg void": ...
    def OnBnClickedExport(self) -> "afx_msg void": ...
    def OnBnClickedPortal(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    self.m_StrPathIndex: "CString" = None
    self.m_StrPathRadius: "CString" = None
    self.m_StrPathMemo: "CString" = None
    self.m_LcPathList: "CListCtrl" = None
    self.m_LcPointList: "CListCtrl" = None

    # public:  (we are all consenting adults here)
    def GetCurUID(self) -> "RwInt32":
        UpdateData(True)
        return RwInt32(atoi(m_StrPathIndex.GetBuffer(0)))
    def GetCurRadius(self) -> "RwReal":
        UpdateData(True)
        return RwReal(atof(m_StrPathRadius.GetBuffer(0)))
    def GetMemo(self) -> "RwChar":
        UpdateData(True)
        return RwChar(m_StrPathMemo.GetBuffer(0))
    def GetCurPathListIndex(self) -> "RwInt32": ...
    def CreatePathList(self, _PathHandler, SelIdx) -> None: ...
    def CreatePathPoint(self, _pPathList, SelIdx) -> None: ...
    def SelectPathList(self, iIndex) -> None: ...
    def RefreshPathList(self) -> "VOID": ...
    def RefreshPathPoint(self) -> "VOID": ...
    def ClearEditBox(self) -> "VOID": ...
    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnLvnItemchangedPathlist(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLvnItemchangedPathpointlist(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLvnColumnclickPathlist(self, pNMHDR, pResult) -> "afx_msg void": ...
