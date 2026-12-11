# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLSkinBaseDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLSkinBaseDlg.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLSkinBaseDlg.h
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


from DLEventDef import *  # noqa: F403 (it is fine)
from BitmapDlg import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLSkinBaseDlg
#
#////////////////////////////////////////////////////////////////////////


class CDLSkinBaseDlg(CBitmapDlg):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def CreateDlg(self) -> "bool":
        return False

    def DLMessageProc(self, eMsg, pData) -> None: ...

    # protected:  (we are all consenting adults here)
    def UpdateDialog(self) -> None: ...

    # Button actions shared by every skin (one function each in the retail
    # binary, used by all skin message maps)
    def DoGameStart(self) -> None: ...
    def DoUserExit(self) -> None: ...
    def DoIntegrityCheck(self) -> None: ...
    def DoOption(self) -> None: ...
