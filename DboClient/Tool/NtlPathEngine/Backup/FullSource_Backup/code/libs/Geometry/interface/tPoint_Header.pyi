# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/tPoint_Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/tPoint_Header.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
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

from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)

cPointTraits = object  # forward declaration (python: "what is a forward declaration")

# #ifdef RANGE_CHECKING  (preprocessor? i barely know her)

# template <class T> class cCheckedPoint2  (duck typing has entered the chat)
tPoint = cCheckedPoint2<cPointTraits>

# #else

# template <class T> class cUncheckedPoint2  (duck typing has entered the chat)
tPoint = cUncheckedPoint2<cPointTraits>

# #endif

def Length(vector) -> "tSigned32": ...
def Length_AsDouble(vector) -> "double": ...
def SetLength(vector, new_length) -> None: ...

def Side_Vectors(base, test) -> "eSide": ...
def Direction_Vectors(base, test) -> "eDirection": ...
