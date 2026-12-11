# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtvcat/xbstrip.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtvcat/xbstrip.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# File: XBStrip.h
#
# Desc: Tristrip routines (which convert a mesh into a list of optimized
#       triangle strips).
#
# Hist: 02.01.01 - New for March XDK release
#
# Copyright (c) Microsoft Corporation. All rights reserved.
#-----------------------------------------------------------------------------




#-----------------------------------------------------------------------------
#-----------------------------------------------------------------------------
OPTIMIZE_FOR_CACHE = 0x00
OPTIMIZE_FOR_INDICES = 0x01
OUTPUT_TRISTRIP = 0x00
OUTPUT_TRILIST = 0x02




#-----------------------------------------------------------------------------
# Name: Stripify()
# Desc: Main stripify routine. Stripifies a mesh and returns the number of
#       strip indices contained in ppStripIndices.
# Note: Caller must make sure to call delete[] on the ppStripIndices array
#       when finished with it.
#-----------------------------------------------------------------------------
RwUInt32
def Stripify(dwNumTriangles, pTriangles, pdwNumIndices, ppStripIndices, dwFlags=0): ...
