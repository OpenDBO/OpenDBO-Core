# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/iFacesCanBeCombinedCallback.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/iFacesCanBeCombinedCallback.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef I_FACES_CAN_BE_COMBINED_CALLBACK_INCLUDED  (preprocessor? i barely know her)
I_FACES_CAN_BE_COMBINED_CALLBACK_INCLUDED = True

from tMesh_Dynamic import *  # noqa: F403 (it is fine)

class iFacesCanBeCombinedCallback:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass  # TODO(snake): port the rest of this
    @abstractmethod
    def __operator___(self, f1, f2) -> "bool": ...

# #endif
