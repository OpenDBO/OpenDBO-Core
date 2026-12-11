# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/Containers/SwapOut.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/Containers/SwapOut.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef SWAPOUT_INCLUDED  (preprocessor? i barely know her)
SWAPOUT_INCLUDED = True

from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

# returns true if the top element was swapped down
# so true returned means the element at i was modified
# template <class T> bool  (duck typing has entered the chat)
def SwapOut(v, i):
    assertD(i >= 0 and i < SizeL(v))
    if i != v.size() - 1:
        std.swap(v[i], v.back())
        v.pop_back()
        return True
    v.pop_back()
    return False

# #endif
