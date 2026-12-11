# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/benchmark/Benchmark_DynamicObstaclesPathfinding.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/benchmark/Benchmark_DynamicObstaclesPathfinding.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from i_pathengine import *  # noqa: F403 (it is fine)
import fstream  # surely this is on PyPI

iTestBed = object  # forward declaration (python: "what is a forward declaration")

void
def Benchmark_DynamicObstaclesPathfinding(pathEngine, testBed, mesh, agentShape, obstacleShape, obstacles, obstacleIterations, pathIterations, randomSeed, os): ...
