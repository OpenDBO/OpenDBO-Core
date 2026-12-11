# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/Content_Processing_3D_Demo/Scene.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/Content_Processing_3D_Demo/Scene.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef CONTENT_PROCESSING_3D_DEMO__SCENE_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D_DEMO__SCENE_INCLUDED = True

from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

bSceneObject = object  # forward declaration (python: "what is a forward declaration")
cMeshObject = object  # forward declaration (python: "what is a forward declaration")
cSolidObject = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
iMesh = object  # forward declaration (python: "what is a forward declaration")

class cScene(iXMLHandler):
    list _meshObjects
    list _solidObjects
    self._currentlySelected: "tSigned32" = None

    def decomposeCurrentlySelected(self, isMeshObject, vectorIndex) -> None: ...
    def currentlySelectedSceneObject(self) -> "bSceneObject": ...
    def zoomExtentsSelected(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def empty(self) -> "bool": ...
    def initSelection(self) -> None: ...

    def updateWithEditing(self) -> None: ...
    def handleKeyPress(self, keyPressed) -> None: ...
    def render(self, highlightSelected) -> None: ...

    def save(self, os) -> None: ...

    def zoomExtentsAll(self) -> None: ...

    def buildGround(self, extrudeHeight, maxStepHeight, maxSlope) -> "iMesh": ...

    # interface for iXMLHandler

    def element(self, el, attr) -> "iXMLHandler": ...

# #endif
