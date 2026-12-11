# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/Globals.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/Globals.h` (12 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from i_pathengine import *  # noqa: F403 (it is fine)
iTestBed = object  # forward declaration (python: "what is a forward declaration")
cResources = object  # forward declaration (python: "what is a forward declaration")
cGameState = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")
gPathEngine: "iPathEngine" = None
gTestBed: "iTestBed" = None
gResources: "cResources" = None
gGameState: "cGameState" = None
gCurrentObject: "cGameObject" = None
