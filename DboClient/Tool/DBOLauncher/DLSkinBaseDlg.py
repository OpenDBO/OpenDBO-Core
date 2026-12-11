# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLSkinBaseDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLSkinBaseDlg.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLSkinBaseDlg.cpp
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


from stdafx import *  # noqa: F403 (it is fine)
from DLSkinBaseDlg import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLSkinBaseDlg
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DLMessageProc(self, eMsg, pData) -> None:
    pass  # TODO(snake): port the rest of this

def UpdateDialog(self) -> None:
    bContinue = True
    msg: "MSG" = None

    while bContinue:
        if PeekMessage( msg, None, 0, 0, PM_REMOVE ) != 0:
            TranslateMessage( msg )
            DispatchMessage( msg )
        else:
            bContinue = False
