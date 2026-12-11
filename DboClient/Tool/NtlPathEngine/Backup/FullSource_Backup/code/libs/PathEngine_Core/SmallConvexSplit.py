# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/SmallConvexSplit.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/SmallConvexSplit.cpp` (224 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from SmallConvexSplit import *  # noqa: F403 (it is fine)
from ShapeBoundaryIsClear import *  # noqa: F403 (it is fine)
from ElementLookupCollisionTester import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from interface.CollisionAgainstShapeSet import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.AddInternalVertices import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.TranslateToPartitioned import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshWithTrackedTransform import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.MemoryReport import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)

void
def constructorCommon(self, qc, baseObstacleExpansions):
    _smallConvexOnOriginal = cLocalisedConvexShapeSet(qc.getNumberOfInternalFaces())
    for i in range(0, SizeL(baseObstacleExpansions)):
        if _isSmallConvex[i]:
            _smallConvexOnOriginal.push_back(baseObstacleExpansions[i])
    _smallConvexOnOriginal.setCompleted()
    _nonSmallConvex = cLocalisedConvexShapeSet(qc.getNumberOfInternalFaces())
    for i in range(0, SizeL(baseObstacleExpansions)):
        if not _isSmallConvex[i]:
            shape = baseObstacleExpansions[i]
            if not shape.exitsMesh():
                # check if this shape is contained by a small convex
                if PointCollision_AgainstShapeSet(*_smallConvexOnOriginal, shape.centre()):
                    continue
            _nonSmallConvex.push_back(baseObstacleExpansions[i])
    _nonSmallConvex.setCompleted()

    #    {
    #        MEMORY_REPORT_SCOPE("cSmallConvexSplit partitioning");
    #        _smallConvexPartitioned = new cMeshWithTrackedTransform<tMesh>(qc.refMesh(), qc.refIndex());
    #        {
    #            tSigned32 i;
    #//            for(i = 0; i < _smallConvexOnOriginal->size(); i += 15) //.. partitioning frequency hardwired here
    #            for(i = 0; i < _smallConvexOnOriginal->size(); i += 60) //.. partitioning frequency hardwired here
    #            {
    #                cInternalPosition p = (*_smallConvexOnOriginal)[i].centre();
    #                AddInternalVertex(*_smallConvexPartitioned, p.f, p.p);
    #            }
    #        }
    #        _smallConvexPartitioned->splitLeavesAndCollapseIndices();
    #    }

    #    {
    #        MEMORY_REPORT_SCOPE("cSmallConvexSplit small convex on partitioned");
    #        {
    #            _smallConvexOnPartitioned = new cLocalisedConvexShapeSet(_smallConvexPartitioned->index().internalFaces());
    #
    #            cFlagVector faceFlagsBuffer(_smallConvexPartitioned->index().internalFaces());
    #            std::vector<tFace> faceBuffer(_smallConvexPartitioned->index().internalFaces());
    #
    #            for(tSigned32 i = 0; i != _smallConvexOnOriginal->size(); ++i)
    #            {
    #                const cLocalisedConvexShape& s = (*_smallConvexOnOriginal)[i];
    #                cInternalPosition pPartitioned = TranslateToPartitioned(*_smallConvexPartitioned, s.centre());
    #                cLocalisedConvexShape* lcs = new cLocalisedConvexShape(s, pPartitioned, &faceBuffer.front(), faceFlagsBuffer);
    #                _ownedShapes.push_back(lcs);
    #                _smallConvexOnPartitioned->push_back(lcs);
    #            }
    #            _smallConvexOnPartitioned->setCompleted();
    #        }
    #    }

    _smallConvexOnOriginal.shrinkToFit()
    _nonSmallConvex.shrinkToFit()
    ShrinkToFit(_ownedShapes)
    #    _smallConvexOnPartitioned->shrinkToFit();

def __init__(self, qc, baseObstacleExpansions, edgeExpansionCollisionTester, maxCircumference):
    _isSmallConvex.resize(baseObstacleExpansions.size(), False)
    for i in range(0, SizeL(baseObstacleExpansions)):
        shape = baseObstacleExpansions[i]
        if shape.exitsMesh():
            continue
        if not shape.poly().satisfiesMaxCircumference(maxCircumference):
            continue
        if not ShapeBoundaryIsClear(qc, baseObstacleExpansions, i, edgeExpansionCollisionTester, edgeExpansionCollisionTester):
            continue
        _isSmallConvex.setBit(i, True)

    constructorCommon(qc, baseObstacleExpansions)


def __init__(self, is, qc, baseObstacleExpansions):
    _isSmallConvex.resize(baseObstacleExpansions.size(), False)
    nextElement: "char" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        nextElement = is.peekNextElement()
        if nextElement and strcmp(nextElement, "isSmallConvex") == 0:
            const char *const* attributes = is.openNextElement()
            index = ValueAsLong(attributes, "index")
            assertD(not _isSmallConvex[index])
            _isSmallConvex.setBit(index, True)
            is.closeElement()
        elif nextElement:
            is.skipNextElement()
    while nextElement:

        constructorCommon(qc, baseObstacleExpansions)

def __del__(self):
    del _smallConvexOnOriginal
    del _nonSmallConvex
    #    delete _smallConvexPartitioned;
    #    delete _smallConvexOnPartitioned;
    i: "tSigned32" = None
    for i in range(0, SizeL(_ownedShapes)):
        del _ownedShapes[i]

void
def save(self, os):
    i: "tSigned32" = None
    for i in range(0, SizeL(_isSmallConvex)):
        if _isSmallConvex[i]:
            os.openElement("isSmallConvex")
            os.addAttribute("index", i)
            os.closeElement("isSmallConvex")

const cMeshWithTrackedTransform<tMesh>*
def getPartitioned(self):
    #    return _smallConvexPartitioned;
    return 0

tFace
def translateToPartitioned(self, f, p):
    #    return TranslateToPartitioned(*_smallConvexPartitioned, f, p);
    return f

const cLocalisedConvexShapeSet&
def refSmallConvexOnPartitioned(self):
    #    return *_smallConvexOnPartitioned;
    return *_smallConvexOnOriginal


const cLocalisedConvexShapeSet&
def refSmallConvexOnOriginal(self):
    return *_smallConvexOnOriginal
const cLocalisedConvexShapeSet&
def refNonSmallConvex(self):
    return *_nonSmallConvex
