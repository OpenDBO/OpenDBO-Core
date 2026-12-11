# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlCoreDescription.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlCoreDescription.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlCoreStruct.h
# Author		: Hong Sungbock
# Copyright	: (주)NTL
# Date			: 2008. 9. 16
# Abstract		:
#
# Desc         : widely usable and corable struct description
#

# #ifndef __NTL_CORE_DESCRIPTION_H__  (preprocessor? i barely know her)
__NTL_CORE_DESCRIPTION_H__ = True

@dataclass  # was a struct
class sVERSTION:
    self.fLastestVersion: "RwReal" = None
    self.fCurrentWorkVerstion: "RwReal" = None


    def __init__(self, fNewest):
        super().__init__()  # was a C++ initializer list: fLastestVersion(fNewest),
        def fCurrentWorkVerstion(self, fNewest):
            pass  # TODO(snake): port the rest of this

# #endif
