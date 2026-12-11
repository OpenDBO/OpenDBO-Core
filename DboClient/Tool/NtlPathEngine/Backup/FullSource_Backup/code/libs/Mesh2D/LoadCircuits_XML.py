# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/LoadCircuits_XML.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/LoadCircuits_XML.cpp` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
from interface.LoadCircuits_XML import *  # noqa: F403 (it is fine)
from CircuitLoaders import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.XMLInputStreamToHandler import *  # noqa: F403 (it is fine)
from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)

void
def LoadCutSequence_XML(mesh, is, sequence):
    is.openElement("circuit")
    nextElement = is.peekNextElement()
    while nextElement:
        if strcmp("cut", nextElement) == 0:
            const char *const* attributes = is.openNextElement()

            cCutLoader loader(mesh)
            XMLInputStreamToHandler(is, attributes, loader)
            sequence.push_back(loader.getResult())

            is.closeElement()
        else:
            is.skipNextElement()
        nextElement = is.peekNextElement()
    is.closeElement()

void
def LoadCircuits_XML(mesh, is, circuits):
    is.openElement("circuits")
    nextElement = is.peekNextElement()
    while nextElement:
        if strcmp("circuit", nextElement) == 0:
            circuits.push_back(tMeshCutSequence)
            LoadCutSequence_XML(mesh, is, *circuits.back())
        else:
            is.skipNextElement()
        nextElement = is.peekNextElement()
    is.closeElement()
