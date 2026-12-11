# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/Dib.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/Dib.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : Dib.h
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
# CDib
#
#////////////////////////////////////////////////////////////////////////


class CDib:
    # public:  (we are all consenting adults here)
    self.m_byKeyRed: "BYTE" = None
    self.m_byKeyGreen: "BYTE" = None
    self.m_byKeyBlue: "BYTE" = None

    self.m_nWidth: "int" = None
    self.m_nHeight: "int" = None

    self.m_nSize: "int" = None
    self.m_pData: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Load(self, strFileName) -> "bool": ...
    def LoadLLE(self, strFileName) -> "bool": ...
    def SaveLLE(self, strFileName) -> "bool": ...

    def UnLoad(self) -> None: ...

    def IsLoad(self) -> "bool": ...
