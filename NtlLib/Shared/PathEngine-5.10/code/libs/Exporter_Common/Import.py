# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Exporter_Common/Import.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Exporter_Common/Import.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.Import import *  # noqa: F403 (it is fine)
from Mesh3DWrapper import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cMesh import *  # noqa: F403 (it is fine)

iFaceVertexMesh*
def ConstructMesh3DWrapper(meshI):
    mesh = cMesh(meshI)
    return cMesh3DWrapper(mesh.ref3D(), mesh.getSurfaceTypesVector(), mesh.getSectionIDsVector(), mesh.getUserDataVector() )
