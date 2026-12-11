# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ExpansionPieceSplitter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ExpansionPieceSplitter.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef EXPANSION_PIECE_SPLITTER_INCLUDED  (preprocessor? i barely know her)
EXPANSION_PIECE_SPLITTER_INCLUDED = True

from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cCircuitElement = object  # forward declaration (python: "what is a forward declaration")

class cExpansionPieceSplitter:
    def lookupInFace(self, fIndex, element) -> "tSigned32": ...
    def add(self, element) -> None: ...

    # public:  (we are all consenting adults here)

    list > _lookup

    def __init__(self, facesInMesh): ...
    def __del__(self): ...

    def getElementsInFacesCrossed(self, testElement, result) -> None: ...

    def splitExisting(self, toSplit, faceIndex, splitLine) -> None: ...

    def addSequence(self, element) -> None: ...

    def stripElement(self, toStrip) -> None: ...
    def stripChain(self, midElement, first, last) -> None: ...

    def isValid(self) -> "bool": ...

# #endif
