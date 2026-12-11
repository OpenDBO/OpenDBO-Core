# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/meshfederation/BuildFederation_TileByTile.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/meshfederation/BuildFederation_TileByTile.h` (11 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



iPathEngine = object  # forward declaration (python: "what is a forward declaration")
iTestBed = object  # forward declaration (python: "what is a forward declaration")

void
def BuildFederation_TileByTile(pathEngine, testBed, placementFileName, tileSize, overlap): ...
