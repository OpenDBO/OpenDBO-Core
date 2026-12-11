# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/LineCollidesWithTriangle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/LineCollidesWithTriangle.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef LINE_COLLIDES_WITH_TRIANGLE_INCLUDED  (preprocessor? i barely know her)
LINE_COLLIDES_WITH_TRIANGLE_INCLUDED = True

from PlueckerLine import *  # noqa: F403 (it is fine)

class nLineCollidesWithTriangle:  # namespace (namespaces are just classes if you squint)

    class cLinePreprocess:
        # public:  (we are all consenting adults here)

        def __init__(self):
            pass  # TODO(snake): port the rest of this
        def __init__(self, start, end): ...

        cVector3F start, end
        self.pLine: "cPlueckerLine" = None

    class cTriPreprocess:
        # public:  (we are all consenting adults here)

        def __init__(self):
            pass  # TODO(snake): port the rest of this
        def __init__(self, v1, v2, v3): ...

        #... just for checking
        cVector3F v1, v2, v3

        cVector3F origin, normal
        cPlueckerLine edge1, edge2, edge3

    def infiniteLineCollides(tri, line) -> "bool": ...
    def lineCrossesPlane(tri, line) -> "bool": ...

    def lineCollidesWithTriangle(tri, line) -> "bool": ...
    def rayCollidesWithTriangle(tri, line, fractionAlong) -> "bool": ...


# #endif
