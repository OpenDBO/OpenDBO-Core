# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CInstanceView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CInstanceView.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from CInstanceDialog import *  # noqa: F403 (it is fine)
from CInstancePropertyDialog import *  # noqa: F403 (it is fine)

# CAssetObjectView 뷰입니다.

class CInstanceView(CView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    self.m_InstanceDialog: "CInstanceDialog" = None
    self.m_PropertyDialog: "CInstancePropertyDialog" = None

    # public:  (we are all consenting adults here)
    def OnDraw(self, pDC) -> None: ...  # 이 뷰를 그리기 위해 재정의되었습니다.

    def GetInstanceDialog(self) -> "CInstanceDialog":
        return CInstanceDialog(m_InstanceDialog)
    def GetPropertyDialog(self) -> "CInstancePropertyDialog":
        return CInstancePropertyDialog(m_PropertyDialog)

    def SetEntity(self, pEntity) -> "BOOL": ...
    def UpdateEntity(self, pEntity) -> "BOOL": ...

    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

    def GetInstance(self) -> "CInstanceView":
        return m_pInstance

    def GetItem(self, pEntity) -> "HTREEITEM":
        return m_InstanceDialog.GetItem( pEntity )
    def SelectEntityItem(self, pEntity) -> "RwBool":
        return m_InstanceDialog.SelectEntityItem( pEntity )
    def UnselectEntityItem(self, pEntity) -> "RwBool":
        return m_InstanceDialog.UnselectEntityItem( pEntity )

    # protected:  (we are all consenting adults here)

    self.m_pInstance: "CInstanceView" = None
