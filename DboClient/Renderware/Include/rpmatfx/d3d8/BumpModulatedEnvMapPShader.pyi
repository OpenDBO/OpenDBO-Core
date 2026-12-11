# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/d3d8/BumpModulatedEnvMapPShader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/d3d8/BumpModulatedEnvMapPShader.h` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


dwBumpModulatedEnvMapPShaderPixelShader = [  # initializer list, now a list
    0xffff0100, 0x00000042, 0xb00f0000, 0x00000042,
    0xb00f0001, 0x00000042, 0xb00f0002, 0x00000005,
    0x80070000, 0xb0e40000, 0xb6ff0000, 0x40000001,
    0x80080000, 0xb0ff0000, 0x00000005, 0x800f0000,
    0x80e40000, 0x90e40000, 0x00000005, 0x80070001,
    0xb0e40001, 0xb0ff0001, 0x40000001, 0x80080001,
    0xb0ff0001, 0x00000004, 0x800f0000, 0x80e40001,
    0x90e40000, 0x80e40000, 0x00000005, 0x800f0001,
    0xb0e40002, 0xb0ff0002, 0x00000005, 0x800f0001,
    0x80e40001, 0x80ff0000, 0x00000004, 0x800f0000,
    0x80e40001, 0xa0e40000, 0x80e40000, 0x0000ffff,

    ]
