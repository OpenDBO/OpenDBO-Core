# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_ProgQuest.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_ProgQuest.cpp` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_ProgQuest.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_ProgQuest import *  # noqa: F403 (it is fine)


# CAttr_COND_ProgQuest 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_ProgQuest::IDD)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("qid"), m_dwQuestID )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("qid") == strKey:
        m_dwQuestID = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_COND_ATTR_PROGQUEST_ID_EDITOR, m_dwQuestID)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_COND_ProgQuest 메시지 처리기입니다.
