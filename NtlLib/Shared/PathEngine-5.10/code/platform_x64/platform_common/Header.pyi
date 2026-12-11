# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/Header.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# disable warning 'symbol truncated in debugging information'
# #pragma warning(disable : 4786)

# disable warning 'return type for 'nList_Internal::const_iterator<class cShape *>::operator ->' is 'class cShape **const  ' (ie; not a UDT or reference to a UDT.  Will produce errors if applied using infix notation)'
# #pragma warning(disable : 4284)

# disable warning 'obsolete declaration style: please use 'cMeshWithTrackedTransform<tMesh>::~cMeshWithTrackedTransform' instead'
# #pragma warning(disable : 4812)

# disable warning 'strcpy' was declared depreciated
# #pragma warning(disable : 4996)

tSigned32 = long
tUnsigned32 = unsigned long
tSigned64 = __int64
tUnsigned64 = unsigned __int64

# template <class T> tSigned32  (duck typing has entered the chat)
def SizeL(container):
    return tSigned32(container.size())
