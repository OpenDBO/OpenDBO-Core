# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/MiniDump.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/MiniDump.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#========================================================================
# Minidump.h : This is a crash trapper - similar to a UNIX style core dump
#
# Part of the GameCode Application
#
# GameCode is the sample application that encapsulates much of the source code
# discussed in "Game Coding Complete" by Mike McShaffry, published by
# Paraglyph Press.
#
# If this source code has found it's way to you, and you think it has helped you
# in any way, do the author a favor and buy a new copy of the book - there are
# detailed explanations in it that compliment this code well. Buy a copy at Amazon.com
# by clicking here: http://www.amazon.com/exec/obidos/ASIN/1932111751/gamecodecompl-20/
#
# There's also a companion web site at http://www.mcshaffry.com/GameCode/portal.php
#
# (c) Copyright 2003 Michael L. McShaffry
#
# This work is licensed under the Creative Commons Attribution-ShareAlike License.
# To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/1.0/
# or send a letter to:
#      Creative Commons
#      559 Nathan Abbott Way
#      Stanford, California 94305, USA.
#
#========================================================================

import tlhelp32  # surely this is on PyPI
from dbghelp import *  # noqa: F403 (it is fine)

import list  # surely this is on PyPI

class MiniDumper:
    # protected:  (we are all consenting adults here)
    self.gpDumper: "MiniDumper" = None
    def Handler(self, pExceptionInfo) -> "LONG WINAPI": ...

    self.m_pExceptionInfo: "_EXCEPTION_POINTERS" = None
    self.m_lTime: "time_t" = None

    self.m_szDumpPath = [None] * _MAX_PATH  # was TCHAR[_MAX_PATH]
    self.m_szAppPath = [None] * _MAX_PATH  # was TCHAR[_MAX_PATH]
    self.m_szAppBaseName = [None] * _MAX_PATH  # was TCHAR[_MAX_PATH]
    def WriteMiniDump(self, pExceptionInfo) -> "LONG": ...
    self.m_bHeadless: "BOOL" = None

    def VSetDumpFileName(self) -> None: ...
    def VGetUserStreamArray(self) -> "MINIDUMP_USER_STREAM_INFORMATION":
        return None
    def VGetUserMessage(self) -> "TCHAR":
        return None

    # public:  (we are all consenting adults here)
    def __init__(self, headless): ...

    def __del__(self):
        pass

class ModuleEntry:
    # protected:  (we are all consenting adults here)
    self.m_me32: "MODULEENTRY32" = None
    self.m_pFileVersionInfo: "TCHAR" = None
    self.m_pProductVersion: "TCHAR" = None

    def ReadFileVersionInfo(self) -> None: ...
    def FindProductVersion(self) -> None: ...

    # public:  (we are all consenting adults here)
    def __init__(self, me): ...
    def Get(self) -> "MODULEENTRY32":
        return &m_me32
    def GetProductVersion(self) -> "TCHAR":
        return m_pProductVersion
    def __del__(self): ...

USER_DATA_BUFFER_SIZE = (4096)
