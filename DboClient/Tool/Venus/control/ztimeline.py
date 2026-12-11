# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/ztimeline.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/control/ztimeline.cpp` (448 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ztimeline import *  # noqa: F403 (it is fine)
class ZTimeSlice:
    # private:  (we are all consenting adults here)
    self.m_time_start: "int" = None  # start time
    self.m_time_length: "int" = None  # length of action
    self.m_action_weight: "double" = None  # what is the action weight, or action details

    # private:  (we are all consenting adults here)
    def compare(self, c) -> "char": ...

    # public:  (we are all consenting adults here)
    # basic management details
    def __init__(self): ...
    def __init__(self, c): ...
    def __init__(self, start, length, weight): ...
    def __del__(self): ...

    self.operator = (const ZTimeSlice & c)
    def __operator__3c__(self, c) -> "bool": ...
    def __operator__3e__(self, c) -> "bool": ...
    self.operator = = (const ZTimeSlice & c)
    bool operator <= (const ZTimeSlice & c)
    bool operator >= (const ZTimeSlice & c)


    def isIn(self, time) -> "bool": ...

    def SetStart(self, start) -> None: ...
    def SetLength(self, length) -> None: ...
    def SetWeight(self, weight) -> None: ...
    def GetStart(self) -> "int": ...
    def GetLength(self) -> "int": ...
    def GetWeight(self) -> "double": ...

    def Edit(self, start, length, weight) -> None: ...
    def get_time_end(self) -> "int": ...


class ZTimeSpan:
    # private:  (we are all consenting adults here)
    self.m_splices: "vector<ZTimeSlice>" = None
    self.m_action: "int" = None
    self.m_owner: "int" = None
    # private:  (we are all consenting adults here)
    def swap(self, a, b) -> None: ...
    def qsort(self, l=-100, r=-100) -> None: ...
    def compare(self, c) -> "char": ...
    # public:  (we are all consenting adults here)
    def __init__(self, owner=0, action=0): ...
    def __init__(self, c): ...
    def __del__(self): ...
    self.operator = (const ZTimeSpan c)
    def __operator__3c__(self, c) -> "bool": ...
    def __operator__3e__(self, c) -> "bool": ...
    self.operator = = (const ZTimeSpan & c)
    bool operator <= (const ZTimeSpan & c)
    bool operator >= (const ZTimeSpan & c)


    # data insertion
    def AddSplice(self, start, length, weight) -> "bool": ...
    def SetOwner(self, owner) -> None: ...
    def SetAction(self, action) -> None: ...

    def GetOwner(self) -> "int": ...
    def GetAction(self) -> "int": ...
    def GetSliceAt(self, time) -> "int": ...

    def Edit(self, slice, start, length, weight) -> None: ...
    def Delete(self, slice) -> None: ...

    def GetSliceCount(self) -> "int": ...
    def GetSlice(self, Slice, Start, Length, Weight) -> None: ...


# CPP
# Constructor
def __init__(self):
    m_time_start = 0
    m_time_length = -1
    m_action_weight = 0.0

# Copy Constructor, mirror of operator =
#100%
def __init__(self, c):
    *self = c

def __init__(self, start, length, weight):
    m_time_start = start
    m_time_length = length
    m_action_weight = weight

# destructor
def __del__(self):
    # ZERO THE MEMORY, for Aethistics (SP?)
    m_time_start = 0
    m_time_length = 0
    m_action_weight = 0.0

ZTimeSlice& ZTimeSlice.operator = (const ZTimeSlice & c)
    m_time_start = c.m_time_start
    m_time_length = c.m_time_length
    m_action_weight = c.m_action_weight

    return *self

def compare(self, c) -> "char":
    if m_time_start < c.m_time_start:
        return -1
    if m_time_start == c.m_time_start:
        return 0
    return 1

def get_time_end(self) -> "int":
    return m_time_start + m_time_length

def isIn(self, time) -> "bool":
    return time >= m_time_start and time <= get_time_end() ? True : False
#///////////////////////////////////////////////////////////////////////////////////////////
def __init__(self, owner, action):
    m_owner = owner
    m_action = action

def __del__(self):
    m_owner = 0
    m_action = 0
    m_splices.clear()

