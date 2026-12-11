# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Containers/LazyPointerVector.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Containers/LazyPointerVector.h` (129 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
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

# #ifndef LAZY_POINTER_VECTOR_INCLUDED  (preprocessor? i barely know her)
LAZY_POINTER_VECTOR_INCLUDED = True

from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class T>  (duck typing has entered the chat)
class cLazyPointerVector:
    list _vector

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    #... would be nice to manage object deletion, but introducies dependencies on destructors
    #    ~cLazyPointerVector()
    #    {
    #        tSigned32 i;
    #        for(i = 0; i < _vector.size(); ++i)
    #        {
    #            delete _vector[i];
    #        }
    #    }
    def __del__(self):
        i: "tSigned32" = None
        for i in range(0, SizeL(_vector)):
            assertD(_vector[i] == 0)

    void
    def deleteAll(self):
        i: "tSigned32" = None
        for i in range(0, SizeL(_vector)):
            del _vector[i]
            _vector[i] = 0

    def set(self, index, value) -> None:
        if index >= SizeL(_vector):
            if value == 0:
                return
            _vector.resize(index + 1, 0)
        del _vector[index]
        _vector[index] = value

    def __operator__5b_5d__(self, index) -> "T":
        if index >= SizeL(_vector):
            return 0
        return _vector[index]
    def size(self) -> "tSigned32":
        return _vector.size()

#template <class T>
#class cLazyHandleVector
#{
#    std::vector<cHandle<T> > _vector;
#
#public:
#
#    void
#    zeroAll()
#    {
#        tSigned32 i;
#        for(i = 0; i < _vector.size(); ++i)
#        {
#            _vector[i] = 0;
#        }
#    }
#
#    void set(tSigned32 index, cHandle<T> value)
#    {
#        if(index >= _vector.size())
#        {
#            if(value == 0)
#            {
#                return;
#            }
#            _vector.resize(index + 1, 0);
#        }
#        _vector[index] = value;
#    }
#
#    cHandle<T> operator[](tSigned32 index) const
#    {
#        if(index >= _vector.size())
#        {
#            return 0;
#        }
#        return _vector[index];
#    }
#    tSigned32 size() const
#    {
#        return _vector.size();
#    }
#};

# #endif
