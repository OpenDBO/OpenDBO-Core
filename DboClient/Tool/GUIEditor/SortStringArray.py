# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/SortStringArray.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/SortStringArray.cpp` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SortStringArray.cpp: Implementierung der Klasse CSortStringArray.
#
#////////////////////////////////////////////////////////////////////

from stdafx import *  # noqa: F403 (it is fine)
from SortStringArray import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
# #undef THIS_FILE
THIS_FILE = __FILE__
new = DEBUG_NEW
# #endif

#////////////////////////////////////////////////////////////////////
# Konstruktion/Destruktion
#////////////////////////////////////////////////////////////////////

def Sort(self) -> None:
    bNotDone = True
    while bNotDone:
        { bNotDone = False
    for pos in range(0, GetUpperBound()):
        bNotDone |= CompareAndSwap(pos)
def CompareAndSwap(self, pos) -> "BOOL":
    temp: "CString" = None
    posFirst = pos
    posNext = pos + 1
    if GetAt(posFirst).CompareNoCase(GetAt(posNext)) > 0:
        temp = GetAt(posFirst)
        SetAt(posFirst, GetAt(posNext))
        SetAt(posNext, temp)
        return True

    return False
