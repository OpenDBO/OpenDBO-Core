# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/FormatVersionString.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/FormatVersionString.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from FormatVersionString import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from common.CLib.stdlib import *  # noqa: F403 (it is fine)

str
def FormatVersionString(pathEngine):
    tSigned32 major, minor, internal
    pathEngine.getReleaseNumbers(major, minor, internal)
    formattedVersionNumber = [None] * 50  # was char[50]
    if internal != 0:
        sprintf(formattedVersionNumber, "%i.%02i.%02i", major, minor, internal)
    else:
        sprintf(formattedVersionNumber, "%i.%02i", major, minor)
    return str(formattedVersionNumber)
