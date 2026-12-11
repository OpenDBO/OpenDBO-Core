# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MPPLogView.py

Python module, lovingly hand-ported from `DboClient/Tool/MrPoPo/MPPLogView.cpp` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MPPLogView.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from MrPoPo import *  # noqa: F403 (it is fine)
from MPPLogView import *  # noqa: F403 (it is fine)


# CMPPLogView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    CMPPLogView* CMPPLogView.m_pInstance = None

def __init__(self):
    m_pInstance = self

def __del__(self):
    if m_pInstance == self:
        m_pInstance = None

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():

        def PreCreateWindow(self, cs) -> "BOOL":
            if not CEditView.PreCreateWindow(cs):
                return False

            cs.style |= ES_READONLY
            return True

def AddLog(self, strLog) -> None:
    strText = strLog
    strText += L"\r\n"

    # append at the end, the edit control scrolls to it
    edit = GetEditCtrl()
    nLength = edit.GetWindowTextLength()
    edit.SetSel(nLength, nLength)
    edit.ReplaceSel(strText)


# CMPPLogView 진단입니다.

# #ifdef _DEBUG  (preprocessor? i barely know her)
def AssertValid(self) -> None:
    CEditView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CEditView.Dump(dc)
# #endif
# #endif //_DEBUG


# CMPPLogView 메시지 처리기입니다.
