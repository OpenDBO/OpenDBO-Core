# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PalettePerformanceSectorCull.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PalettePerformanceSectorCull.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from checkcombobox import *  # noqa: F403 (it is fine)
from NtlWorldFileMemAccessor import *  # noqa: F403 (it is fine)

# CPalettePerformanceSectorCull 대화 상자입니다.

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

class CPalettePerformanceSectorCull(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum8866(IntEnum):
        IDD = IDD_PERFORMANCE_SECTORCULL

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...
    def OnBnClickedSectorcull(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    self.m_SectorCull: "CButton" = None

    # public:  (we are all consenting adults here)
    def Refresh(self) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def OnBnClickedAnalyze(self) -> "afx_msg void": ...
    self.m_SSMCombo: "CCheckComboBox" = None
    self.m_SSMFieldCheck: "CButton" = None

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

class CPalettePerformanceSectorCull(CDialog, CNtlWorldFileMemAccessor):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum131(IntEnum):
        IDD = IDD_PERFORMANCE_SECTORCULL

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...
    def OnBnClickedSectorcull(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    self.m_SectorCull: "CButton" = None

    # public:  (we are all consenting adults here)
    def Refresh(self) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def OnBnClickedAnalyze(self) -> "afx_msg void": ...
    self.m_SSMCombo: "CCheckComboBox" = None
    self.m_SSMFieldCheck: "CButton" = None

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
