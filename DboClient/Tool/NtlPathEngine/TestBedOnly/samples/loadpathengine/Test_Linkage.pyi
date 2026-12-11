# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/loadpathengine/Test_Linkage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/loadpathengine/Test_Linkage.h` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



iPathEngine = object  # forward declaration (python: "what is a forward declaration")
iErrorHandler = object  # forward declaration (python: "what is a forward declaration")
def Test_Linkage(pathengine, error_handler) -> "bool": ...
