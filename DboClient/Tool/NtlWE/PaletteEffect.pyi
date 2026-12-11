# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteEffect.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteEffect.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CPaletteEffect dialog

class CPaletteEffect(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # standard constructor
    def __del__(self): ...

    # Dialog Data
    class AnonymousEnum155(IntEnum):
        IDD = IDD_EFFECT

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...
    def CreateLeafNode(self, pName) -> None: ...
    def UpdatePropertyData(self, pPLEntity) -> None: ...

    def OnTvnSelchangedEffectTree(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnHScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    self.m_EffectTreeCtrl: "CTreeCtrl" = None
    self.m_hRoot: "HTREEITEM" = None
    self.m_hRootWorld: "HTREEITEM" = None

    # public:  (we are all consenting adults here)
    self.m_strScale: "CString" = None
    self.m_strRotateTab: "CString" = None
    self.m_strTranslateTab: "CString" = None
    self.m_SliderVisibleDist: "CSliderCtrl" = None
    self.m_strVisibleDist: "CString" = None
