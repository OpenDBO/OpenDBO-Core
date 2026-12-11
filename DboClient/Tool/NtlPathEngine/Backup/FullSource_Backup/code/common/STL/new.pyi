# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/STL/new.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/STL/new.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef REPLACE_STL  (preprocessor? i barely know her)
import new  # surely this is on PyPI
# #else
# #ifndef NEW_INCLUDED
NEW_INCLUDED = True

#void* operator new(size_t);
#
#inline void*
#operator new(size_t, void* placementAddress)
#{
#    return placementAddress;
#}

import new  # surely this is on PyPI

# #endif
# #endif
