# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/ErrorHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/ErrorHandler.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef ERROR_HANDLER_INCLUDED  (preprocessor? i barely know her)
ERROR_HANDLER_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from MessageBox import *  # noqa: F403 (it is fine)

class cErrorHandler(iErrorHandler):
    def __init__(self):
        pass
    # public:  (we are all consenting adults here)
    def handle(self, error_type, error_string, attributes) -> "eAction":
        ShowMessageBox(error_type, error_string)
        return CONTINUE
    def refInstance(self) -> "cErrorHandler":
        the_instance: "cErrorHandler" = None
        return the_instance

# #endif
