# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/ProcessVerticalFaces.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/ProcessVerticalFaces.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef CONTENT_PROCESSING_3D__PROCESS_VERTICAL_FACES_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D__PROCESS_VERTICAL_FACES_INCLUDED = True

from tMesh_Dynamic_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cBSPVertices = object  # forward declaration (python: "what is a forward declaration")
cPlane = object  # forward declaration (python: "what is a forward declaration")
iProgressCallBack = object  # forward declaration (python: "what is a forward declaration")
cDynamicFraction = object  # forward declaration (python: "what is a forward declaration")

bool
def IsVertical(f, splitters): ...

void
def GetVerticalFaceConnections(f, e1, e2): ...

# assumes that downware facing faces have been removed
# (or at least disconnected)
void
def ProcessVerticalFaces(vertices, mesh, splitters, projectionTypes, maxStepHeight, progressCallBack): ...

# #endif
