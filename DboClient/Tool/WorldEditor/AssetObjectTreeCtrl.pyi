# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/AssetObjectTreeCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/AssetObjectTreeCtrl.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# CAssetObjectTreeCtrl

class CAssetObjectTreeCtrl(CTreeCtrl):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def AddTreeItem(self, hParent, strName, pData, hInsertAfter=TVI_LAST) -> "HTREEITEM": ...

    # protected:  (we are all consenting adults here)

    def DECLARE_MESSAGE_MAP(self):

        def AddPropertyGroup(self, pGroupName, eType) -> None: ...

    # public:  (we are all consenting adults here)

    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnAssetData(self, wParam, lParam) -> "afx_msg LRESULT": ...
    def OnNMClick(self, pNMHDR, pResult) -> "afx_msg void": ...
