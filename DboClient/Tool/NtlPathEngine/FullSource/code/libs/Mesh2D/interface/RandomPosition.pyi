# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/interface/RandomPosition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/interface/RandomPosition.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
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
