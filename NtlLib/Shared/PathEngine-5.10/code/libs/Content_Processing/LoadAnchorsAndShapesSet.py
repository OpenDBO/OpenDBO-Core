# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/LoadAnchorsAndShapesSet.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/LoadAnchorsAndShapesSet.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.LoadAnchorsAndShapesSet import *  # noqa: F403 (it is fine)
from interface.AnchorsAndPinnedShapes import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.XMLInputStreamToHandler import *  # noqa: F403 (it is fine)
from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from common.CLib.string import *  # noqa: F403 (it is fine)

def __del__(self):
    i: "tSigned32" = None
    for i in range(0, SizeL(_result)):
        del _result[i]

iXMLHandler*
def element(self, el, attr):
    if strcmp(el, "anchorsAndPinnedShapes") == 0:
        m = cAnchorsAndPinnedShapes
        _result.push_back(m)
        return m
    return 0
