# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/CombinedCostCalculator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/CombinedCostCalculator.h` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef COMBINED_COST_CALCULATOR_INCLUDED  (preprocessor? i barely know her)
COMBINED_COST_CALCULATOR_INCLUDED = True

from libs.PathEngine_Core.interface.iMovementCostCalculator import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.ShapesCostCalculator.h_...._should_not_be_included_here__as_is_not_directly_required import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class T1, class T2>  (duck typing has entered the chat)
class cCombinedCostCalculator(iMovementCostCalculator):
    self._b1: "T1" = None
    const list* _b2Vector

    # public:  (we are all consenting adults here)

    def __init__(self):
        clear()

    def clear(self) -> None:
        _b1 = 0
        _b2Vector = 0

    def empty(self) -> "bool":
        return _b1 == 0 and _b2Vector == 0

    def setTarget1(self, b1) -> None:
        assertD(_b1 == 0)
        _b1 = b1
    def setTarget2Vector(self, b2Vector) -> None:
        assertD(_b2Vector == 0)
        _b2Vector = b2Vector

    # iMovementCostCalculator

    def calculate(self, qc, from, to, blocked) -> "float":
        result = 0.
        if _b1:
            result += _b1.calculate(qc, from, to, blocked)
            if blocked:
                return 0.
        if _b2Vector:
            i: "tSigned32" = None
            for i in range(0, SizeL(*_b2Vector)):
                result += (*_b2Vector)[i].calculate(qc, from, to, blocked)
                if blocked:
                    return 0.
        return result

# #endif
