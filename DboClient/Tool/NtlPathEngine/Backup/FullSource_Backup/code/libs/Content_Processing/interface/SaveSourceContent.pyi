# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/interface/SaveSourceContent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/interface/SaveSourceContent.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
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

# #ifndef SAVE_SOURCE_CONTENT_INCLUDED  (preprocessor? i barely know her)
SAVE_SOURCE_CONTENT_INCLUDED = True

from common.STL.vector import *  # noqa: F403 (it is fine)

iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")
iAnchorsAndPinnedShapes = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")

void
def SaveSourceContent(meshes, anchorsAndShapes, xos): ...

void
def SaveSourceContent(meshes, anchorsAndShapes, xos): ...

# #endif
