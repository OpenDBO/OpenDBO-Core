# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FogPropDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/FogPropDlg.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from colourpicker import *  # noqa: F403 (it is fine)

# CFogPropDlg dialog

class CFogPropDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # standard constructor
    def __del__(self): ...

    # Dialog Data
    class AnonymousEnum4814(IntEnum):
        IDD = IDD_ATTR_FOG

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_clrDiffuser: "COLORREF" = None
    # public:  (we are all consenting adults here)
    self.m_AttrFogClrPicker: "CColourPicker" = None
    # public:  (we are all consenting adults here)
    self.m_AttrFogClrR: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_AttrFogClrG: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_AttrFogClrB: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_AttrFogNear: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_AttrFogFar: "CString" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...


    # public:  (we are all consenting adults here)
    def ApplyData(self, FogColor, FogCamPlane, IsMultipleSelected=False) -> None: ...
    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnClose(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnDestroy(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def SetColor(self, r, g, b) -> None: ...
