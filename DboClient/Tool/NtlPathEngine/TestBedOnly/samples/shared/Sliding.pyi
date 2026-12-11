# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/Sliding.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/Sliding.h` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# Some quick and easy code to provide a sliding mechanic
# but without requiring the inclusion of any point or vector classes :)

# The movement vector <dx,dy> results in collision with 'collidingline'
# this call modifies 'dx' and 'dy' to avoid this collision
# and to result in sliding along the obstruction where appropriate
def SlideAgainst(collidingline, currentx, currenty, dx, dy) -> None: ...
def SlideAgainst(collidingline, currentx, currenty, dx, dy) -> None: ...
