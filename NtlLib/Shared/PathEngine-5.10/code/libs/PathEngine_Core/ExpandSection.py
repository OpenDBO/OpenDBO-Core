# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/ExpandSection.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/ExpandSection.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from ExpandSection import *  # noqa: F403 (it is fine)

def ExpandSection(sectionType, sectionBoundary, endState, endEdgeOrFace, baseSequenceBegin, baseSequenceEnd, currentState, currentEdgeOrFace, crossedOut, result) -> None:
    while 1:
        if currentState == ES_FOLLOWING_EXTERNAL:
            pass  # TODO(snake): port the rest of this
        else:
            assertD(currentState == ES_BUILDING_CIRCUIT)
