# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ModelDataList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/ModelDataList.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import vector  # surely this is on PyPI
from NtlPLDef import *  # noqa: F403 (it is fine)

#
# \ingroup ModelTool2
# \brief Model lists for the tree panes, from the unpacked data
#
# The trees list what is in the unpacked script folders (devdata\...) and what the packed property
# data has (property\*.rdf, loaded at start). A model without a script file gets one written from
# the packed data the first time it is opened, so the panes keep loading scripts as before.
class ModelDataList:  # namespace (namespaces are just classes if you squint)
    #/ which character tree a model goes in, from its mesh folder
    class ECharacterKind(IntEnum):
        CHARACTER_PC = auto()  #/< mesh_pc, mesh_candy and anything not below
        CHARACTER_MOB = auto()  #/< mesh_mob
        CHARACTER_NPC = auto()  #/< mesh_npc
        CHARACTER_VEHICLE = auto()  #/< mesh_vehicle

    @dataclass  # was a struct
    class SEntry:
        self.strGroup: "CString" = None  #/< folder of the tree it goes in
        self.strName: "CString" = None  #/< script name, without the extension
    ENTRY_VECTOR = list

    def GetCharacters(strScriptFolder, eKind, vEntry) -> None: ...
    def GetItems(strScriptFolder, vEntry) -> None: ...
    def GetObjects(strScriptFolder, vEntry) -> None: ...

    #/ writes the script from the packed property data when the file is not there, TRUE when the file exists after
    def EnsureScript(eType, strScriptPath, strName) -> "BOOL": ...

    #/ TRUE when the tree below hRoot has a script item: a tree arranged by hand is kept. Otherwise
    #/ the folders left below hRoot (a tree file saved without its script names) are removed for a refill.
    def KeepArrangedTree(tree, hRoot, nScriptImage) -> "BOOL": ...

    #/ adds the entries under hRoot, one folder per group; the script items get strSuffix after the name
    def FillTree(tree, hRoot, vEntry, szSuffix, nFolderImage, nFolderSelectedImage, nScriptImage) -> None: ...
