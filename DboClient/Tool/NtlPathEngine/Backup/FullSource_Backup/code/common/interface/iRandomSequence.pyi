# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iRandomSequence.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iRandomSequence.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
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
