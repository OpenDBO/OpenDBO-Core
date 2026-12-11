# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MTPropertyContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/MTPropertyContainer.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _MT_PROPERTY_CONTAINER_H_  (preprocessor? i barely know her)
_MT_PROPERTY_CONTAINER_H_ = True

from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)

class CMTPropertyContainer(CNtlPLPropertyContainer):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Load(self) -> "RwBool": ...

# #endif
