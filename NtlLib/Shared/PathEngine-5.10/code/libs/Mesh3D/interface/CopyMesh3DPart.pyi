# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh3D/interface/CopyMesh3DPart.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh3D/interface/CopyMesh3DPart.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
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

from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class T> class cCollapsedVectorVector  (duck typing has entered the chat)

void
def CopyMesh3DPart(mesh3D, subsetsLookup, subsetIndex, mesh3DResult, faceRemap): ...

void
def AddFaceToCopiedMesh3DPart(mesh3D, fIndex, mesh3DResult, faceRemap): ...

cMeshElement<tMesh_3D>
def TranslateToCopiedMesh3DPart(toTranslate, faceRemap, originalMesh, part): ...
