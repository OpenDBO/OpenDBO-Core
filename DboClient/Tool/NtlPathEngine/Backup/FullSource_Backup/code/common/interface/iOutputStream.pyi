# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iOutputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iOutputStream.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef I_OUTPUTSTREAM_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
I_OUTPUTSTREAM_HAS_BEEN_INCLUDED = True
class iOutputStream:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass
    @abstractmethod
    def put(self, data, data_size) -> None: ...
class cNullOutputStream(iOutputStream):
    # public:  (we are all consenting adults here)
    def put(self, data, data_size) -> None:
        pass
# #endif
