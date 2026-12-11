# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/AssetObjectView.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/AssetObjectView.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AssetObjectView.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from WorldEditor import *  # noqa: F403 (it is fine)
from AssetObjectView import *  # noqa: F403 (it is fine)
from ..assetobjectview import *  # noqa: F403 (it is fine)


# CAssetObjectView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def END_MESSAGE_MAP():


            # CAssetObjectView 그리기입니다.

            def OnDraw(self, pDC) -> None:
                pass  # TODO(snake): port the rest of this
                #	CDocument* pDoc = GetDocument();
                # TODO: 여기에 그리기 코드를 추가합니다.


# CAssetObjectView 진단입니다.

# #ifdef _DEBUG  (preprocessor? i barely know her)
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)
# #endif //_DEBUG


# CAssetObjectView 메시지 처리기입니다.

def OnInitialUpdate(self) -> None:
    CView.OnInitialUpdate()

    m_ObjDlg.Create(IDD_ASSET_OBJECT, self)
    m_ObjDlg.ShowWindow(SW_SHOW)

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)

    if m_ObjDlg.GetSafeHwnd():
        m_ObjDlg.MoveWindow(0, 0, cx, cy)
