# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iErrorHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iErrorHandler.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef I_ERRORHANDLER_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
I_ERRORHANDLER_HAS_BEEN_INCLUDED = True
class iErrorHandler:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass
    class eAction(IntEnum):
        CONTINUE = auto()
        ABORT = auto()
        BREAK = auto()
        CONTINUE_IGNORE_IN_FUTURE = auto()
    @abstractmethod
    def handle(self, type, description, attributes) -> "eAction": ...
# #endif
