# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlConsole.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlConsole.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlConsole.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 12. 19
# Abstract		: console winodw manager
#
# Desc         :
#

# #ifndef __NTL_CONSOLE__  (preprocessor? i barely know her)
__NTL_CONSOLE__ = True

import stdio  # surely this is on PyPI
import windows  # surely this is on PyPI


class CNtlConsole:
    # private:  (we are all consenting adults here)

    self.m_hConsole: "HANDLE" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        m_hConsole = None

    # create the console
    def Create(self, szTitle, bNoClose=False) -> "bool": ...

    # set color for output
    def Color(self, wColor=None) -> None: ...
    # write output to console
    def Output(self, szOutput=None, *args) -> None: ...

    # set and get title of console
    def SetTitle(self, szTitle) -> None: ...
    def GetTitle(self) -> "char": ...

    # get HWND and/or HANDLE of console
    def GetHWND(self) -> "HWND": ...
    def GetHandle(self) -> "HANDLE": ...

    # show/hide the console
    def Show(self, bShow=True) -> None: ...
    # disable the [x] button of the console
    def DisableClose(self) -> None: ...
    # clear all output
    def Clear(self) -> None: ...

    # close the console and delete it
    def Close(self) -> None: ...

# #endif
