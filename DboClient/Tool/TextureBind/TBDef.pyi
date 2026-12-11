# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBind/TBDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBind/TBDef.h` (17 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TB_DEF_H__  (preprocessor? i barely know her)
__TB_DEF_H__ = True

TB_EPSILON = 0.0001
TB_PI = 3.1415926535897932384626433832795028841971693993751
TB_DEG2RAD = lambda _x: ((_x) * ( (TB_PI) / ((RwReal)180) ))
TB_RAD2DEG = lambda _x: ((_x) * ( ((RwReal)180) / (TB_PI) ))

XAxis = [ 1.0, 0.0, 0.0 ]
YAxis = [ 0.0, 1.0, 0.0 ]
ZAxis = [ 0.0, 0.0, 1.0 ]
ZeroAxis = [ 0.0, 0.0, 0.0 ]

# define
rsRESOURCESDEFAULTARENASIZE = (128<<20)

# #endif//__TB_DEF_H__
