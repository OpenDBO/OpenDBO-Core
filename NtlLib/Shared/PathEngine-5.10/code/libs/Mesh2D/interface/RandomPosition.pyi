# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/interface/RandomPosition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/interface/RandomPosition.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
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

from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)

iRandomSequence = object  # forward declaration (python: "what is a forward declaration")

cInternalPosition
def RandomPosition(mesh, internalFacesInMesh, randomSequence, tries): ...

cInternalPosition
def RandomPosition(mesh, internalFacesInMesh, randomSequence): ...
