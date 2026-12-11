# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/interface/GenerateHullsForVisualisation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/interface/GenerateHullsForVisualisation.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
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

#**** This header is for use by the 3d content processing demo, for visualisation purposes
#**** but is not part of the supported API

# #ifndef CONTENT_PROCESSING_3D__GENERATE_HULLS_FOR_VISUALISATION_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D__GENERATE_HULLS_FOR_VISUALISATION_INCLUDED = True

from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)

iSolidObjects = object  # forward declaration (python: "what is a forward declaration")

void
def GenerateHullsForVisualisation(solidObjects, result): ...

# #endif
