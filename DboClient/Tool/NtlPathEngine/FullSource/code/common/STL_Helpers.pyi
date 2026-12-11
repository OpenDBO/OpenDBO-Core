# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/common/STL_Helpers.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/common/STL_Helpers.h` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef STL_HELPERS_INCLUDED  (preprocessor? i barely know her)
STL_HELPERS_INCLUDED = True

from common.STL.algorithm import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class T, class T2> void  (duck typing has entered the chat)
def Fill(container, value):
    std.fill(container.begin(),container.end(),value)

# template <class T, class T2> bool  (duck typing has entered the chat)
def Contains(container, value):
    return std.find(container.begin(),container.end(),value)!=container.end()

# template <class T> void  (duck typing has entered the chat)
def ShrinkToFit(container):
    if container.capacity() != container.size():
        T(container).swap(container)
# template <class T> void  (duck typing has entered the chat)
def ShrinkToFit_Compound(container):
    T(container).swap(container)
# template <class T> void  (duck typing has entered the chat)
def CompletelyClear(container):
    if container.capacity() != 0:
        T().swap(container)

# template <class T> T*  (duck typing has entered the chat)
def VectorBuffer(v):
    if v.empty():
        return 0
    return &v.front()
# template <class T> const T*  (duck typing has entered the chat)
def VectorBuffer(v):
    if v.empty():
        return 0
    return &v.front()

#... not currently used
#template <class T> tSigned32
#FindInVector(const T& v, const T& value)
#{
#    tSigned32 i;
#    for(i = 0; i != SizeL(v); ++i)
#    {
#        if(v[i] == value)
#        {
#            return i;
#        }
#    }
#    return -1;
#}

# #endif