def __init__(self, c):
    *self = c

ZTimeSpan& ZTimeSpan.operator = (const ZTimeSpan c)
    m_action = c.m_action
    m_owner = c.m_owner
    m_splices.clear()
    for i in range(0, c.m_splices.size()):
        m_splices.push_back(c.m_splices[i])
    return *self
# basic manager for the time span and time splices

def AddSplice(self, start, length, weight) -> "bool":
    ZTimeSlice Add(start,length,weight)
    m_splices.push_back(Add)
    qsort()
    return True

def swap(self, a, b) -> None:
    T: "ZTimeSlice" = None
    T = m_splices[a]
    m_splices[a] = m_splices[b]
    m_splices[b] = T

def qsort(self, l, r) -> None:
    if l==-100 and r==-100:
        qsort(0, m_splices.size()-1)
    else:
        int i, j
        if r > l:
            v: "ZTimeSlice" = None
            v = m_splices[r]
            i = l - 1
            j = r

            while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                while m_splices[i += 1] < v:
                    while m_splices[j -= 1] > v:
                        if i>=j:
                            break
                swap(i,j)
            swap(i,r)
            qsort(l,i-1)
            qsort(i+1, r)


def compare(self, c) -> "char":
    if m_owner < c.m_owner:
        return -1
    if m_owner > c.m_owner:
        return 1
    # since owner is equal
    if m_action < c.m_action:
        return -1
    if m_action > c.m_action:
        return 1
    # actions are equal
    return 0


def GetSliceAt(self, time) -> "int":
    for i in range(0, m_splices.size()):
        if m_splices[i].isIn(time)==True:
            return i
    return -1

def Delete(self, slice) -> None:
    for i in range(slice, m_splices.size() - 1):
        m_splices[i] = m_splices[i+1]
    m_splices.pop_back()
#///////////////////////////////////////////////////////////////////////////////////////////
def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    m_ZTimeSpans.clear()

def __init__(self, c):
    *self = c

ZTimeLine& ZTimeLine.operator = (const ZTimeLine & c)
    for i in range(0, c.m_ZTimeSpans.size()):
        m_ZTimeSpans.push_back(c.m_ZTimeSpans[i])
    return *self
def swap(self, a, b) -> None:
    T: "ZTimeSpan" = None
    T = m_ZTimeSpans[a]
    m_ZTimeSpans[a] = m_ZTimeSpans[b]
    m_ZTimeSpans[b] = T
def qsort(self, l, r) -> None:
    if l==-100 and r==-100:
        qsort(0, m_ZTimeSpans.size()-1)
    else:
        int i, j
        if r > l:
            v: "ZTimeSpan" = None
            v = m_ZTimeSpans[r]
            i = l - 1
            j = r

            while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                while m_ZTimeSpans[i += 1] < v:
                    while m_ZTimeSpans[j -= 1] > v:
                        if i>=j:
                            break
                swap(i,j)
            swap(i,r)
            qsort(l,i-1)
            qsort(i+1, r)


#///////////////////////////////////////////////////////////////////////////////////////////
def AddTimeSpan(self, Owner, Action) -> "bool":
    Temp: "ZTimeSpan" = None
    Temp.SetOwner(Owner)
    Temp.SetAction(Action)
    m_ZTimeSpans.push_back(Temp)
    qsort()
    return True

def GetTimeSpan(self, Owner, Action) -> "int":
    jump: "int" = None
    jump = m_ZTimeSpans.size() - 1
    pos = 0
    ZTimeSpan Test(Owner, Action)
    while jump > 0:
        # return conditions
        if m_ZTimeSpans[pos] == Test:
            return pos
        if m_ZTimeSpans[pos+jump] == Test:
            return pos + jump

        # jumping
        if m_ZTimeSpans[pos+jump] > Test:
            jump /=2

        if m_ZTimeSpans[pos+jump] < Test:
            pos+=jump

        # failure conditions
        if pos==m_ZTimeSpans.size():
            return -1
        while pos+jump >= m_ZTimeSpans.size():
            jump/=2
    if m_ZTimeSpans[pos] == Test:
        return pos
    return -1

def AddTimeSlice(self, Span, Time, Length, Weight) -> "bool":
    return m_ZTimeSpans[Span].AddSplice(Time, Length, Weight)

