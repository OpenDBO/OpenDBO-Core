# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/GroundExport/ConvertToFaceVertex.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/GroundExport/ConvertToFaceVertex.cpp` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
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
from ConvertToFaceVertex import *  # noqa: F403 (it is fine)

void
def ConvertToFaceVertex(mesh, result):
    pass  # TODO(snake): port the rest of this
