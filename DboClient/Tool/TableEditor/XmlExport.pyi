# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/XmlExport.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/XmlExport.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from TableContainer import *  # noqa: F403 (it is fine)

# Hand-written writer for the Access-style XML format CTable::LoadFromXml
# reads (see DboShared/NtlGameTable/Table.cpp) -- there is no writer
# anywhere in the shared table engine to reuse, only a reader. This is
# intentionally kept in the tool rather than the shared engine.
#
# IMPORTANT LIMITATION: a handful of fields on some tables have no XML
# column at all in the current reader (CTable::SetTableData), so they
# can never be restored from an XML file no matter what gets written
# here -- reloading will leave them as uninitialized memory, same as it
# already would for any XML file, including ones the engine itself might
# produce elsewhere. Exporting warns about this per table; see
# GetXmlExportCaveat().
def SaveSingleTableXml(eTable, strFolder) -> "bool": ...

# Returns a caveat string describing which fields (if any) will be lost
# on an XML round-trip for this table, or an empty string if none.
def GetXmlExportCaveat(eTable) -> "CString": ...
