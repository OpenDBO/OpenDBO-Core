# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/ImportAnchorsAndShapes_Maya.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/ImportAnchorsAndShapes_Maya.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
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
