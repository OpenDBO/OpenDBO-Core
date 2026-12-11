# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_ObjItem.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_ObjItem.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_ObjItem.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_ObjItem import *  # noqa: F403 (it is fine)


# CAttr_COND_ObjItem 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_ObjItem::IDD)
        def m_tcQuestId(arg0) -> ",":
            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("tid"), m_tcQuestId )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("tid") == strKey:
        m_tcQuestId = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_COND_ATTR_PROGQST_TID_EDITOR, m_tcQuestId)
    DDV_MinMaxUInt(pDX, m_tcQuestId, 0, NTL_TS_T_ID_INVALID)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_COND_ObjItem 메시지 처리기입니다.
