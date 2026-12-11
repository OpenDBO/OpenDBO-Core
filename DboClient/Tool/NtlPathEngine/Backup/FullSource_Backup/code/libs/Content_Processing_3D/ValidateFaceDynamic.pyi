# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/ValidateFaceDynamic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/ValidateFaceDynamic.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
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
