# -*- coding: utf-8 -*-
"""
DboClient/Client/crt_compat.py

Python module, lovingly hand-ported from `DboClient/Client/crt_compat.cpp` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  :   crt_compat.cpp                                              *
# *
# Purpose :   CRT compatibility shim for old pre-VS2015 libraries         *
# *

from precomp_dboclient import *  # noqa: F403 (it is fine)

import cstdarg  # surely this is on PyPI
import stddef  # surely this is on PyPI

# #if defined(_MSC_VER) && _MSC_VER >= 1900  (preprocessor? i barely know her)

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    match index:
        case 0:
            return stdin
        case 1:
            return stdout
        case 2:
            return stderr
        case _:
            return (FILE*)0

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    result = __stdio_common_vsnprintf_s( 0, buffer, sizeOfBuffer, count, format, None, argptr)

    return result < 0 ? -1 : result

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    return _vsnprintf_s(buffer, sizeOfBuffer, count, format, argptr)

# #endif
