# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/MeshPair/interface/GenerateMapping.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/MeshPair/interface/GenerateMapping.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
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

# #ifndef GENERATE_MAPPING_INCLUDED  (preprocessor? i barely know her)
GENERATE_MAPPING_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)

cParsedXMLElement = object  # forward declaration (python: "what is a forward declaration")

tMesh*
def GenerateIdentityMapping(mesh3D): ...

void
def OptimiseMapping(mapping): ...

# #endif
