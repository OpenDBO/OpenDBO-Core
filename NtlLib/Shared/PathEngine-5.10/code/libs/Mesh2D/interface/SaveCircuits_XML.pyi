# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/interface/SaveCircuits_XML.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/interface/SaveCircuits_XML.h` (27 lines of C++)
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
