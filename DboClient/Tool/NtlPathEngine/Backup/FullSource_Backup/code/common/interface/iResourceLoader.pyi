# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iResourceLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iResourceLoader.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef I_RESOURCE_LOADER_INCLUDED  (preprocessor? i barely know her)
I_RESOURCE_LOADER_INCLUDED = True

class iResourceLoader:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass
    @abstractmethod
    def loadResource(self, filename, buffer, bufferSize) -> None: ...
    @abstractmethod
    def freeBuffer(self, buffer) -> None: ...

# #endif
