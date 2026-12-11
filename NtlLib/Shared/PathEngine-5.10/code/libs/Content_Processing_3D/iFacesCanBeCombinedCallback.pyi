# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/iFacesCanBeCombinedCallback.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/iFacesCanBeCombinedCallback.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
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
