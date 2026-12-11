# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/TextureListCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/TextureListCtrl.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CTextureListCtrl

from rwcore import *  # noqa: F403 (it is fine)

class CTextureListCtrl(CListCtrl):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this


        # public:  (we are all consenting adults here)
    class THUMBNAIL_SIZE(IntEnum):
        THUMBNAIL_WIDTH = 70
        THUMBNAIL_HEIGHT = 60
    self.m_ImageList: "CImageList" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def OnInitControl(self) -> None: ...

    def BuildTextureList(self) -> None: ...

    def InsertTexture(self, strFileName, strPathName) -> None: ...
    def InsertTextureImage(self, index, strPathName) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    #	afx_msg void OnContextMenu(CWnd* /*pWnd*/, CPoint /*point*/);
    #	afx_msg void OnInsertTexture();
    #	afx_msg void OnDeleteTexture();
    def OnLvnItemchanged(self, pNMHDR, pResult) -> "afx_msg void": ...
