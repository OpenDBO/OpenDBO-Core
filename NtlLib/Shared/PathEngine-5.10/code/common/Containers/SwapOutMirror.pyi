# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/Containers/SwapOutMirror.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/Containers/SwapOutMirror.h` (224 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

# #ifndef SWAP_OUT_MIRROR_INCLUDED  (preprocessor? i barely know her)
SWAP_OUT_MIRROR_INCLUDED = True

from i_SwapOutSubscriber import *  # noqa: F403 (it is fine)
from SwapOut import *  # noqa: F403 (it is fine)
from common.Containers.ReplacementList import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cSwapOutPublisher:
    cList_NoSize<iSwapOutSubscriber*> _subscribers
    self._currentSize: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        _currentSize = 0
    def __del__(self):
        assertD(_subscribers.empty())
        assertD(_currentSize == 0)

    def addSubscriber(self, ptr) -> "cList_NoSize<iSwapOutSubscriber*>.iterator":
        i: "tSigned32" = None
        for i in range(0, _currentSize):
            ptr.pushBack()
        _subscribers.push_front(ptr)
        return _subscribers.begin()

    def swapOut(self, index) -> None:
        cList_NoSize<iSwapOutSubscriber*>.iterator i
        for i in range(_subscribers.begin(), _subscribers.end()):
            (*i).swapOut(index)
        _currentSize -= 1
    def pushBack(self) -> None:
        cList_NoSize<iSwapOutSubscriber*>.iterator i
        for i in range(_subscribers.begin(), _subscribers.end()):
            (*i).pushBack()
        _currentSize += 1


# template <class T>  (duck typing has entered the chat)
class cPointerSwapOutHandler(iSwapOutSubscriber):
    list& _vector

    # public:  (we are all consenting adults here)

    def __init__(self, vector):
        def _vector(self, vector):
            pass  # TODO(snake): port the rest of this

    # iSwapOutSubscriber

    def swapOut(self, index) -> None:
        del _vector[index]
        SwapOut(_vector, index)
    def pushBack(self) -> None:
        _vector.push_back(0)

# template <class T>  (duck typing has entered the chat)
class cPointerSwapOutMirror:
    list _vector
    cList_NoSize<iSwapOutSubscriber*>.iterator _node

    # public:  (we are all consenting adults here)

    def __init__(self, publisher):
        handler = cPointerSwapOutHandler<T>(_vector)
        _node = publisher.addSubscriber(handler)
    def __del__(self):
        handler = *_node
        while not _vector.empty():
            handler.swapOut(_vector.size() - 1)
        _node.erase()
        del handler

    def __operator__5b_5d__(self, index) -> "T":
        return _vector[index]
    def __operator__5b_5d__(self, index) -> "T*const":
        return _vector[index]
    def size(self) -> "tSigned32":
        return _vector.size()

class cCheckedIndexSwapOutMirror(iSwapOutSubscriber):
    self._vector: "list" = None
    cList_NoSize<iSwapOutSubscriber*>.iterator _node

    # public:  (we are all consenting adults here)

    def __init__(self, publisher):
        _node = publisher.addSubscriber(self)
    def __del__(self):
        _node.erase()
        i: "tSigned32" = None
        for i in range(0, SizeL(_vector)):
            assertD(_vector[i] == -1)

    def __operator__5b_5d__(self, index) -> "tSigned32":
        return _vector[index]
    def __operator__5b_5d__(self, index) -> "tSigned32":
        return _vector[index]
    def size(self) -> "tSigned32":
        return SizeL(_vector)

    # iSwapOutSubscriber

    def swapOut(self, index) -> None:
        assertD(_vector[index] == -1)
        SwapOut(_vector, index)
    def pushBack(self) -> None:
        _vector.push_back(-1)

# template <class T, T initialiseTo>  (duck typing has entered the chat)
class cSwapOutMirror(iSwapOutSubscriber):
    self._vector: "list" = None
    cList_NoSize<iSwapOutSubscriber*>.iterator _node

    # public:  (we are all consenting adults here)

    def __init__(self, publisher):
        _node = publisher.addSubscriber(self)
    def __del__(self):
        _node.erase()

    def __operator__5b_5d__(self, index) -> "T":
        return _vector[index]
    def __operator__5b_5d__(self, index) -> "T":
        return _vector[index]
    def size(self) -> "tSigned32":
        return _vector.size()

    # iSwapOutSubscriber

    def swapOut(self, index) -> None:
        SwapOut(_vector, index)
    def pushBack(self) -> None:
        # COMPILERBUG? VC6
        #_vector.push_back(initialiseTo); <- wont accept this
        toPushBack = initialiseTo
        _vector.push_back(toPushBack)

# #endif
