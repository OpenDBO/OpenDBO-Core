# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/skinshdr_unlit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/skinshdr_unlit.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


dwSkinshdr_unlitVertexShader = [  # initializer list, now a list
    0xfffe0101, 0x00000001, 0xb0010000, 0x90000002,
    0x00000009, 0x80010000, 0x90e40000, 0xa0e42009,
    0x00000009, 0x80020000, 0x90e40000, 0xa0e4200a,
    0x00000009, 0x80040000, 0x90e40000, 0xa0e4200b,
    0x00000005, 0x80070001, 0x80a40000, 0x90000001,
    0x00000001, 0xb0010000, 0x90550002, 0x00000009,
    0x80010000, 0x90e40000, 0xa0e42009, 0x00000009,
    0x80020000, 0x90e40000, 0xa0e4200a, 0x00000009,
    0x80040000, 0x90e40000, 0xa0e4200b, 0x00000004,
    0x80070001, 0x80a40000, 0x90550001, 0x80a40001,
    0x00000001, 0x80080001, 0x90ff0000, 0x00000009,
    0xc0010000, 0x80e40001, 0xa0e40000, 0x00000009,
    0xc0020000, 0x80e40001, 0xa0e40001, 0x00000009,
    0xc0040000, 0x80e40001, 0xa0e40002, 0x00000009,
    0x8001000b, 0x80e40001, 0xa0e40003, 0x00000001,
    0xc0080000, 0x8000000b, 0x00000001, 0xc0010001,
    0x8000000b, 0x0000ffff,
    ]
