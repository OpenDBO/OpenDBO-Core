# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/ConnectionsLoader.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/ConnectionsLoader.cpp` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from ConnectionsLoader import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.OffMeshConnections import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.Mesh2DPersistence import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)

iXMLHandler*
def element(self, el, attributes):
    if getDepth() == 0:
        if strcmp(el, "endPoints") == 0:
            _loadingEndPoints = True
            return self
        if strcmp(el, "connections") == 0:
            _loadingEndPoints = False
            return self
        return 0
    if _loadingEndPoints and strcmp(el, "endPoint") == 0:
        value = GetValueForAttribute(attributes, "position")
        position = PositionFromString(_mesh, value)
        _loadInto.addEndPoint(position)
        return 0
    if not _loadingEndPoints and strcmp(el, "connection") == 0:
        tSigned32 from, to, penalty
        from = ValueAsLong(attributes, "from")
        to = ValueAsLong(attributes, "to")
        penalty = ValueAsLong(attributes, "penalty")
        _loadInto.addConnection(from, to, penalty)
        return 0
    return 0
