# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/PathFrequency.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/PathFrequency.h` (7 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



cGameObject = object  # forward declaration (python: "what is a forward declaration")
iPath = object  # forward declaration (python: "what is a forward declaration")

def GetPathFrequency(controlledObject, targetObject) -> "long": ...
def GetPathFrequency(currentPath) -> "long": ...
