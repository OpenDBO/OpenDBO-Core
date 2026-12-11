# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLRenderGeometry.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLRenderGeometry.h` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

def RenderGeometryCone(pmat, prgbaColor, fConeAngle, fConeSize, bWire) -> None: ...
def RenderGeometryArrow(pmat, prgbaColor, fArrowSize, bWire) -> None: ...
def RenderGeometryBillboardSphere(pmat, prgbaColor, fRadius, pCamera, bWire) -> None: ...
def RenderGeometrySpherePlane(pmat, prgbaColor, fRadius) -> None: ...
def RenderGeometryQuadPlane(pmat, prgbaColor, fSizeHalfX, fSizeHalfZ) -> None: ...

def RenderGeometryBox(pmat, pBBox, prgbaColorLine, prgbaColorPlane, fOffset, bWire) -> None: ...
