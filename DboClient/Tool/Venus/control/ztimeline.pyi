# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/ztimeline.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/control/ztimeline.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# //////////////////////////////////////////////////////////////*\
# ||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||**|
# ---------------------------------------------------------------/
# Zenerd Standard Library
# Copyright (C) 2000-2002 by Zenerd
#
# Component: Time Line Data-Structure
#
# Date     : October 2001
#
# Author(s): Jeffrey M. Barber
#
# Notes    : NO BOUND CHECKING
#
# ]=================================================================]
# This software is provided "AS IS," without a warranty of any kind.)
# IN NO EVENT WILL ZENERD OR ITS LICENSORS BE LIABLE FOR ANY      )
# LOST REVENUE, PROFIT OR DATA, OR FOR DIRECT, INDIRECT, SPECIAL,/
# CONSEQUENTIAL, INCIDENTAL OR PUNITIVE DAMAGES,                /
# ---------------------------------------------------------------\
# ||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||**|
# \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
# #ifndef ZENERD_TIMELINE  (preprocessor? i barely know her)
ZENERD_TIMELINE = True

import vector  # surely this is on PyPI

from std import *
ZTimeSpan = object  # forward declaration (python: "what is a forward declaration")

class ZTimeLine:
    # private:  (we are all consenting adults here)
    self.m_ZTimeSpans: "vector<ZTimeSpan>" = None
    def swap(self, a, b) -> None: ...
    def qsort(self, l=-100, r=-100) -> None: ...

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, c): ...
    def __del__(self): ...
    self.operator = (const ZTimeLine & c)

    # Regarding Time Spans
    def GetSpanCount(self) -> "int": ...
    def AddTimeSpan(self, Owner, Action) -> "bool": ...
    def GetTimeSpan(self, Owner, Action) -> "int": ...

    def SetAction(self, Span, Action) -> None: ...
    def SetOwner(self, Span, Owner) -> None: ...

    def GetAction(self, Span) -> "int": ...
    def GetOwner(self, Span) -> "int": ...

    # Regarding Time Slices
    def GetSliceCount(self, Span) -> "int": ...
    def AddTimeSlice(self, Span, Time, Length, Weight) -> "bool": ...
    def GetTimeSlice(self, Span, Time) -> "int": ...
    def GetSlice(self, Span, Time) -> "int": ...  # why did I do this?, not sure

    # Unified Structure
    def GetSlice(self, Span, Slice, Start, Length, Weight) -> None: ...  # this gets the data
    def Edit(self, Span, Slice, Start, Length, Weight) -> None: ...
    def Delete(self, Span, Slice=-1) -> None: ...
    def DeleteAll(self) -> None: ...

    # verification, note: no internal means for collision are used since they may or may not be needed
    def isCollision(self, Span, Skip, Start, Length) -> "int": ...  # is there a collision between this data and other data



# #endif
