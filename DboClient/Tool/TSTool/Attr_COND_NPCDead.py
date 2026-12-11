# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_COND_NPCDead.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Attr_COND_NPCDead.cpp` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Attr_COND_NPCDead.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from Attr_COND_NPCDead import *  # noqa: F403 (it is fine)


# CAttr_COND_NPCDead 대화 상자입니다.

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CAttr_Page(CAttr_COND_NPCDead::IDD)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetPageData(self) -> "CString":
    UpdateData( True )

    strData: "CString" = None

    strData += PakingPageData( _T("idxlist"), m_strNPCList )

    return strData

def UnPakingPageData(self, strKey, strValue) -> None:
    if _T("idxlist") == strKey:
        m_strNPCList = strValue

def DoDataExchange(self, pDX) -> None:
    CAttr_Page.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_TS_COND_ATTR_NPC_DEAD_NPCLIST_EDITOR, m_strNPCList)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CAttr_COND_NPCDead 메시지 처리기입니다.
