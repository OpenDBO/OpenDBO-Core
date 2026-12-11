# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/iocoercion.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/iocoercion.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     IOCoercion.h
#
# Abstract : Macros to provide 'format coercion' for ostream insertions. Use
# them 'in place' e.g...
#
# cout << RWS_HEX(42) << endl;
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 2001 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

# #ifndef __IOCOERCION_H__  (preprocessor? i barely know her)
__IOCOERCION_H__ = True

#
#
# \ingroup DebugMacros
#
# Outputs 'a' in hexadecimal format, with a leading '0x' (NB: uses a homegrown
# '0x' because pointer output neglects 'showbase'). Assumes 'a' is an integer
# type.
#

RWS_HEX = lambda a: "0x" << std.hex << (a) << std.dec

#
#
# \ingroup DebugMacros
# Outputs 'a' in decimal format. Assumes 'a' is an integer type.
#

RWS_DEC = lambda a: std.dec << (a)

#
#
# \ingroup DebugMacros
#
# Outputs 'a' as a fixed precision decimal, to 'b' decimal places. Assumes 'a'
# is a floating-point type. Client needs to #include <iomanip> to use this one.
#

RWS_FIX = lambda a, b: std.fixed << std.setprecision(b) << (a) << std.scientific

#
#
# \ingroup DebugMacros
#
# Outputs 'a' lexicographically, (i.e. as 'true' or 'false', instead of as '0' or '1')
# Assumes 'a' is a 'bool'.

RWS_LEX = lambda a: std.boolalpha << (a) << std.noboolalpha

#
#
# \ingroup DebugMacros
#
# Checks strings for null, if they are null returns "null" otherwise returns the string
# useful in stream expressions where the string may be invalid.
#
RWS_VALIDSTRING = lambda a: (a?a:"null")

# #endif
