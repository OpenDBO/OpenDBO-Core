# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/interface/SaveCircuits_XML.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/interface/SaveCircuits_XML.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef SAVE_CIRCUITS_XML_INCLUDED  (preprocessor? i barely know her)
SAVE_CIRCUITS_XML_INCLUDED = True

from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)

iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")


def SaveMeshCuts_XML_Prologue(os) -> None: ...
def SaveMeshCut_XML(cut, os) -> None: ...
def SaveMeshCuts_XML_Epilogue(os) -> None: ...

def SaveCutSequence_XML(cuts, os) -> None: ...
def SaveCircuits_XML(circuits, os) -> None: ...

# #endif
