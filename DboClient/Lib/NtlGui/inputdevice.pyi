# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/inputdevice.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/inputdevice.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INPUTDEVICE_H__  (preprocessor? i barely know her)
__INPUTDEVICE_H__ = True


class CInputDevice:
    # public:  (we are all consenting adults here)
    #! Enums:
    class INPUTDEVICETYPE(IntEnum):
        TYPE_JOYSTICK = auto()
        TYPE_MOUSE = auto()
        TYPE_KEYBOARD = auto()

    self.m_Type: "INPUTDEVICETYPE" = None


# #endif
