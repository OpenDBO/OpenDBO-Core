# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/HTTPTransparent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/HTTPTransparent.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from explorer_information import *  # noqa: F403 (it is fine)

class CHTTPTransparent(CExplorer_information):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):

        self.m_hBitMap: "HBITMAP" = None
    # public:  (we are all consenting adults here)
    def OnCtlColor(self, pDC, pWnd, nCtlColor) -> "afx_msg HBRUSH": ...
    # public:  (we are all consenting adults here)
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
