# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/interface/MeshCut_Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/interface/MeshCut_Header.h` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

cMeshCut = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cHandleList  (duck typing has entered the chat)
tMeshCutSequence = cHandleList<cMeshCut>
tMeshCircuits = cHandleList<tMeshCutSequence>
