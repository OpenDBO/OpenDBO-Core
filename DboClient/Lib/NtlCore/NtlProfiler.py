# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlProfiler.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlProfiler.cpp` (265 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
import intrin  # surely this is on PyPI

# #pragma intrinsic(__rdtsc)

def Profile_Get_Ticks(ticks) -> None:
    *ticks = __rdtsc()

def Profile_Get_Tick_Rate() -> "float":
    _CPUFrequency = -1.0

    if _CPUFrequency == -1.0:
        curr_rate = 0
        .QueryPerformanceFrequency ((LARGE_INTEGER *)&curr_rate)
        _CPUFrequency = curr_rate

    return _CPUFrequency

#
#
# CProfileNode
#

#
# INPUT:                                                                                      *
# name - pointer to a static string which is the name of this profile node                    *
# parent - parent pointer                                                                     *
# *
# WARNINGS:                                                                                   *
# The name is assumed to be a static pointer, only the pointer is stored and compared for     *
# efficiency reasons.                                                                         *
# =============================================================================================
def __init__(self, name, parent):
    Name( name ),
TotalCalls( 0 ),
TotalTime( 0 ),
StartTime( 0 ),
RecursionCounter( 0 ),
Parent( parent ),
Child( None ),
def Sibling(arg0):
    Reset()


def __del__(self):
    NTL_DELETE( Child )
    NTL_DELETE( Sibling )


#
# INPUT:                                                                                      *
# name - static string pointer to the name of the node we are searching for                   *
# *
# WARNINGS:                                                                                   *
# All profile names are assumed to be static strings so this function uses pointer compares   *
# to find the named node.                                                                     *
# =============================================================================================
def Get_Sub_Node(self, name) -> "CProfileNode":
    # Try to find this sub node
    child = Child
    while child:
        if child.Name == name:
            return child
        child = child.Sibling

    # We didn't find it, so add it
    node = NTL_NEW CProfileNode( name, self )
    node.Sibling = Child
    Child = node
    return node


def Reset(self) -> None:
    TotalCalls = 0
    TotalTime = 0.0

    if Child:
        Child.Reset()
    if Sibling:
        Sibling.Reset()


def Call(self) -> None:
    TotalCalls += 1
    if RecursionCounter += 1 == 0:
        Profile_Get_Ticks(StartTime)


def Return(self) -> "bool":
    if RecursionCounter -= 1 == 0 and TotalCalls != 0:
        time: "__int64" = None
        Profile_Get_Ticks(time)
        time-=StartTime
        TotalTime += time / Profile_Get_Tick_Rate()
    return ( RecursionCounter == 0 )


#
#
# CProfileIterator
#
def __init__(self, start):
    CurrentParent = start
    CurrentChild = CurrentParent.Get_Child()


def First(self) -> None:
    CurrentChild = CurrentParent.Get_Child()


def Next(self) -> None:
    CurrentChild = CurrentChild.Get_Sibling()


def Is_Done(self) -> "bool":
    return CurrentChild == None


def Enter_Child(self, index) -> None:
    CurrentChild = CurrentParent.Get_Child()
    while (CurrentChild != None) and (index != 0):
        index -= 1
        CurrentChild = CurrentChild.Get_Sibling()

    if CurrentChild != None:
        CurrentParent = CurrentChild
        CurrentChild = CurrentParent.Get_Child()


def Enter_Parent(self) -> None:
    if CurrentParent.Get_Parent() != None:
        CurrentParent = CurrentParent.Get_Parent()
    CurrentChild = CurrentParent.Get_Child()


#
#
# CProfileManager
#

def Root(self, arg1, arg2) -> "CProfileNode": ...
CProfileNode * CProfileManager.CurrentNode = CProfileManager.Root
int CProfileManager.FrameCounter = 0
__int64 CProfileManager.ResetTime = 0


#
# CProfileManager::Start_Profile -- Begin a named profile                                    *
# *
# Steps one level deeper into the tree, if a child already exists with the specified name     *
# then it accumulates the profiling; otherwise a new child node is added to the profile tree. *
# *
# INPUT:                                                                                      *
# name - name of this profiling record                                                        *
# *
# WARNINGS:                                                                                   *
# The string used is assumed to be a static string; pointer compares are used throughout      *
# the profiling code for efficiency.                                                          *
# =============================================================================================
def Start_Profile(self, name) -> None:
    if name != CurrentNode.Get_Name():
        CurrentNode = CurrentNode.Get_Sub_Node( name )

    CurrentNode.Call()


#
# CProfileManager::Stop_Profile -- Stop timing and record the results.                        *
# =============================================================================================
def Stop_Profile(self) -> None:
    # Return will indicate whether we should back up to our parent (we may
    # be profiling a recursive function)
    if CurrentNode.Return():
        CurrentNode = CurrentNode.Get_Parent()

#
# CProfileManager::Reset -- Reset the contents of the profiling system                       *
# *
# This resets everything except for the tree structure.  All of the timing data is reset.  *
# =============================================================================================
def Reset(self) -> None:
    Root.Reset()
    FrameCounter = 0
    Profile_Get_Ticks(ResetTime)

#
# CProfileManager::Increment_Frame_Counter -- Increment the frame counter                    *
# =============================================================================================
def Increment_Frame_Counter(self) -> None:
    FrameCounter += 1

#
# CProfileManager::Get_Time_Since_Reset -- returns the elapsed time since last reset         *
# =============================================================================================
def Get_Time_Since_Reset(self) -> "float":
    time: "__int64" = None
    Profile_Get_Ticks(time)
    time -= ResetTime
    return time / Profile_Get_Tick_Rate()

def __init__(self, name):
    CProfileManager.Start_Profile( name )

def __del__(self):
    CProfileManager.Stop_Profile()
