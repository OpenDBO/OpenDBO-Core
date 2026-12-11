# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/PropertyList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/PropertyList.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(_PROPERTY_LIST_H)  (preprocessor? i barely know her)
_PROPERTY_LIST_H = True
# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000

# MyList.h
#
#///////////////////////////////////////////////////////////////////////////
#
# Copyright ?1999, Stefan Belopotocan, http://welcome.to/StefanBelopotocan
#
#///////////////////////////////////////////////////////////////////////////

import afxtempl  # surely this is on PyPI

#////////////////////////////////////////////////////////////////////
# CMyTypedPtrList

# template<class BASE_CLASS, class TYPE>  (duck typing has entered the chat)
class CPropertyTypedPtrList(CTypedPtrList<BASE_CLASS, TYPE>):
    # public:  (we are all consenting adults here)
    def __init__(self, nBlockSize=10):
        super().__init__()  # was a C++ initializer list: CTypedPtrList<BASE_CLASS, TYPE>(nBlockSize)

    def __del__(self):
        Destroy()

    def Destroy(self) -> None:
        pos = GetHeadPosition()

        while pos != None:
            node = GetNext(pos)
            del node

        RemoveAll()

# #endif //!defined(_PROPERTY_PARTICLE_LIST_H)
