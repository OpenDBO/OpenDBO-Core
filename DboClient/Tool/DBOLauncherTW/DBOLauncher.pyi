# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DBOLauncher.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DBOLauncher.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DBOLauncher.h
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주) NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
*
*****************************************************************************/


# pragma once: Python only imports a module once, so this is now a feature


# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error "include 'stdafx.h' before including this file for PCH"
# #endif


from resource.h__.._main_symbols import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDBOLauncherApp
#
#////////////////////////////////////////////////////////////////////////


class CDBOLauncherApp(CWinApp):
    # protected:  (we are all consenting adults here)
    self.m_nExitCode: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # public:  (we are all consenting adults here)
    def GetExitCode(self) -> "int": ...
    def SetExitCode(self, nExitCode) -> None: ...

    # Overrides
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...
    def ExitInstance(self) -> "int": ...
    def Run(self) -> "int": ...

    # Implementation
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this


    theApp: "CDBOLauncherApp" = None
