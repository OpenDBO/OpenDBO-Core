# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/InPlaceEditImp.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/InPlaceEditImp.cpp` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# InPlaceEditImp.cpp : implementation file
#
#///////////////////////////////////////////////////////////////////////////
#
# Copyright � 1999, Stefan Belopotocan, http://welcome.to/StefanBelopotocan
#
#///////////////////////////////////////////////////////////////////////////

from stdafx import *  # noqa: F403 (it is fine)
from InPlaceEditImp import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CInPlaceEditImp

def SetText(self, strText) -> None:
    m_strInitText = strText

    SetWindowText(strText)
    SetSel(0, -1)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_ESCAPE:
                case VK_RETURN:
                    case VK_TAB:
                        .PeekMessage(pMsg, None, None, None, PM_REMOVE)
            GetParent().SetFocus()
            return True
            case _:
                pass  # TODO(snake): port the rest of this

    return CEdit.PreTranslateMessage(pMsg)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CInPlaceEditImp)
    def ON_WM_CREATE():
        def ON_WM_KILLFOCUS():
            def ON_WM_ERASEBKGND():
                #}}AFX_MSG_MAP
                def END_MESSAGE_MAP():

                    #///////////////////////////////////////////////////////////////////////////
                    # CInPlaceEditImp message handlers

                    def OnCreate(self, lpCreateStruct) -> "int":
                        if CEdit.OnCreate(lpCreateStruct) == -1:
                            return -1

                        pFont = GetParent().GetFont()
                        SetFont(pFont)

                        SetWindowText(m_strInitText)

                        return 0

def OnKillFocus(self, pNewWnd) -> None:
    CEdit.OnKillFocus(pNewWnd)

    ProcessData()

def OnEraseBkgnd(self, pDC) -> "BOOL":
    return True
