# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/BBoxPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/BBoxPane.cpp` (176 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# BBoxPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from BBoxPane import *  # noqa: F403 (it is fine)

IDC_PROPERTY_ANIM_BBOX = 101

CBBoxPane* CBBoxPane.m_pInstance = None
# CBBoxPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CBBoxPane::IDD)
        m_pInstance = self

        m_pCharProperty = None
        m_pCharacter = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_REGISTERED_MESSAGE(arg0, arg1):
        def END_MESSAGE_MAP():


            # CBBoxPane diagnostics

            # #ifdef _DEBUG  (preprocessor? i barely know her)
            def AssertValid(self) -> None:
                CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CBBoxPane message handlers

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    rc: "CRect" = None
    GetDlgItem(IDC_STATIC).GetWindowRect(rc)
    ScreenToClient(rc)

    if m_property.Create(rc, self, IDC_PROPERTY_ANIM_BBOX):

        m_pCatAnimBBox = m_property.AddCategory("Animation BBox")

        m_pItemWidth = m_pCatAnimBBox.AddChildItem(CCustomItemSpin("Width"))
        m_pItemHeight = m_pCatAnimBBox.AddChildItem(CCustomItemSpin("Height"))
        m_pItemDepth = m_pCatAnimBBox.AddChildItem(CCustomItemSpin("Depth"))

        m_pItemWidth.SetID(ID_BBOX_WIDHT)
        m_pItemHeight.SetID(ID_BBOX_HEIGHT)
        m_pItemDepth.SetID(ID_BBOX_DEPTH)

        m_pCatAnimBBox.Expand()

    SetResize(IDC_PROPERTY_ANIM_BBOX, SZ_TOP_LEFT, SZ_BOTTOM_RIGHT)
    SetModel(None)

def SetModel(self, pCharacter) -> None:
    if not pCharacter:
        m_pCatAnimBBox.SetHidden(True)
        m_pCharacter = None
        m_pCharProperty = None
    else:
        m_pCatAnimBBox.SetHidden(False)
        m_pCharacter = pCharacter
        m_pCharProperty = pCharacter.GetProperty()

        fWidth = 0.0
        fHeight = 0.0
        fDepth = 0.0

        pBBoxAnim = m_pCharProperty.GetAnimBBox()
        if pBBoxAnim.sup.x > 0.0:
            fWidth = pBBoxAnim.sup.x - pBBoxAnim.inf.x
            fHeight = pBBoxAnim.sup.y - pBBoxAnim.inf.y
            fDepth = pBBoxAnim.sup.z - pBBoxAnim.inf.z
        else:
            # 만약에 Anim BBox 데이터가 없으면 디폴트 BBox를 생성한다.
            bBoxAnim = m_pCharacter.CreateDefaultAnimBBox()
            fWidth = bBoxAnim.sup.x - bBoxAnim.inf.x
            fHeight = bBoxAnim.sup.y - bBoxAnim.inf.y
            fDepth = bBoxAnim.sup.z - bBoxAnim.inf.z

        m_pItemWidth.SetNumber((fWidth * 10.0 + 0.5))
        m_pItemHeight.SetNumber((fHeight * 10.0 + 0.5))
        m_pItemDepth.SetNumber((fDepth * 10.0 + 0.5))

def OnGridNotify(self, wParam, lParam) -> "LRESULT":
    # AFX_WM_PROPERTY_CHANGED: a value was changed in the grid
    pItem = DYNAMIC_DOWNCAST(CPropertyGridItem, lParam)
    if pItem:
        if not m_pCharProperty:
            return 0

        match pItem.GetID():
            case ID_BBOX_WIDHT:
                OnChangeWidth()
            break
            case ID_BBOX_HEIGHT:
                OnChangeHeight()
            break
            case ID_BBOX_DEPTH:
                OnChangeDepth()
            break

    return 0

def OnChangeWidth(self) -> None:
    # NOTE: 나누기 10을 해서 넣는다.
    fBBoxWidth = m_pItemWidth.GetNumber() / 10.0
    pBBoxAnim = m_pCharProperty.GetAnimBBox()
    pBBoxAnim.sup.x = fBBoxWidth / 2.0
    pBBoxAnim.inf.x = -(fBBoxWidth / 2.0)

def OnChangeHeight(self) -> None:
    # Height는 위로만 커진다.
    fBBoxHeight = m_pItemHeight.GetNumber() / 10.0
    pBBoxAnim = m_pCharProperty.GetAnimBBox()
    pBBoxAnim.sup.y = fBBoxHeight
    pBBoxAnim.inf.y = 0.0

def OnChangeDepth(self) -> None:
    fBBoxDepth = m_pItemDepth.GetNumber() / 10.0
    pBBoxAnim = m_pCharProperty.GetAnimBBox()
    pBBoxAnim.sup.z = fBBoxDepth / 2.0
    pBBoxAnim.inf.z = -(fBBoxDepth / 2.0)
