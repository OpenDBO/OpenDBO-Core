# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/interface/LoadCircuits_XML.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/interface/LoadCircuits_XML.h` (26 lines of C++)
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
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef MESH2D_LOAD_CIRCUITS_XML_INCLUDED  (preprocessor? i barely know her)
MESH2D_LOAD_CIRCUITS_XML_INCLUDED = True

from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)

iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")

void
def LoadCutSequence_XML(mesh, is, sequence): ...

void
def LoadCircuits_XML(mesh, is, circuits): ...

# #endif
