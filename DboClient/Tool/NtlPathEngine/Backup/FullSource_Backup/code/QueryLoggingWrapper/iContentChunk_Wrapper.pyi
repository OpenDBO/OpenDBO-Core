# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iContentChunk_Wrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iContentChunk_Wrapper.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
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

# #ifndef QUERY_LOGGING_WRAPPER_ICONTENTCHUNK_WRAPPER_INCLUDED  (preprocessor? i barely know her)
QUERY_LOGGING_WRAPPER_ICONTENTCHUNK_WRAPPER_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)

class iContentChunk_Wrapper(iContentChunk, iAPIObjectWrapper):
    # public:  (we are all consenting adults here)

    tWrapped = iContentChunk

    self._target: "iContentChunk" = None

    def interfaceIndex(self) -> "tSigned32":
        return 10

    void
    def destroy(self): ...

    bool
    def preValidate(self, maximumScale, translationRange): ...

    void
    def save(self, outputStream): ...

    iContentChunkInstance*
    def instantiate(self, rotation, scale, translationX, translationY, translationZ, sectionID): ...

    iContentChunkInstance*
    def instantiate_FloatRotateAndScale(self, rotation, scale, translationX, translationY, translationZ, sectionID): ...

    void
    def deleteAllInstances(self): ...

    bool
    def hasGroundComponent(self): ...

    bool
    def hasAnchorsAndShapesComponent(self): ...

    tSigned32
    def numberOfConnectingEdges(self): ...

    def destroy_APIObjectWrapper(self) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

# #endif
