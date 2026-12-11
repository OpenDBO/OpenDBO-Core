# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/Resources.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/Resources.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



import vector  # surely this is on PyPI
import map  # surely this is on PyPI
iShape = object  # forward declaration (python: "what is a forward declaration")
cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")

class cResources:
    list _shapes

    # public:  (we are all consenting adults here)

    def __init__(self, shapesScript): ...
    def __del__(self): ...

    def getShape(self, index) -> "iShape":
        return _shapes[index]

    class eSplashScreen(IntEnum):
        SPLASH_BEGIN = auto()
        SPLASH_DIED = auto()
        SPLASH_LEVELCOMPLETE = auto()
        SPLASH_ALLCOMPLETE = auto()
        SPLASH_CAMERA = auto()
