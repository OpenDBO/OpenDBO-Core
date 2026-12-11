# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/SaveAnchorsAndPinnedShapes.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/SaveAnchorsAndPinnedShapes.cpp` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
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
from SaveAnchorsAndPinnedShapes import *  # noqa: F403 (it is fine)
from platform_common.FloatPersistence import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)

void
def SaveAnchorsAndPinnedShapes(toSave, xos):
    xos.openElement("anchorsAndPinnedShapes")
    if toSave.numberOfAnchors() == 0:
        xos.closeElement("anchorsAndPinnedShapes")
        return
    xos.openElement("anchors")
    i: "tSigned32" = None
    for i in range(0, toSave.numberOfAnchors()):
        xos.openElement("anchor")
        if toSave.anchor_Name(i)[0]:
            xos.addAttribute("name", toSave.anchor_Name(i))
            tSigned32 x, y
            float zStart, zEnd
            toSave.anchor_HorizontalPosition(i, x, y)
            toSave.anchor_VerticalRange(i, zStart, zEnd)
            xos.addAttribute("x", x)
            xos.addAttribute("y", y)
                persistent = FloatToPersistent(zStart)
                xos.addAttribute("zStart", persistent.c_str())
                persistent = FloatToPersistent(zEnd)
                xos.addAttribute("zEnd", persistent.c_str())
        xos.addAttribute("orientation", toSave.anchor_Orientation(i))
        assertC(PE_AnchorAttribute_Top == 0)
        if toSave.anchor_Attribute(i, PE_AnchorAttribute_ResolvesToTerrain) != 0:
            xos.addAttribute("_resolvesToTerrain", toSave.anchor_Attribute(i, PE_AnchorAttribute_ResolvesToTerrain))
        xos.closeElement("anchor")
    xos.closeElement("anchors")

    if toSave.numberOfPinnedShapes():
        xos.openElement("pinnedShapes")
        for i in range(0, toSave.numberOfPinnedShapes()):
            xos.openElement("pinnedShape")
            if toSave.pinnedShape_Name(i)[0]:
                xos.addAttribute("name", toSave.pinnedShape_Name(i))
            xos.addAttribute("anchorIndex", toSave.pinnedShape_AnchorIndex(i))
                oss: "std.ostringstream" = None
                j: "tSigned32" = None
                for j in range(0, toSave.pinnedShape_NumberOfVertices(i)):
                    if j:
                        oss << ','
                    tSigned32 x, y
                    toSave.pinnedShape_Vertex(i, j, x, y)
                    oss << x << ',' << y
                xos.addAttribute("vertices", oss.str().c_str())
            assertC(PE_PinnedShapeAttribute_Top == 0)
            if toSave.pinnedShape_Attribute(i, PE_PinnedShapeAttribute_Type) != PE_PinnedShapeType_BurntIn:
                xos.addAttribute("_type", toSave.pinnedShape_Attribute(i, PE_PinnedShapeAttribute_Type))
            xos.closeElement("pinnedShape")
        xos.closeElement("pinnedShapes")
    xos.closeElement("anchorsAndPinnedShapes")
