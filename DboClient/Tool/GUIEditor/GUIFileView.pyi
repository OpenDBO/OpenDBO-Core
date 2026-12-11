# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/GUIFileView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/GUIFileView.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from DirTreeCtrlMSC import *  # noqa: F403 (it is fine)

ID_TREECTRL = 10002

# CGUIFileView 뷰입니다.

class CGUIFileView(CView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    self.m_DirTree: "CDirTreeCtrlMSC" = None

    # public:  (we are all consenting adults here)
    def OnDraw(self, pDC) -> None: ...  # 이 뷰를 그리기 위해 재정의되었습니다.
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif
    def GetTreeCtrl(self) -> "CDirTreeCtrlMSC":
        return &m_DirTree

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def Create(self, lpszClassName, lpszWindowName, dwStyle, rect, pParentWnd, nID, pContext=None) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

g_pFileView: "CGUIFileView" = None
