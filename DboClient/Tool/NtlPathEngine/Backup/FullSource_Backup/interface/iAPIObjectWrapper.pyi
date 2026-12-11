# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/interface/iAPIObjectWrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/interface/iAPIObjectWrapper.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef I_API_OBJECT_WRAPPER_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
I_API_OBJECT_WRAPPER_HAS_BEEN_INCLUDED = True

class iAPIObjectWrapper:
    # public:  (we are all consenting adults here)
    @abstractmethod
    def destroy_APIObjectWrapper(self) -> None: ...


# #endif // ends file include guard
