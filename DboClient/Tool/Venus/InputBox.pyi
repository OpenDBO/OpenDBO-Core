# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/InputBox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/InputBox.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# @version $Id: InputBox.h,v 0.1 2006/03/31 02:26:00 legolas558 Exp $
#
# File:		InputBox.h
# Content:		main include file for CInputBox class
# Notes:		declares C or C++ class depending on the current language
#
# Copyright(c) 2006 by legolas558
#
# https://sourceforge.net/projects/cinputbox
#
# This software is released under a BSD license. See LICENSE.TXT
# You must accept the license before using this software.
#
# *************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

import windows  # surely this is on PyPI

CIB_DECL = CInputBox.
CIB_OBJ = True
CIB_OBJ1 = True
CIB_DESTRUCTOR = ~CInputBox
CIB_CONSTRUCTOR = CInputBox
DCIB_OBJ1 = lambda t: None
DCIB_OBJ = lambda t: None
CIB_DEREF = lambda t, code: t.code
DCIB_PUB = public:
    pass  # TODO(snake): port the rest of this

class CInputBox:
    # private:  (we are all consenting adults here)
    HWND hwndParent,
    hwndInputBox,
    hwndQuery,
    hwndOk,
    hwndCancel,
    hwndEditBox
    self.szInputText: "LPSTR" = None
    WORD wInputMaxLength, wInputLength
    bool bRegistered,
    bResult

    self.hThisInstance: "HINSTANCE" = None

    DCIB_PUB

    def create(self, hwndNew) -> None: ...
    def show(self, lpszTitle, lpszQuery) -> None: ...
    def hide(self, arg1) -> None: ...
    def submit(self, arg1) -> None: ...
    def close(self, arg1) -> None: ...
    def destroy(self, arg1) -> None: ...

    def CIB_CONSTRUCTOR(self, hInst): ...
    def CIB_DESTRUCTOR(self, arg1): ...

    def ShowInputBox(self, hParentWindow, lpszTitle, lpszQuery, szResult, wMax) -> "int": ...
