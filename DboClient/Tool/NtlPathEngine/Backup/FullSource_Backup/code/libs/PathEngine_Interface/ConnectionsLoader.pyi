# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/ConnectionsLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/ConnectionsLoader.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef CONNECTIONS_LOADER_INCLUDED  (preprocessor? i barely know her)
CONNECTIONS_LOADER_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)

cOffMeshConnections = object  # forward declaration (python: "what is a forward declaration")

class cConnectionsLoader(iXMLHandler):
    self._mesh: "tMesh" = None
    self._loadInto: "cOffMeshConnections" = None
    self._loadingEndPoints: "bool" = None

    # public:  (we are all consenting adults here)

    def __init__(self, mesh, loadInto):
        _mesh(mesh),
    def _loadInto(self, loadInto):
        pass  # TODO(snake): port the rest of this

    # interface for iXMLHandler

    def element(self, el, attributes) -> "iXMLHandler": ...

# #endif
