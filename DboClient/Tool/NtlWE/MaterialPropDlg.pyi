# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/MaterialPropDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/MaterialPropDlg.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlWorldPropMaterialController import *  # noqa: F403 (it is fine)

# MaterialPropDlg 대화 상자입니다.

class CMaterialPropDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)  # user
    class eWORK(IntEnum):
        eWORK_UPDATE_ALL = auto()
        eWORK_DELETE_ALL = auto()
        eWORK_UPDATE = auto()
        eWORK_DELETE = auto()
        eWORK_EXPORT = auto()

    self.m_pNtlWorldPropMaterialController: "CNtlWorldPropMaterialController" = None

    # private:  (we are all consenting adults here)
    def WorkProc(self, eWork) -> None: ...

    # public:  (we are all consenting adults here)  # sys
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum763(IntEnum):
        IDD = IDD_MATERIAL_PROP

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnBnClickedExport(self) -> "afx_msg void": ...
    def OnBnClickedDelete(self) -> "afx_msg void": ...
    def OnBnClickedAllDelete(self) -> "afx_msg void": ...
    def OnBnClickedAllUpdate(self) -> "afx_msg void": ...
