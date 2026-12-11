# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/interface/ExtractConnectingEdgeAndTerrainPortalInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/interface/ExtractConnectingEdgeAndTerrainPortalInfo.h` (22 lines of C++)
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
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from common.STL.vector import *  # noqa: F403 (it is fine)

iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")

void
def ExtractConnectingEdgeAndTerrainPortalInfo(ground, connectingEdgeVertices, connectingEdgeResolveRanges, terrainPortalInfo): ...
