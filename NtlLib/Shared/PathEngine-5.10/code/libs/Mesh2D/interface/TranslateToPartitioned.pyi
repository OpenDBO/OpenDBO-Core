# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/interface/TranslateToPartitioned.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/interface/TranslateToPartitioned.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.iMeshTranslator import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SIOffset_PointLike import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)

# template <class tPointLike> tFace  (duck typing has entered the chat)
def TranslateToPartitioned(translator, from, p):
    cReverseSIOffset_PointLike<tPointLike> offsetPL(p)
    translatedEl = translator.translate(from, offsetPL)
    return translatedEl.asFace()
# template <class tPointLike> tFace  (duck typing has entered the chat)
def TranslateFromPartitioned(translator, from, p):
    cReverseSIOffset_PointLike<tPointLike> offsetPL(p)
    translatedEl = translator.translateBack(from, offsetPL)
    return translatedEl.asFace()

cInternalPosition: "inline" = None
def TranslateToPartitioned(translator, position):
    return cInternalPosition(TranslateToPartitioned(translator, position.f, position.p), position.p)
