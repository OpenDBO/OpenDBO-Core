# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh_Common/interface/PartitionedMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh_Common/interface/PartitionedMesh.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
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

# #ifndef PARTITIONED_MESH_INCLUDED  (preprocessor? i barely know her)
PARTITIONED_MESH_INCLUDED = True

# template <class tMesh>  (duck typing has entered the chat)
class cPartitionedMesh:
    self._partitioned: "tMesh" = None

    # prevent copying and assignment
    def __init__(self, cPartitionedMesh): ...
    self.operator = (const cPartitionedMesh&)

    # public:  (we are all consenting adults here)

    def __init__(self, sourceMesh):
        pass  # TODO(snake): port the rest of this



# #endif
