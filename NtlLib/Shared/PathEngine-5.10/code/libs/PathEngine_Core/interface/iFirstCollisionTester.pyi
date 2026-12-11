# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/iFirstCollisionTester.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/iFirstCollisionTester.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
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

# #ifndef CORE_FIRST_COLLISION_TESTER_INCLUDED  (preprocessor? i barely know her)
CORE_FIRST_COLLISION_TESTER_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)

cElementCollisionInfo = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")
class iFirstCollisionTester:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass  # TODO(snake): port the rest of this

    @abstractmethod
    def firstCollision(self, qc, startF, line, info) -> None: ...

# #endif
