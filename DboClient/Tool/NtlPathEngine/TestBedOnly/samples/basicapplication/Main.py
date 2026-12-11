# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/basicapplication/Main.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/basicapplication/Main.cpp` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from entrypoint import *  # noqa: F403 (it is fine)

def demo(pathengine, testbed) -> None:
    mesh: "iMesh" = None
        buffer: "char" = None
        size: "long" = None
        buffer=testbed.loadBinary("..\\resource\\meshes\\mesh1.xml",size)
        mesh=pathengine.loadMeshFromBuffer("xml", buffer, size, 0)
        testbed.freeBuffer(buffer)
    testbed.setMesh(mesh)
    testbed.zoomExtents()

    while not testbed.getKeyState("_ESCAPE"):
        testbed.setColourRGB(0.0,0.0,0.85)
        testbed.drawMesh()
        testbed.setColour("blue")
        testbed.drawMeshEdges()
        testbed.update()
