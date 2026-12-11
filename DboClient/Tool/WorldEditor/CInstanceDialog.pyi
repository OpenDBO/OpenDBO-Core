# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CInstanceDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CInstanceDialog.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Resource import *  # noqa: F403 (it is fine)
from CInstanceTreeCtrl import *  # noqa: F403 (it is fine)


# CAssetObjectDlg 대화 상자입니다.

class CInstanceDialog(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_TreeCtrl: "CInstanceTreeCtrl" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pParent=None): ...
    def __del__(self): ...

    def GetTreeCtrl(self) -> "CInstanceTreeCtrl":
        return CInstanceTreeCtrl(m_TreeCtrl)

    class AnonymousEnum6392(IntEnum):
        IDD = IDD_INSTANCEDLG

    # protected:  (we are all consenting adults here)

    def DoDataExchange(self, pDX) -> None: ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

    def GetItem(self, pEntity) -> "HTREEITEM":
        return m_TreeCtrl.GetItem( pEntity )
    def SelectEntityItem(self, pEntity) -> "RwBool":
        return m_TreeCtrl.SelectEntityItem( pEntity )
    def UnselectEntityItem(self, pEntity) -> "RwBool":
        return m_TreeCtrl.UnselectEntityItem( pEntity )
