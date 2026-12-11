# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/SidesForSplit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/SidesForSplit.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef CONTENT_PROCESSING_3D__SIDES_FOR_SPLIT_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D__SIDES_FOR_SPLIT_INCLUDED = True

from common.STL.vector import *  # noqa: F403 (it is fine)

cBSPVertices = object  # forward declaration (python: "what is a forward declaration")
cBSP3DOperand = object  # forward declaration (python: "what is a forward declaration")
cPlane = object  # forward declaration (python: "what is a forward declaration")
cBitVector = object  # forward declaration (python: "what is a forward declaration")

void
def SidesForSplit(vertices, operands, splitPlane, resultBuffer): ...

# #endif
