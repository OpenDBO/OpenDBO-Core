# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/MeshLayer.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/MeshLayer.cpp` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MeshLayer.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)
from MeshLayer import *  # noqa: F403 (it is fine)
from ..meshlayer import *  # noqa: F403 (it is fine)

from MeshListDialog import *  # noqa: F403 (it is fine)
from AnimationListDialog import *  # noqa: F403 (it is fine)
from UvAniListDialog import *  # noqa: F403 (it is fine)

# CMeshLayer

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        m_bInitialized = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_WM_SETFOCUS():
            def END_MESSAGE_MAP():


                # CMeshLayer 그리기입니다.

                def OnDraw(self, pDC) -> None:
                    pDoc = GetDocument()
                    # TODO: 여기에 그리기 코드를 추가합니다.


# CMeshLayer 진단입니다.

# #ifdef _DEBUG  (preprocessor? i barely know her)
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)
# #endif //_DEBUG


# CMeshLayer 메시지 처리기입니다.

def OnInitialUpdate(self) -> None:
    CView.OnInitialUpdate()

    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    m_RollupControl.Create(WS_VISIBLE|WS_CHILD, CRect(0,1,190,400), self, IDD_ROLLUPPAGEID)

    m_RollupControl.InsertPage("Mesh List", IDD_MESH_LIST, RUNTIME_CLASS(CMeshListDialog))
    m_RollupControl.InsertPage("Animation List", IDD_ANIMATION_LIST, RUNTIME_CLASS(CAnimationListDialog))
    m_RollupControl.InsertPage("UV Animation List", IDD_UVANI_LIST, RUNTIME_CLASS(CUvAniListDialog))

    m_RollupControl.ExpandAllPages()

    m_bInitialized = True

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if m_bInitialized:
        m_RollupControl.MoveWindow(0, 0, cx, cy)

def OnSetFocus(self, pOldWnd) -> None:
    CView.OnSetFocus(pOldWnd)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    gSetEditLayer(EDIT_LAYER_MESH)

def InitializeList(self) -> None:
    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_MESH_LIST)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        pDialog.SerializeList()

    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_ANIMATION_LIST)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        pDialog.SerializeList()

    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_UV_ANIMATION_LIST)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        pDialog.SerializeList()
