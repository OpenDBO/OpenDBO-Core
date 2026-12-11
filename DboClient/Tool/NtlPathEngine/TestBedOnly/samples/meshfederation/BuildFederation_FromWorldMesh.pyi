# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/meshfederation/BuildFederation_FromWorldMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/meshfederation/BuildFederation_FromWorldMesh.h` (11 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



iPathEngine = object  # forward declaration (python: "what is a forward declaration")
iTestBed = object  # forward declaration (python: "what is a forward declaration")

void
def BuildFederation_FromWorldMesh(pathEngine, testBed, worldMeshName, tileSize, overlap): ...
