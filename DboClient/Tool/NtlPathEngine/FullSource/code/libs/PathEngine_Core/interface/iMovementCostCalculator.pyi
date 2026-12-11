# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/iMovementCostCalculator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/iMovementCostCalculator.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef I_MOVEMENT_COST_CALCULATOR_INCLUDED  (preprocessor? i barely know her)
I_MOVEMENT_COST_CALCULATOR_INCLUDED = True

from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)

cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cInternalPosition = object  # forward declaration (python: "what is a forward declaration")

class iMovementCostCalculator:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def calculate(self, qc, from, to, blocked) -> "float": ...

# #endif
