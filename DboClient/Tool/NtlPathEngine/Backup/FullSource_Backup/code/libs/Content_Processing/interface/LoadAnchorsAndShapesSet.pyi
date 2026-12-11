# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/interface/LoadAnchorsAndShapesSet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/interface/LoadAnchorsAndShapesSet.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef LOAD_ANCHORS_AND_SHAPES_SET_INCLUDED  (preprocessor? i barely know her)
LOAD_ANCHORS_AND_SHAPES_SET_INCLUDED = True

from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

iAnchorsAndPinnedShapes = object  # forward declaration (python: "what is a forward declaration")
iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")

class cAnchorsAndShapesSetLoader(iXMLHandler):
    list _result

    # public:  (we are all consenting adults here)

    def __del__(self): ...

    def size(self) -> "tSigned32":
        return SizeL(_result)
    def __operator__5b_5d__(self, i) -> "iAnchorsAndPinnedShapes":
        return _result[i]

    # iXMLHandler

    def element(self, el, attr) -> "iXMLHandler": ...

# #endif
