# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/SpawnPopupDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/SpawnPopupDlg.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CSpawnPopupDlg 대화 상자입니다.

class CSpawnPopupDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum8195(IntEnum):
        IDD = IDD_SPAWN_POPUP

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    # public:  (we are all consenting adults here)
    self.m_strFieldNumber: "CString" = None
    self.m_strIndex: "CString" = None
    self.m_strNestCount: "CString" = None
    self.m_strCoolTime: "CString" = None
    self.m_strWanderRange: "CString" = None
    self.m_strMoveRange: "CString" = None
    self.m_strDelayTime: "CString" = None
    self.m_strPathIndex: "CString" = None
    self.m_strSpawnGroupIdx: "CString" = None
    self.m_strPlayScriptIdx: "CString" = None
    self.m_strPlayScriptSceneIdx: "CString" = None
    self.m_strAIScriptIdx: "CString" = None
    self.m_strAIScriptSceneIdx: "CString" = None
    self.m_cbMoveType: "CComboBox" = None
    def OnBnClickedOk(self) -> "afx_msg void": ...
