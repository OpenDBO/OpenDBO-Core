# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/Exporter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/Exporter.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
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

# #ifndef EXPORTER_INCLUDED  (preprocessor? i barely know her)
EXPORTER_INCLUDED = True

import maya.mpxfiletranslator  # surely this is on PyPI

class cExporter(MPxFileTranslator):
    def __init__(self):
        pass  # TODO(snake): port the rest of this

    # public:  (we are all consenting adults here)

    def creator(self) -> None: ...
    def haveWriteMethod(self) -> "bool": ...
    def haveReadMethod(self) -> "bool": ...
    def writer(self, file, optionsString, mode) -> "MStatus": ...
    def reader(self, file, optionsString, mode) -> "MStatus": ...

# #endif
