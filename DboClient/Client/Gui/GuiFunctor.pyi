# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GuiFunctor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GuiFunctor.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: GuiFunctor.h
# Desc: Gui Utility
#
# 2006.09.11 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_FUNCTOR_H__  (preprocessor? i barely know her)
__GUI_FUNCTOR_H__ = True

CPos = object  # forward declaration (python: "what is a forward declaration")

BASIC_STAT_COLOR = RGB( 255, 255, 255 )
GOOD_STAT_COLOR = RGB( 0, 255, 0 )
BAD_STAT_COLOR = RGB( 255, 0, 0 )

class CGuiFunctor:
    # public:  (we are all consenting adults here)
    #! Enumuration
    class DECISION(IntEnum):
        BIG_IS_GOOD = auto()
        SMALL_IS_GOOD = auto()

    #! Destructor
    def __del__(self, arg1):
        pass

    #! Access
    def GetInstance(self, arg1) -> "CGuiFunctor":
        instance: "CGuiFunctor" = None
        return &instance

    #! Functions
    def Calc3DPosTo2D(self, v3DPos, fHeight, vOffset, pResPos) -> "RwBool": ...

    def GetDistanceFromAvatar(self, vDestPos) -> "RwReal": ...
    def GetDistanceFromCamera(self, vDestPos) -> "RwReal": ...

    def ColorDecision(self, uiBase, uiLast, eDecision=BIG_IS_GOOD, uiBasicColor=BASIC_STAT_COLOR, uiGoodColor=GOOD_STAT_COLOR, uiBadColor=BAD_STAT_COLOR) -> "RwUInt32": ...
    def ColorDecisionF(self, fBase, fLast, eDecision=BIG_IS_GOOD, uiBasicColor=BASIC_STAT_COLOR, uiGoodColor=GOOD_STAT_COLOR, uiBadColor=BAD_STAT_COLOR) -> "RwUInt32": ...

    # private:  (we are all consenting adults here)
    def __init__(self, arg1):
        pass

def GetGuiFuntor(arg0) -> "CGuiFunctor":
    return CGuiFunctor.GetInstance()

# #endif//__GUI_FUNCTOR_H__
