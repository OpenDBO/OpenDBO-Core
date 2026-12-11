# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmesh.h` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# librw compatibility header for rpmesh.h

# #ifndef RPMESH_H  (preprocessor? i barely know her)
RPMESH_H = True

from rwcore import *  # noqa: F403 (it is fine)
from rpgeometry import *  # noqa: F403 (it is fine)

# #endif // RPMESH_H