def GetTimeSlice(self, Span, Time) -> "int":
    return m_ZTimeSpans[Span].GetSliceAt(Time)
def Edit(self, Span, Slice, Start, Length, Weight) -> None:
    m_ZTimeSpans[Span].Edit(Slice,Start,Length,Weight)
def Delete(self, Span, Slice) -> None:
    if Slice>=0:
        # delete a slice of a span
        m_ZTimeSpans[Span].Delete(Slice)
    else:
        # delete a span
        for i in range(Span, m_ZTimeSpans.size() - 1):
            m_ZTimeSpans[i] = m_ZTimeSpans[i+1]
        m_ZTimeSpans.pop_back()

def DeleteAll(self) -> None:
    m_ZTimeSpans.clear()

bool ZTimeSlice.operator < (const ZTimeSlice & c)
bool ZTimeSlice.operator > (const ZTimeSlice & c)
bool ZTimeSlice.operator == (const ZTimeSlice & c)
bool ZTimeSlice.operator <= (const ZTimeSlice & c)
bool ZTimeSlice.operator >= (const ZTimeSlice & c)
def SetStart(self, start) -> None:
    m_time_start = start
def SetLength(self, length) -> None:
    m_time_length = length
def SetWeight(self, weight) -> None:
    m_action_weight = weight
def GetStart(self) -> "int":
    return m_time_start
def GetLength(self) -> "int":
    return m_time_length
def GetWeight(self) -> "double":
    return m_action_weight
def Edit(self, start, length, weight) -> None:
    m_time_start = start
    m_time_length = length
    m_action_weight = weight
bool ZTimeSpan.operator < (const ZTimeSpan & c)
bool ZTimeSpan.operator > (const ZTimeSpan & c)
bool ZTimeSpan.operator == (const ZTimeSpan & c)
bool ZTimeSpan.operator <= (const ZTimeSpan & c)
bool ZTimeSpan.operator >= (const ZTimeSpan & c)
def SetOwner(self, owner) -> None:
    m_owner = owner
def SetAction(self, action) -> None:
    m_action = action
def GetOwner(self) -> "int":
    return m_owner
def GetAction(self) -> "int":
    return m_action
def Edit(self, slice, start, length, weight) -> None:
    m_splices[slice].Edit(start, length, weight)
def GetSliceCount(self) -> "int":
    return m_splices.size()
def GetSlice(self, Slice, Start, Length, Weight) -> None:
    Start = m_splices[Slice].GetStart()
    Length = m_splices[Slice].GetLength()
    Weight = m_splices[Slice].GetWeight()
def GetSpanCount(self) -> "int":
    return m_ZTimeSpans.size()
def GetSliceCount(self, Span) -> "int":
    return m_ZTimeSpans[Span].GetSliceCount()
def GetSlice(self, Span, Slice, Start, Length, Weight) -> None:
    m_ZTimeSpans[Span].GetSlice(Slice,Start,Length, Weight)
def SetAction(self, Span, Action) -> None:
    m_ZTimeSpans[Span].SetAction(Action)
def GetAction(self, Span) -> "int":
    return m_ZTimeSpans[Span].GetAction()
def SetOwner(self, Span, Owner) -> None:
    m_ZTimeSpans[Span].SetOwner(Owner)
def GetOwner(self, Span) -> "int":
    return m_ZTimeSpans[Span].GetOwner()


def isIn(min, max, test) -> "bool":
    if min<=test and test<=max:
        return True
    return False

def isCollision(self, Span, Skip, Start, Length) -> "int":
    int cStart, cLength
    w: "double" = None
    for i in range(0, m_ZTimeSpans[Span].GetSliceCount()):
        if i!=Skip:
            m_ZTimeSpans[Span].GetSlice(i,cStart, cLength, w)
            if isIn(cStart,cStart + cLength, Start):
                return i
            if isIn(cStart,cStart + cLength, Start + Length):
                return i
            if isIn( Start, Start + Length, cStart):
                return i
            if isIn( Start, Start + Length, cStart + cLength):
                return i
    return -1

def GetSlice(self, Span, Time) -> "int":
    return m_ZTimeSpans[Span].GetSliceAt(Time)
