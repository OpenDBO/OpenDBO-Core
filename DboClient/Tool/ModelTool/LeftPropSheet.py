# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/LeftPropSheet.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/LeftPropSheet.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# LeftPropSheet.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)
from LeftPropSheet import *  # noqa: F403 (it is fine)


# CLeftPropSheet

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CPropertySheet()

def __init__(self, nIDCaption, pParentWnd, iSelectPage):
    super().__init__()  # was a C++ initializer list: CPropertySheet(nIDCaption, pParentWnd, iSelectPage)


def __init__(self, pszCaption, pParentWnd, iSelectPage):
    super().__init__()  # was a C++ initializer list: CPropertySheet(pszCaption, pParentWnd, iSelectPage)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():
        pass  # TODO(snake): port the rest of this


        # CLeftPropSheet message handlers
