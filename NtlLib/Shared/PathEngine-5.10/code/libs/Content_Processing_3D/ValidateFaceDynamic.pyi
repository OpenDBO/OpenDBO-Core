# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/ValidateFaceDynamic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/ValidateFaceDynamic.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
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

# #ifdef ASSERTIONS_ON  (preprocessor? i barely know her)
# #ifndef CONTENT_PROCESSING_3D__VALIDATE_FACE_DYNAMIC_INCLUDED
CONTENT_PROCESSING_3D__VALIDATE_FACE_DYNAMIC_INCLUDED = True

from tMesh_Dynamic_Iterators import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cBSPVertices = object  # forward declaration (python: "what is a forward declaration")
cPlane = object  # forward declaration (python: "what is a forward declaration")

bool
def ValidateFaceDynamic(vertices, f): ...

bool
def ValidateFaceDynamic(vertices, splitter, f): ...

bool
def ValidateFaceDynamic_Ground(vertices, f): ...

# #endif
# #endif
