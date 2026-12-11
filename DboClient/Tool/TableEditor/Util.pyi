# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/Util.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/Util.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Table import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# One entry per table this tool currently knows how to display/edit.
# FileView builds its tab strip from this list, and Util.cpp uses it to
# register/load/save the matching tables in CTableContainer.
@dataclass  # was a struct
class STableInfo:
    self.eType: "CTableContainer.eTABLE" = None
    self.pszFileName: "char" = None  # on-disk file name, without extension
    self.pszDisplayName: "LPCTSTR" = None  # tab label
    self.bBrowsable: "bool" = None  # false for support tables with no per-row list (e.g. TextAll)

def GetRegisteredTables(nCount) -> "STableInfo": ...

# Display name for CTextAllTable::TABLETYPE category nCategory (see
# TextAllTable.h) -- e.g. "Action", "ChatCommand". Used to tag which
# category a row came from when TextAll's 28 sub-tables are merged into
# one combined XML export (see XmlExport.cpp's SaveTextAllXml). Returns an
# empty string if nCategory is out of range.
def GetTextAllCategoryName(nCategory) -> "LPCTSTR": ...

# Tool-only sentinel nTableType values for Spawn rows. Each individual
# per-World spawn table (e.g. "spawn_npc_dungeon_001") gets its own
# CFileView nav tab -- see CFileView::RefreshTables/AddSpawnTab -- but none
# of them is kept in one CTableContainer::eTABLE slot like every other
# table: each World row names its own spawn file, and CTableContainer
# loads them into maps keyed by World tblidx (see
# CTableContainer::BeginNpcSpawnTable/BeginMobSpawnTable/BeginObjectTable).
# These sentinels route a row's display the same way a real eTABLE value
# would for CPropertiesWnd::LoadTableData. NPC and Mob spawn rows share one
# sentinel because they share one row shape (sSPAWN_TBLDAT); Object spawn
# rows (sOBJECT_TBLDAT) get their own. Never pass these into
# CreateTableContainer/SaveTableContainer/SaveSingleTableRdf/
# GetRegisteredTables.
SPAWN_ROW_NPC_OR_MOB = -1000
SPAWN_ROW_OBJECT = -1001

def CreateTableContainer(pPath, eLoadingMethod) -> "bool": ...
def SaveTableContainer(pPath, bNeedToEncrypt) -> "bool": ...

# Saves just one table's .rdf/.edf (binary) file, leaving the others on
# disk untouched. There's no XML-writer counterpart anywhere in the table
# engine (CTable only has a reader, LoadFromXml) -- see the note on
# CMainFrame::OnTableSaveXml.
def SaveSingleTableRdf(eTable, pPath, bNeedToEncrypt) -> "bool": ...

def DeleteTableContainer() -> None: ...

def GetTableContainer() -> "CTableContainer": ...
