# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/StringLocalConverter_LocalBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/StringLocalConverter_LocalBase.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: StringLocalConverter_LocalBase.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 12. 19
# Abstract		:
#
# Desc			:

# #ifndef __GUI_STRING_LOCAL_CONVERTER_LOCALBASE_H__  (preprocessor? i barely know her)
__GUI_STRING_LOCAL_CONVERTER_LOCALBASE_H__ = True

START_GUI

class CStringLocalConverter_LocalBase:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

    def LocalStringCovert(self, pwcOutput, pwcText) -> None:
        pwcOutput = pwcText

END_GUI

# #endif // __GUI_STRING_LOCAL_CONVERTER_LOCALBASE_H__
