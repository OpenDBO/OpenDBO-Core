# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Interface/RandomSequence.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Interface/RandomSequence.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef RANDOM_SEQUENCE_INCLUDED  (preprocessor? i barely know her)
RANDOM_SEQUENCE_INCLUDED = True

from common.interface.iRandomSequence import *  # noqa: F403 (it is fine)

class cRandomSequence(iRandomSequence):
    self._seed: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    # iRandomSequence

    def getSeed(self) -> "tSigned32": ...
    def setSeed(self, value) -> None: ...
    def random15(self) -> "tSigned32": ...
    def random31(self) -> "tSigned32": ...

# #endif
