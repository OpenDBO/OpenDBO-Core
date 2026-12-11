# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CInstancePropertyDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CInstancePropertyDialog.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


CEntityPropertyTree = object  # forward declaration (python: "what is a forward declaration")

# CInstancePropertyDialog 대화 상자입니다.

class CInstancePropertyDialog(CDialog):
    def DECLARE_DYNAMIC(self, arg1):

        self.m_pPropertyTree: "CEntityPropertyTree" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...


    def SetEntity(self, pEntity) -> "BOOL": ...
    def UpdateEntity(self, pEntity) -> "BOOL": ...
    def GetPropertyTree(self) -> "CEntityPropertyTree":
        return m_pPropertyTree
    #{{AFX_DATA(CDlgDlg)
    class AnonymousEnum5757(IntEnum):
        IDD = IDD_INSTANCE_PROPERTY_FORMVIEW
    #}}AFX_DATA

    #{{AFX_MSG(CDlgDlg)
    def OnInitDialog(self) -> "BOOL": ...
    #}}AFX_MSG

    # protected:  (we are all consenting adults here)

    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    #{{AFX_MSG(CDlgDlg)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnItemChanged(self, pNotifyStruct, plResult) -> "afx_msg void": ...

    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
