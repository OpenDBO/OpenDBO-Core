# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/STL/new.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/STL/new.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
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
