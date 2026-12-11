# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/InPlaceEditPropItemString.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/InPlaceEditPropItemString.cpp` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# InPlaceEditPropItemString.cpp : implementation file
#
#///////////////////////////////////////////////////////////////////////////
#
# Copyright � 1999, Stefan Belopotocan, http://welcome.to/StefanBelopotocan
#
#///////////////////////////////////////////////////////////////////////////

from stdafx import *  # noqa: F403 (it is fine)
from InPlaceEditPropItemString import *  # noqa: F403 (it is fine)

from UserMessageID import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CInPlaceEditPropItemString

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def MoveControl(self, rect) -> None:
        rect.DeflateRect(0, 1)
        MoveWindow(rect, False)

def ProcessData(self) -> None:
    GetOwner().SendMessage(WM_USER_SET_DATA)

def CreateInPlaceEditPropItemString(self, strInitText, pWndParent, rect, exDwStyle) -> "CWnd":
    pEdit = CInPlaceEditPropItemString(strInitText)
    rect.DeflateRect(0, 1)
    pEdit.Create(WS_CHILD|WS_VISIBLE|ES_AUTOHSCROLL|ES_LEFT|exDwStyle, rect, pWndParent, 1)
    #pEdit->CreateEx(WS_EX_TRANSPARENT, _T("EDIT"), NULL, WS_CHILD|WS_VISIBLE|ES_AUTOHSCROLL|ES_LEFT|exDwStyle, rect, pWndParent, 1);

    return pEdit
