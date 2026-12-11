# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlProfiler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlProfiler.h` (156 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# wooteck 2008.06.17

#
# #ifndef NDEBUG  (preprocessor? i barely know her)
##define _NTL_PROFILE_ENABLE
# #endif

from NtlDebug import *  # noqa: F403 (it is fine)

#
# A node in the Profile Hierarchy Tree
class CProfileNode:

    # public:  (we are all consenting adults here)
    def __init__(self, name, parent): ...
    def __del__(self): ...

    def Get_Sub_Node(self, name) -> "CProfileNode": ...

    def Get_Parent(self) -> "CProfileNode":
        return Parent
    def Get_Sibling(self) -> "CProfileNode":
        return Sibling
    def Get_Child(self) -> "CProfileNode":
        return Child

    def Reset(self) -> None: ...
    def Call(self) -> None: ...
    def Return(self) -> "bool": ...

    def Get_Name(self) -> "char":
        return Name
    def Get_Total_Calls(self) -> "int":
        return TotalCalls
    def Get_Total_Time(self) -> "float":
        return TotalTime

    # protected:  (we are all consenting adults here)

    self.Name: "char" = None
    self.TotalCalls: "int" = None
    self.TotalTime: "float" = None
    self.StartTime: "__int64" = None
    self.RecursionCounter: "int" = None

    self.Parent: "CProfileNode" = None
    self.Child: "CProfileNode" = None
    self.Sibling: "CProfileNode" = None

#
# An iterator to navigate through the tree
class CProfileIterator:
    # public:  (we are all consenting adults here)
    # Access all the children of the current parent
    def First(self) -> None: ...
    def Next(self) -> None: ...
    def Is_Done(self) -> "bool": ...

    def Enter_Child(self, index) -> None: ...  # Make the given child the new parent
    def Enter_Largest_Child(self) -> None: ...  # Make the largest child the new parent
    def Enter_Parent(self) -> None: ...  # Make the current parent's parent the new parent

    # Access the current child
    def Get_Current_Name(self) -> "char":
        return CurrentChild.Get_Name()
    def Get_Current_Total_Calls(self) -> "int":
        return CurrentChild.Get_Total_Calls()
    def Get_Current_Total_Time(self) -> "float":
        return CurrentChild.Get_Total_Time()

    # Access the current parent
    def Get_Current_Parent_Name(self) -> "char":
        return CurrentParent.Get_Name()
    def Get_Current_Parent_Total_Calls(self) -> "int":
        return CurrentParent.Get_Total_Calls()
    def Get_Current_Parent_Total_Time(self) -> "float":
        return CurrentParent.Get_Total_Time()

    # protected:  (we are all consenting adults here)

    self.CurrentParent: "CProfileNode" = None
    self.CurrentChild: "CProfileNode" = None

    def __init__(self, start): ...
    friend class CProfileManager


#
# The Manager for the Profile system
class CProfileManager:
    # public:  (we are all consenting adults here)
    def Start_Profile(self, name) -> None: ...
    def Stop_Profile(self) -> None: ...

    def Reset(self) -> None: ...
    def Increment_Frame_Counter(self) -> None: ...
    def Get_Frame_Count_Since_Reset(self) -> "int":
        return FrameCounter
    def Get_Time_Since_Reset(self) -> "float": ...

    def Get_Iterator(self) -> "CProfileIterator":
        return NTL_NEW CProfileIterator( Root )
    def Release_Iterator(self, iterator) -> None:
        NTL_DELETE( iterator )

    # private:  (we are all consenting adults here)
    self.Root: "CProfileNode" = None
    self.CurrentNode: "CProfileNode" = None
    self.FrameCounter: "int" = None
    self.ResetTime: "__int64" = None

# #ifdef _NTL_PROFILE_ENABLE

NTL_SPROFILE = lambda name: CProfileManager.Start_Profile(name);
NTL_EPROFILE = lambda : CProfileManager.Stop_Profile();
NTL_RPROFILE = lambda Param: { CProfileManager.Stop_Profile(); return Param; }
NTL_RPROFILE_VOID = lambda : { CProfileManager.Stop_Profile(); return; }

# #else

NTL_SPROFILE = lambda name: None
NTL_EPROFILE = lambda : None
NTL_RPROFILE = lambda Param: { return Param; }
NTL_RPROFILE_VOID = lambda : return;

# #endif


#
# ProfileSampleClass is a simple way to profile a function's scope
# Use the PROFILE macro at the start of scope to time
class CProfileSample:
    # public:  (we are all consenting adults here)
    def __init__(self, name): ...
    def __del__(self): ...
    #
    # CProfileSample( const char * name )
    # {
    # CProfileManager::Start_Profile( name );
    # }
    #
    # ~CProfileSample( void )
    # {
    # CProfileManager::Stop_Profile();
    # }

# #ifdef _DEBUG

PROFILE = lambda  name : CProfileSample __profile( name )

# #else

PROFILE = lambda  name : None

# #endif
