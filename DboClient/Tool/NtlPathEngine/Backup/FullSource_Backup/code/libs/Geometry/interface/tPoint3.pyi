# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/tPoint3.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/tPoint3.h` (7 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401




from libs.Geometry.interface.tPoint3_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point3 import *  # noqa: F403 (it is fine)
from platform_common.PointTraits import *  # noqa: F403 (it is fine)
tMultiplier = tPoint3.tMultiplier
