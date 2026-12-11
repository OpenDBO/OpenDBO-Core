# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Expat/xmltok_impl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Expat/xmltok_impl.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 1998, 1999 Thai Open Source Software Center Ltd
# See the file COPYING for copying permission.

class AnonymousEnum2443(IntEnum):
    BT_NONXML = auto()
    BT_MALFORM = auto()
    BT_LT = auto()
    BT_AMP = auto()
    BT_RSQB = auto()
    BT_LEAD2 = auto()
    BT_LEAD3 = auto()
    BT_LEAD4 = auto()
    BT_TRAIL = auto()
    BT_CR = auto()
    BT_LF = auto()
    BT_GT = auto()
    BT_QUOT = auto()
    BT_APOS = auto()
    BT_EQUALS = auto()
    BT_QUEST = auto()
    BT_EXCL = auto()
    BT_SOL = auto()
    BT_SEMI = auto()
    BT_NUM = auto()
    BT_LSQB = auto()
    BT_S = auto()
    BT_NMSTRT = auto()
    BT_COLON = auto()
    BT_HEX = auto()
    BT_DIGIT = auto()
    BT_NAME = auto()
    BT_MINUS = auto()
    BT_OTHER = auto()
    /* known not to be a name or name start character */ = auto()
    BT_NONASCII = auto()
    /* might be a name or name start character */ = auto()
    BT_PERCNT = auto()
    BT_LPAR = auto()
    BT_RPAR = auto()
    BT_AST = auto()
    BT_PLUS = auto()
    BT_COMMA = auto()
    BT_VERBAR = auto()

import stddef  # surely this is on PyPI
