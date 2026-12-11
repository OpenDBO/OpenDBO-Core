# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/ImportAnchorsAndShapes_Maya.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/ImportAnchorsAndShapes_Maya.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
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

iAnchorsAndPinnedShapes = object  # forward declaration (python: "what is a forward declaration")
MObject = object  # forward declaration (python: "what is a forward declaration")

void
def ImportAnchorsAndShapes_Maya(anchorsAndShapes, scale, linkUnder, anchorDirectionIndicatorLength): ...
