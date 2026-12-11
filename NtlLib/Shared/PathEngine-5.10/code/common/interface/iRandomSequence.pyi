# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/interface/iRandomSequence.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/interface/iRandomSequence.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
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

# #ifndef I_RANDOM_SEQUENCE_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
I_RANDOM_SEQUENCE_HAS_BEEN_INCLUDED = True
class iRandomSequence:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass  # TODO(snake): port the rest of this

    @abstractmethod
    def getSeed(self) -> "tSigned32": ...
    @abstractmethod
    def setSeed(self, value) -> None: ...
    @abstractmethod
    def random15(self) -> "tSigned32": ...
    @abstractmethod
    def random31(self) -> "tSigned32": ...
# #endif
