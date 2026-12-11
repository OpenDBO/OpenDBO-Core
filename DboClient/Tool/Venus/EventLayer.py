# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/EventLayer.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/EventLayer.cpp` (149 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# EventLayer.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)
from EventLayer import *  # noqa: F403 (it is fine)
from ..eventlayer import *  # noqa: F403 (it is fine)

from EventListDialog import *  # noqa: F403 (it is fine)
from AvatarPropertyDialog import *  # noqa: F403 (it is fine)
from EnemyPropertyDialog import *  # noqa: F403 (it is fine)

# CEventLayer

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        m_bInitialized = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_WM_SETFOCUS():
            def END_MESSAGE_MAP():


                # CEventLayer 그리기입니다.

                def OnDraw(self, pDC) -> None:
                    pDoc = GetDocument()
                    # TODO: 여기에 그리기 코드를 추가합니다.


# CEventLayer 진단입니다.

# #ifdef _DEBUG  (preprocessor? i barely know her)
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)
# #endif //_DEBUG


# CEventLayer 메시지 처리기입니다.

def OnInitialUpdate(self) -> None:
    CView.OnInitialUpdate()

    m_RollupControl.Create(WS_VISIBLE|WS_CHILD, CRect(0,1,190,400), self, IDD_ROLLUPPAGEID)

    m_RollupControl.InsertPage("Event List", IDD_EVENT_LIST, RUNTIME_CLASS(CEventListDialog))
    m_RollupControl.InsertPage("Enemy Property", IDD_ENEMY_PROPERTY, RUNTIME_CLASS(CEnemyPropertyDialog))
    m_RollupControl.InsertPage("Avatar Property", IDD_AVATAR_PROPERTY,RUNTIME_CLASS(CAvatarPropertyDialog))

    m_RollupControl.ExpandPage(EDIT_DIALOG_PLAYER_EVENT_LIST)
    m_RollupControl.ExpandPage(EDIT_DIALOG_AVATAR_PROPERTY)

    m_bInitialized = True

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)

    if m_bInitialized:
        m_RollupControl.MoveWindow(0, 0, cx, cy)

def OnSetFocus(self, pOldWnd) -> None:
    CView.OnSetFocus(pOldWnd)

    gSetEditLayer(EDIT_LAYER_EVENT)

def ResetProperties(self) -> None:
    ResetPropertiesEnemy()
    ResetPropertiesAvatar()

def ResetPropertiesEnemy(self) -> None:
    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_ENEMY_PROPERTY)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        pDialog.ResetProperties()

def ResetPropertiesAvatar(self) -> None:
    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_AVATAR_PROPERTY)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        pDialog.ResetProperties()

def ResetTreeItemName(self, strName) -> None:
    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_PLAYER_EVENT_LIST)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        pDialog.ResetTreeItemName(strName)

def ResetAnimationTime(self, fCurrentTime, nMaxTime) -> None:
    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_AVATAR_PROPERTY)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        pDialog.ResetAnimationTime(fCurrentTime, nMaxTime)


def BuildData(self) -> None:
    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_AVATAR_PROPERTY)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        pDialog.BuildData()
