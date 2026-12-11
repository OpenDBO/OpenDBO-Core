# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/interface/GenerateHullsForVisualisation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/interface/GenerateHullsForVisualisation.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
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

#**** This header is for use by the 3d content processing demo, for visualisation purposes
#**** but is not part of the supported API

# #ifndef CONTENT_PROCESSING_3D__GENERATE_HULLS_FOR_VISUALISATION_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D__GENERATE_HULLS_FOR_VISUALISATION_INCLUDED = True

from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)

iSolidObjects = object  # forward declaration (python: "what is a forward declaration")

void
def GenerateHullsForVisualisation(solidObjects, result): ...

# #endif
