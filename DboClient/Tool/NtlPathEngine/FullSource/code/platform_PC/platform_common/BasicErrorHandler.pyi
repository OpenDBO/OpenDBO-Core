# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/platform_PC/platform_common/BasicErrorHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/platform_PC/platform_common/BasicErrorHandler.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PLATFORM_COMMON__BASIC_ERROR_HANDLER  (preprocessor? i barely know her)
PLATFORM_COMMON__BASIC_ERROR_HANDLER = True

from i_pathengine import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI
import stdio  # surely this is on PyPI
import string  # surely this is on PyPI

class cBasicErrorHandler(iErrorHandler):
    def __init__(self):
        pass

    # public:  (we are all consenting adults here)

    def handle(self, error_type, errorString, attributes) -> "eAction":
        str displayString(errorString)
        if attributes and *attributes:
            displayString += "\n\nAttributes:\n"
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                displayString += "attribute \""
                displayString += *attributes
                displayString += "\"=\""
                attributes += 1
                displayString += *attributes
                displayString += "\"\n"
                attributes += 1
            while *attributes:
                pass  # TODO(snake): port the rest of this

            title = [None] * 1000  # was char[1000]
        sprintf(title, "Error, type: %s", error_type)

        choice: "int" = None

        if strcmp(error_type, "Assertion") ==0:
            displayString += "\nSelect 'Yes' to continue, and continue to report this assertion in future,\n"
            "'No' to continue, and ignore this assertion in future,\n"
            " or 'Cancel' to trigger a debug break."
            choice = MessageBox(0, displayString.c_str(), title, MB_YESNOCANCEL)
            if choice == IDNO:
                return CONTINUE_IGNORE_IN_FUTURE
        else:
            displayString += "\n\nSelect 'Ok' to continue execution,\n"
            " or 'Cancel' to trigger a debug break."
            choice = MessageBox(0, displayString.c_str(), title, MB_OKCANCEL)

        if choice == IDCANCEL:
            DebugBreak()
            return CONTINUE
        return CONTINUE
    def refInstance(self) -> "cBasicErrorHandler":
        theInstance: "cBasicErrorHandler" = None
        return theInstance

# #endif
