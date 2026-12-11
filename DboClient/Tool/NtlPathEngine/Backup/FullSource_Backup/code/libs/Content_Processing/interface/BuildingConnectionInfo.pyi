# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/interface/BuildingConnectionInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/interface/BuildingConnectionInfo.h` (47 lines of C++)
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

import vector  # surely this is on PyPI
import string  # surely this is on PyPI

Interface = object  # forward declaration (python: "what is a forward declaration")
INode = object  # forward declaration (python: "what is a forward declaration")
Point3 = object  # forward declaration (python: "what is a forward declaration")

class cBuildingConnectionInfo:

    # public:  (we are all consenting adults here)

    self._nodeName: "str" = None
    self._name: "str" = None
    self._orientation: "tSigned32" = None
    tSigned32 _x, _y, _zStart, _zEnd

class cShape:
    # public:  (we are all consenting adults here)

    self._nodeName: "str" = None
    self._name: "str" = None
    self._anchorIndex: "size_t" = None
    self._coords: "list" = None

class cAnchorsAndShapes:
    # public:  (we are all consenting adults here)

    self._anchors: "list" = None
    self._shapes: "list" = None
    self._namedObstructionShapes: "list" = None
