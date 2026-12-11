# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/ConnectEdgePairs.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/ConnectEdgePairs.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef CONTENT_PROCESSING_3D__CONNECT_EDGE_PAIRS_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D__CONNECT_EDGE_PAIRS_INCLUDED = True

from tMesh_Dynamic_Header import *  # noqa: F403 (it is fine)

cBSPVertices = object  # forward declaration (python: "what is a forward declaration")
iProgressCallBack = object  # forward declaration (python: "what is a forward declaration")

void
def ConnectEdgePairs(vertices, mesh, progressCallBack): ...

# #endif
