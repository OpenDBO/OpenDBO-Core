# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ExpandSection.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ExpandSection.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
