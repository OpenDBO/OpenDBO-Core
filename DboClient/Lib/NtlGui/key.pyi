# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/key.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/key.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __KEY_H__  (preprocessor? i barely know her)
__KEY_H__ = True

INVALID_KEY = -1

class AnonymousEnum3103(IntEnum):
    UD_LEFT_BUTTON = auto()
    UD_RIGHT_BUTTON = auto()
    UD_WHEEL_BUTTON = auto()

UD_MK_LBUTTON = 0x0001
UD_MK_RBUTTON = 0x0002
UD_MK_SHIFT = 0x0004
UD_MK_CONTROL = 0x0008
UD_MK_MBUTTON = 0x0010

class CKey:
    # public:  (we are all consenting adults here)
    #! Enums:
    class STATE(IntEnum):
        NOKEY = auto()
        PRESSED = auto()
        DBLPRESSED = auto()
        RELEASE = auto()

    # public:  (we are all consenting adults here)
    #! Variables:
    #: Key ID.
    self.m_nID: "int" = None

    #: virtual-key code
    self.m_dwVKey: "DWORD" = None

    #: <p>Key state. Was it pressed or released. NoKey is used when there were
    #: no key available in the input buffer.</p>
    self.m_nState: "STATE" = None

    #: x-coordinate position if a pointing device was the source. -1 if none.
    self.m_fX: "float" = None

    #: y-coordinate position if a pointing device was the source. -1 if none.
    self.m_fY: "float" = None

    #! Construction:
    #: Key Constructor
    def __init__(self):
        m_nID = INVALID_KEY
        m_nState = NOKEY
        m_dwVKey = 0
        m_fX = -1
        m_fY = -1

    #: Key Constructor
    def __init__(self, nID, state, nVKey, fX, lY):
        m_nID = nID
        m_nState = state
        m_dwVKey = nVKey
        m_fX = fX
        m_fY = lY

# #endif
