# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/Singleton.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/Singleton.cpp` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# The Loki Library
# Copyright (c) 2001 by Andrei Alexandrescu
# This code accompanies the book:
# Alexandrescu, Andrei. "Modern C++ Design: Generic Programming and Design
#     Patterns Applied". Copyright (c) 2001. Addison-Wesley.
# Permission to use, copy, modify, distribute and sell this software for any
#     purpose is hereby granted without fee, provided that the above copyright
#     notice appear in all copies and that both that copyright notice and this
#     permission notice appear in supporting documentation.
# The author or Addison-Wesley Longman make no representations about the
#     suitability of this software for any purpose. It is provided "as is"
#     without express or implied warranty.
#//////////////////////////////////////////////////////////////////////////////
from stdafx import *  # noqa: F403 (it is fine)
# $Id: Singleton.cpp 756 2006-10-17 20:05:42Z syntheticpp $

from Singleton import *  # noqa: F403 (it is fine)


# #ifdef LOKI_ENABLE_NEW_SETLONGLIVITY_HELPER_DATA_IMPL  (preprocessor? i barely know her)
Loki.Private.TrackerArray* Loki.Private.pTrackerArray = 0
# #else
Loki.Private.TrackerArray Loki.Private.pTrackerArray = 0
unsigned int Loki.Private.elements = 0
# #endif

#//////////////////////////////////////////////////////////////////////////////
# function AtExitFn
# Ensures proper destruction of objects with longevity
#//////////////////////////////////////////////////////////////////////////////

# #ifdef LOKI_ENABLE_NEW_SETLONGLIVITY_HELPER_DATA_IMPL

def AtExitFn(self) -> "void LOKI_C_CALLING_CONVENTION_QUALIFIER":
    assert(pTrackerArray!=0 and not pTrackerArray.empty())

    # Pick the element at the top of the stack
    pTop = pTrackerArray.back()

    # Remove that object off the stack _before_ deleting pTop
    pTrackerArray.pop_back()

    # Destroy the element
    del pTop

    # Destroy stack when it's empty _after_ deleting pTop
    if pTrackerArray.empty():
        del pTrackerArray
        pTrackerArray = 0

# #else

def AtExitFn(self) -> "void LOKI_C_CALLING_CONVENTION_QUALIFIER":
    assert(elements > 0 and pTrackerArray != 0)
    # Pick the element at the top of the stack
    pTop = pTrackerArray[elements - 1]
    # Remove that object off the stack
    # Don't check errors - realloc with less memory
    #     can't fail
    pTrackerArray = TrackerArray(std.realloc( pTrackerArray, len(*pTrackerArray) * elements -= 1))
    # Destroy the element
    del pTop

# #endif
