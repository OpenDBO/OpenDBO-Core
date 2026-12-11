# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/LoadAnchorsAndShapesSet.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/LoadAnchorsAndShapesSet.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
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
