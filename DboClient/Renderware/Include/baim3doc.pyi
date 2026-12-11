# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/baim3doc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/baim3doc.h` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef RWIM3DOC_H  (preprocessor? i barely know her)
RWIM3DOC_H = True

from batypes import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)
from drvmodel import *  # noqa: F403 (it is fine)

# #endif                          /* RWIM3DOC_H */
