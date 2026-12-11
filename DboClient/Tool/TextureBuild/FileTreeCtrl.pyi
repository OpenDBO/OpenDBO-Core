# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBuild/FileTreeCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBuild/FileTreeCtrl.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import afxcmn  # surely this is on PyPI

class FTD_FLAG(IntEnum):
    FTD_FLAG_INVALID = 0x00000000

    FTD_FLAG_LV0 = 0x00000001
    FTD_FLAG_LV1 = 0x00000002
    FTD_FLAG_LV2 = 0x00000003
    FTD_FLAG_LV3 = 0x00000004
    FTD_FLAG_DIRECTROY = 0x0FFFFFF0


class CFileTreeCtrl(CTreeCtrl):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    # UserCtrl
    def Init(self) -> None: ...


    def InsertDirectory(self, pcPath, hParent=None) -> "HTREEITEM": ...

    def GetPathByItem(self, hItem) -> "CString": ...
    def GetItemByPath(self, strPath) -> "HTREEITEM": ...

    def SetItemLevel(self, hItem, uiLevel) -> None: ...
    def GetItemLevel(self, hItem) -> "int": ...
    def AllItems(self, hItem, void, pUserData) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_imgIcon: "CImageList" = None
