# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/BSPStats.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/BSPStats.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef BSP_STATS_INCLUDED  (preprocessor? i barely know her)
BSP_STATS_INCLUDED = True

class cBSPStats:
    # public:  (we are all consenting adults here)

    # tree state
    self._splitNodes: "tSigned32" = None
    self._obstructedLeaves: "tSigned32" = None
    self._maximumDepth: "tSigned32" = None

    # construction costs
    self._operandSplits: "tSigned32" = None
    #    tSigned32 _edgeSplits;

    def __init__(self):
        _splitNodes = 0
        _obstructedLeaves = 0
        _maximumDepth = 0
        _operandSplits = 0
        #        _edgeSplits = 0;

# #endif
