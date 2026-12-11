# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/SkillPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/SkillPane.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CSkillPane

class CSkillPane(CWnd):
    class CSkillTree(CTreeCtrl):
        def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
        # public:  (we are all consenting adults here)
        def DECLARE_MESSAGE_MAP(self):
            pass  # TODO(snake): port the rest of this
            # public:  (we are all consenting adults here)
        def OnTvnSelchanged(self, pNMHDR, pResult) -> "afx_msg void": ...
        # public:  (we are all consenting adults here)
        def OnDestroy(self) -> "afx_msg void": ...

    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    class AnonymousEnum647(IntEnum):
        SKILL_TREE_FOLDER = auto()
        SKILL_TREE_DATA = auto()

    @dataclass  # was a struct
    class _SSkillTreeData:
        self.byType: "BYTE" = None
        self.pData: "void" = None

    list m_listTreeData

    self.m_wndToolBar: "CMFCToolBar" = None
    self.m_ilTreeIcons: "CImageList" = None
    self.m_wndTreeCtrl: "CSkillTree" = None

    self.m_hHTBItem: "HTREEITEM" = None

    def InitSkill(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def Create(self, lpszClassName, lpszWindowName, dwStyle, rect, pParentWnd, nID, pContext=None) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnDestroy(self) -> "afx_msg void": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

    def OnSkillUse(self) -> "afx_msg void": ...
    def OnUpdateSkillUse(self, pCmdUI) -> "afx_msg void": ...
