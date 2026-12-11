# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/DrawMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/DrawMesh.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef DRAWMESH_INCLUDED  (preprocessor? i barely know her)
DRAWMESH_INCLUDED = True

from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D_Iterators import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)

iGraphicsInterface = object  # forward declaration (python: "what is a forward declaration")
cMeshTraversal = object  # forward declaration (python: "what is a forward declaration")
iRenderGeometry = object  # forward declaration (python: "what is a forward declaration")
cTranslationToOverlapped = object  # forward declaration (python: "what is a forward declaration")
cCircuitElement = object  # forward declaration (python: "what is a forward declaration")

void
def DrawLineOnGround(gip, f, line, spinThroughSide): ...

def DrawInternalEdgesOnOverlapped(gip, mesh) -> None: ...

def DrawMeshCut(cut, gip, translation) -> None: ...
def DrawMeshCutSequence(cut_sequence, gip, translation) -> None: ...
def DrawMeshCircuits(circuits, gip, translation) -> None: ...

# #endif
