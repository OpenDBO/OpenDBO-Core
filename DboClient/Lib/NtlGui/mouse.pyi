# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/mouse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/mouse.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __MOUSE_H__  (preprocessor? i barely know her)
__MOUSE_H__ = True

class CMouse:
    # public:  (we are all consenting adults here)

    static int m_nX,m_nY

    # public:  (we are all consenting adults here)

    def GetX(self, arg1) -> "int":
        return m_nX
    def GetY(self, arg1) -> "int":
        return m_nY

# #endif
