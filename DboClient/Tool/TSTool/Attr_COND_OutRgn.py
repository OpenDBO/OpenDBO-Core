# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_OutRgn.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_OutRgn.cpp` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_OutRgn.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_OutRgn import *  # noqa: F403 (it is fine)


# CAttr_COND_OutRgn 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_OutRgn::IDD)
        def m_dwWorldTblIdx(xffffffff) -> ",":
            def m_fX(f) -> ",":
                def m_fZ(f) -> ",":
                    def m_fRadius(f) -> ",":
                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("widx"), m_dwWorldTblIdx )
    strData += PakingPageData( _T("fx"), m_fX )
    strData += PakingPageData( _T("fz"), m_fZ )
    strData += PakingPageData( _T("fr"), m_fRadius )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("widx") == strKey:
        m_dwWorldTblIdx = atoi( strValue.GetBuffer() )
    if _T("fx") == strKey:
        m_fX = atoi( strValue.GetBuffer() )
    if _T("fz") == strKey:
        m_fZ = atoi( strValue.GetBuffer() )
    if _T("fr") == strKey:
        m_fRadius = atoi( strValue.GetBuffer() )

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_COND_OUTRGN_ATTR_WORLDTBLIDX_EDITOR, m_dwWorldTblIdx)
    DDX_Text(pDX, IDC_TS_COND_OUTRGN_ATTR_FX_EDITOR, m_fX)
    DDX_Text(pDX, IDC_TS_COND_OUTRGN_ATTR_FZ_EDITOR, m_fZ)
    DDX_Text(pDX, IDC_TS_COND_OUTRGN_ATTR_RADIUS_EDITOR, m_fRadius)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_COND_OutRgn 메시지 처리기입니다.
