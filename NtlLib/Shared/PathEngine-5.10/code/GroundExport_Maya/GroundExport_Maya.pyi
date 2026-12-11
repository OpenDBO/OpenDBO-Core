# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/GroundExport_Maya.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/GroundExport_Maya.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef GROUND_EXPORT_MAYA_INCLUDED  (preprocessor? i barely know her)
GROUND_EXPORT_MAYA_INCLUDED = True

from polyExporter import *  # noqa: F403 (it is fine)

class polyRawExporter(polyExporter):

    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self): ...

    def creator(self) -> None: ...
    def defaultExtension(self) -> "MString": ...
    #				MStatus			initializePlugin(MObject obj);
    #				MStatus			uninitializePlugin(MObject obj);


    # private:  (we are all consenting adults here)
    def createPolyWriter(self, dagPath, status) -> "polyWriter": ...
    def writeHeader(self, os) -> None: ...

# #endif /*__POLYEXPORTER_H*/
