# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/ConnectBoundaries.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/ConnectBoundaries.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef CONTENT_PROCESSING_3D__CONNECT_BOUNDARIES_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D__CONNECT_BOUNDARIES_INCLUDED = True

from tMesh_Dynamic_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cBSPVertices = object  # forward declaration (python: "what is a forward declaration")
cPlane = object  # forward declaration (python: "what is a forward declaration")
iProgressCallBack = object  # forward declaration (python: "what is a forward declaration")

bool
def ConnectBoundaries(vertices, mesh, splitters, progressCallBack): ...

# #endif
