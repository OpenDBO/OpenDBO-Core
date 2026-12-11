# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/DrawShapes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/DrawShapes.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef DRAW_SHAPES_INCLUDED  (preprocessor? i barely know her)
DRAW_SHAPES_INCLUDED = True

cLocalisedConvexShapeSet = object  # forward declaration (python: "what is a forward declaration")
iGraphicsInterface = object  # forward declaration (python: "what is a forward declaration")
cTranslationToOverlapped = object  # forward declaration (python: "what is a forward declaration")

void
def DrawShapes(shapes, gip, translation): ...

# #endif
