# -*- coding: utf-8 -*-
"""
DboClient/Tool/SkillCustomizeViewer/crt_compat.py

Python module, lovingly hand-ported from `DboClient/Tool/SkillCustomizeViewer/crt_compat.cpp` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CRT compatibility shim for old pre-VS2015 libraries (the GFx libjpeg), as in the client's crt_compat.cpp

import cstdio  # surely this is on PyPI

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
