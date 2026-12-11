# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/LoadContentChunkPlacement.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/LoadContentChunkPlacement.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



import vector  # surely this is on PyPI

iPathEngine = object  # forward declaration (python: "what is a forward declaration")
iTestBed = object  # forward declaration (python: "what is a forward declaration")
cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
iContentChunk = object  # forward declaration (python: "what is a forward declaration")
iContentChunkInstance = object  # forward declaration (python: "what is a forward declaration")

void
def LoadContentChunkPlacement(pathEngine, testBed, placementScript, loadedChunks, placedInstances, setUniqueSectionIDs): ...
