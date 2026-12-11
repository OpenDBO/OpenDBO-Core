# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9dxttex_add.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9dxttex_add.c` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D9dxttex.c                                                  *
# *
# Purpose :                                                               *
# *

#
# Includes

from d3d9dxttex_add import *  # noqa: F403 (it is fine)

#
# Globals (across program)
g_DXT1AlphaChecker: "RwBool" = None
