# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/VertexPair.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/VertexPair.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)

class cVertexPair:
    # public:  (we are all consenting adults here)

    def __init__(self, v1, v2):
        assertD(v1 >= 0)
        assertD(v2 >= 0)
        assertD(v1 != v2)
        if v1 > v2:
            _v1 = v1
            _v2 = v2
        else:
            _v1 = v2
            _v2 = v1

    self.operator = =(const cVertexPair& rhs) const
        return _v1 == rhs._v1 and _v2 == rhs._v2
    def __operator__3c__(self, rhs) -> "bool":
        if _v1 != rhs._v1:
            return _v1 < rhs._v1
        return _v2 < rhs._v2

    tSigned32 _v1, _v2
