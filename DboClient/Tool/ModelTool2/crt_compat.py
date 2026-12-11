# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/crt_compat.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/crt_compat.cpp` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CRT compatibility shim for old pre-VS2015 libraries (the GFx libjpeg), as in the client's crt_compat.cpp

from stdafx import *  # noqa: F403 (it is fine)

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

# #endif
