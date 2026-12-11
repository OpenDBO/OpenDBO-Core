# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/EffectEditLayer.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/EffectEditLayer.cpp` (165 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# EffectEditLayer.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)
from EffectEditLayer import *  # noqa: F403 (it is fine)

from ..venusvisualmanager import *  # noqa: F403 (it is fine)

from EffectListDialog import *  # noqa: F403 (it is fine)
from ActionListDialog import *  # noqa: F403 (it is fine)
from EffectPropertyDialog import *  # noqa: F403 (it is fine)
from ..effecteditlayer import *  # noqa: F403 (it is fine)


# CEffectEditLayer

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        m_bInitialized = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_WM_SETFOCUS():
            def END_MESSAGE_MAP():


                # CEffectEditLayer 그리기입니다.

                def OnDraw(self, pDC) -> None:
                    pDoc = GetDocument()
                    # TODO: 여기에 그리기 코드를 추가합니다.


# CEffectEditLayer 진단입니다.

# #ifdef _DEBUG  (preprocessor? i barely know her)
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)
# #endif //_DEBUG


# CEffectEditLayer 메시지 처리기입니다.

def OnInitialUpdate(self) -> None:
    CView.OnInitialUpdate()

    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    m_RollupControl.Create( WS_VISIBLE|WS_CHILD, CRect(0,1,190,400), self, IDD_ROLLUPPAGEID)

    m_RollupControl.InsertPage("Effect List", IDD_EFFECT_LIST, RUNTIME_CLASS(CEffectListDialog))
    m_RollupControl.InsertPage("Action List", IDD_ACTION_LIST, RUNTIME_CLASS(CActionListDialog))
    m_RollupControl.InsertPage("Effect Property", IDD_EFFECT_PROPERTY, RUNTIME_CLASS(CEffectPropertyDialog))

    m_RollupControl.ExpandAllPages()

    m_RollupControl.EnablePage(EDIT_DIALOG_ACTION_LIST, False)
    m_RollupControl.ExpandPage(EDIT_DIALOG_ACTION_LIST, False)

    m_bInitialized = True

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if m_bInitialized:
        m_RollupControl.MoveWindow(0, 0, cx, cy)


def OnSetFocus(self, pOldWnd) -> None:
    CView.OnSetFocus(pOldWnd)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    gSetEditLayer(EDIT_LAYER_EFFECT_EDIT)

def ResetTreeItemName(self, strName) -> None:
    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_EFFECT_LIST)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        pDialog.ResetTreeItemName(strName)

def ResetProperties(self) -> None:
    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_ACTION_LIST)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        pDialog.ResetResourceSystem()
    m_RollupControl.EnablePage(EDIT_DIALOG_ACTION_LIST, CVenusVisualManager.GetInstance().m_pResourceSystem != None)
    m_RollupControl.ExpandPage(EDIT_DIALOG_ACTION_LIST, CVenusVisualManager.GetInstance().m_pResourceSystem != None)

    ResetPropertiesOnly()

def ResetPropertiesOnly(self) -> None:
    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_PROPERTY)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        pDialog.ResetProperties()

#------------------------------------------------------------------
#	FuncName	: RebuildResourceEffect
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def RebuildResourceEffect(self) -> None:
    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_EFFECT_LIST)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        pDialog.RebuildResourceEffect()

    CVenusVisualManager.GetInstance().SetSelectResourceData(None, None, 0)
    ResetProperties()

def SaveXMLTree(self, szFileName) -> "RwBool":
    pginfo = m_RollupControl.GetPageInfo(EDIT_DIALOG_EFFECT_LIST)
    if pginfo and pginfo.pwndTemplate:
        pDialog = pginfo.pwndTemplate
        return pDialog.SaveXMLTree(szFileName)

    return False
