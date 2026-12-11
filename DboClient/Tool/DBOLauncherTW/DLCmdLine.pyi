# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLCmdLine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLCmdLine.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLCmdLine.h
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주)NTL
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


#////////////////////////////////////////////////////////////////////////
#
# CDLCmdLine
#
#////////////////////////////////////////////////////////////////////////


class CDLCmdLine:
    # public:  (we are all consenting adults here)
    class eDL_CMD_TYPE(IntEnum):
        # Launcher command
        eDL_CMD_TYPE_NORMAL = auto()
        eDL_CMD_TYPE_LAUNCHER_PATCH = auto()

        # Service command
        eDL_CMD_TYPE_SERVICE = auto()

        # Invalid command
        eDL_CMD_TYPE_INVALID = auto()

    @dataclass  # was a struct
    class sCMD_FILED_DATA:
        self.eCmdType: "eDL_CMD_TYPE" = None
        self.strCmd: "CString" = None

    vecdef_CMD_FIELD_DATA_LIST = list

    # protected:  (we are all consenting adults here)
    self.m_strCmdLine: "CString" = None
    self.m_defFieldDataList: "vecdef_CMD_FIELD_DATA_LIST" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def LoadCmdLine(self, strCmdLine) -> "bool": ...
    def UnloadCmdLine(self) -> None: ...

    def GetCmdTypeCnt(self, eCmdType) -> "int": ...

    def GetServiceCmd(self) -> "CString": ...

    def GetPublisherID(self) -> "int": ...

    # protected:  (we are all consenting adults here)
    def ParseCmdLine(self) -> "bool": ...


g_clDLCmdLine: "CDLCmdLine" = None
