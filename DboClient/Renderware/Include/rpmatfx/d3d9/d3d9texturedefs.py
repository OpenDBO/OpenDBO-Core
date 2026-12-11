# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/d3d9/d3d9texturedefs.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/d3d9/d3d9texturedefs.c` (12 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  :   d3d9texturedefs.c                                           *
# *
# Purpose :   D3D9 texture operation definitions for x64                  *
# *

import d3d9  # surely this is on PyPI

TextureOpModulation = D3DTOP_MODULATE
