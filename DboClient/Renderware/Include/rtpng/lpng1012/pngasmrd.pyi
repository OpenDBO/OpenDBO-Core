# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/lpng1012/pngasmrd.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpng/lpng1012/pngasmrd.h` (12 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pngasmrd.h - assembler version of utilities to read a PNG file
#
# libpng 1.0.12 - June 8, 2001
# For conditions of distribution and use, see copyright notice in png.h
# Copyright (c) 2001 Glenn Randers-Pehrson
#

# This file is obsolete in libpng-1.0.9 and later; its contents now appear
# at the end of pngconf.h.
