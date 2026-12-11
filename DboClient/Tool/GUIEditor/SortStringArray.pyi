# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/SortStringArray.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/SortStringArray.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SortStringArray.h: Schnittstelle f? die Klasse CSortStringArray.
#
#////////////////////////////////////////////////////////////////////

# #if !defined __SORTSTRINGARRAY_H__  (preprocessor? i barely know her)
__SORTSTRINGARRAY_H__ = True

# #if _MSC_VER >= 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER >= 1000

class CSortStringArray(CStringArray):
    # public:  (we are all consenting adults here)
    def Sort(self) -> None: ...
    # private:  (we are all consenting adults here)
    def CompareAndSwap(self, pos) -> "BOOL": ...


# #endif // !defined(AFX_SORTSTRINGARRAY_H__64C6B322_B44E_11D2_955E_204C4F4F5020__INCLUDED_)
