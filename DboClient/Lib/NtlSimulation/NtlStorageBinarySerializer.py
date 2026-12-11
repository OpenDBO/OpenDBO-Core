# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageBinarySerializer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageBinarySerializer.cpp` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlStorageBinarySerializer import *  # noqa: F403 (it is fine)

def __init__(self):
    SetStorageSerializerType( eNTL_STORAGE_SERIALIZER_BINARY )

def __init__(self, nBufferSize, nGlowSize):
    super().__init__()  # was a C++ initializer list: CNtlStorageSerializer( nBufferSize, nGlowSize )
    SetStorageSerializerType( eNTL_STORAGE_SERIALIZER_BINARY )

def __del__(self):
    pass  # TODO(snake): port the rest of this
