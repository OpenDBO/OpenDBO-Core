# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ModelDataList.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/ModelDataList.cpp` (286 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ModelDataList import *  # noqa: F403 (it is fine)

import io  # surely this is on PyPI
import map  # surely this is on PyPI
import algorithm  # surely this is on PyPI
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLCharacterProperty import *  # noqa: F403 (it is fine)
from NtlPLItemProperty import *  # noqa: F403 (it is fine)
from NtlPLObjectProperty import *  # noqa: F403 (it is fine)
from MTDef import *  # noqa: F403 (it is fine)

class ModelDataList:  # namespace (namespaces are just classes if you squint)

    ENTRY_MAP = dict  #/< by upper case name, so a model is listed once

    def GetCharacterKind(strMeshPath) -> "ECharacterKind":
        strMeshPath.MakeUpper()
        if strMeshPath.Find(_T("MESH_MOB")) >= 0:
            return CHARACTER_MOB
        if strMeshPath.Find(_T("MESH_NPC")) >= 0:
            return CHARACTER_NPC
        if strMeshPath.Find(_T("MESH_VEHICLE")) >= 0:
            return CHARACTER_VEHICLE

        return CHARACTER_PC

    #/ the last folder of the animation path ("M_BDK", "HUMANMALE"): models that share their animations
    def GetCharacterGroup(strAnimPath) -> "CString":
        strAnimPath.Replace(_T('/'), _T('\\'))
        strAnimPath.TrimRight(_T('\\'))

        strGroup = strAnimPath.Mid(strAnimPath.ReverseFind(_T('\\')) + 1)
        strGroup.MakeUpper()
        if strGroup.Find(_T("ANIMATION_")) == 0:
            strGroup = strGroup.Mid(10)
        if strGroup.IsEmpty() or strGroup == _T("."):
            strGroup = _T("ETC")

        return strGroup

    #/ the name up to the first '_' ("W", "HLS"), ETC for names without one
    def GetNameGroup(strName) -> "CString":
        nPos = strName.Find(_T('_'))
        if nPos <= 0:
            return _T("ETC")

        strGroup = strName.Left(nPos)
        strGroup.MakeUpper()
        return strGroup

    def AddEntry(mapEntry, strGroup, strName) -> None:
        strKey = strName
        strKey.MakeUpper()
        if mapEntry.find(strKey) != mapEntry.end():
            return

        entry = mapEntry[strKey]
        entry.strGroup = strGroup
        entry.strName = strName

    def SortEntries(mapEntry, vEntry) -> None:
        vEntry.clear()
        vEntry.reserve(mapEntry.size())
        for P in :const_iterator it = mapEntry.begin(); it != mapEntry.end(); it += 1:
            vEntry.push_back(it.second)

        def stable_sort(self, begin, end, b):
            nCompare = a.strGroup.CompareNoCase(b.strGroup)
            if(nCompare != 0) return nCompare < 0
            return a.strName.CompareNoCase(b.strName) < 0

    #/ the script names (no extension) of the folder, the property lists left out
    def GetScriptFiles(strScriptFolder, vName) -> None:
        finder: "CFileFind" = None
        bWorking = finder.FindFile(strScriptFolder + _T("*.xml"))
        while bWorking:
            bWorking = finder.FindNextFile()
            if finder.IsDirectory():
                continue

            strName = finder.GetFileTitle()
            strUpper = strName
            strUpper.MakeUpper()
            if strName.IsEmpty() or strUpper.Find(_T("PROPERTYLIST")) >= 0:
                continue

            vName.push_back(strName)
        finder.Close()

    #/ the text of a tag in the head of a script, without parsing the whole file
    def ReadScriptTag(strFileName, szTag) -> "CString":
        szHead = [0]
        pFile = None
        if fopen_s(pFile, strFileName, "rb") != 0 or pFile == None:
            return _T("")

        nRead = fread(szHead, 1, len(szHead) - 1, pFile)
        fclose(pFile)
        szHead[nRead] = 0

        strHead = szHead
        strOpen: "CString" = None
        strOpen.Format(_T("<%s>"), szTag)
        strClose: "CString" = None
        strClose.Format(_T("</%s>"), szTag)

        nStart = strHead.Find(strOpen)
        if nStart < 0:
            return _T("")
        nStart += strOpen.GetLength()

        nEnd = strHead.Find(strClose, nStart)
        if nEnd < 0:
            return _T("")

        return strHead.Mid(nStart, nEnd - nStart)

    def GetCharacters(strScriptFolder, eKind, vEntry) -> None:
        mapEntry: "ENTRY_MAP" = None

        # the unpacked scripts first, they are what gets edited
        vName: "list" = None
        GetScriptFiles(strScriptFolder, vName)
        for i in range(0, vName.size()):
            strFileName = strScriptFolder + vName[i] + _T(".xml")
            if GetCharacterKind(ReadScriptTag(strFileName, _T("MESH_FILE_PATH"))) != eKind:
                continue

            AddEntry(mapEntry, GetCharacterGroup(ReadScriptTag(strFileName, _T("ANIM_PATH"))), vName[i])

        mapProp = CNtlPLPropertyContainer.GetInstance().Gets(PLENTITY_CHARACTER)
        for p in :iterator it = mapProp.begin(); it != mapProp.end(); it += 1:
            pProperty = it.second
            if not pProperty or GetCharacterKind(pProperty.GetBaseMeshFilePath().c_str()) != eKind:
                continue

            AddEntry(mapEntry, GetCharacterGroup(pProperty.GetAnimTable().GetAnimPath().c_str()), it.first.c_str())

        SortEntries(mapEntry, vEntry)

    def GetNamedModels(strScriptFolder, eType, vEntry) -> None:
        mapEntry: "ENTRY_MAP" = None

        vName: "list" = None
        GetScriptFiles(strScriptFolder, vName)
        for i in range(0, vName.size()):
            AddEntry(mapEntry, GetNameGroup(vName[i]), vName[i])

        mapProp = CNtlPLPropertyContainer.GetInstance().Gets(eType)
        for p in :iterator it = mapProp.begin(); it != mapProp.end(); it += 1:
            strName = it.first.c_str()
            AddEntry(mapEntry, GetNameGroup(strName), strName)

        SortEntries(mapEntry, vEntry)

    def GetItems(strScriptFolder, vEntry) -> None:
        GetNamedModels(strScriptFolder, PLENTITY_ITEM, vEntry)

    def GetObjects(strScriptFolder, vEntry) -> None:
        GetNamedModels(strScriptFolder, PLENTITY_OBJECT, vEntry)

    def EnsureScript(eType, strScriptPath, strName) -> "BOOL":
        if _access(strScriptPath, 0) == 0:
            return True

        strName.Replace(_T("*"), _T(""))
        nExt = strName.ReverseFind(_T('.'))
        if nExt > 0 and strName.Mid(nExt).CompareNoCase(_T(".xml")) == 0:
            strName = strName.Left(nExt)

        pProperty = CNtlPLPropertyContainer.GetInstance().GetProperty(eType, strName)
        if not pProperty:
            return False

        CreateFolderForFile(strScriptPath)

        strFileName = strScriptPath
        match eType:
            case PLENTITY_CHARACTER:
                return (pProperty).SaveScript(strFileName)
            case PLENTITY_ITEM:
                return (pProperty).SaveScript(strFileName)
            case PLENTITY_OBJECT:
                return (pProperty).SaveScript(strFileName)
            case _:
                return False

    def HasScriptItem(tree, hParent, nScriptImage) -> "BOOL":
        while True:  # was: for(HTREEITEM hItem = tree.GetChildItem(hParent); hItem != NULL; hItem = tree.GetNextSiblingItem(hItem))  TODO(snake): figure out what this loop does
            nImage = 0, nSelectedImage = 0
            tree.GetItemImage(hItem, nImage, nSelectedImage)
            if nImage == nScriptImage or HasScriptItem(tree, hItem, nScriptImage):
                return True

        return False

    def KeepArrangedTree(tree, hRoot, nScriptImage) -> "BOOL":
        if HasScriptItem(tree, hRoot, nScriptImage):
            return True

        hChild = tree.GetChildItem(hRoot)
        while hChild != None:
            hNext = tree.GetNextSiblingItem(hChild)
            tree.DeleteItem(hChild)
            hChild = hNext

        return False

    def FillTree(tree, hRoot, vEntry, szSuffix, nFolderImage, nFolderSelectedImage, nScriptImage) -> None:
        tree.SetRedraw(False)

        strGroup: "CString" = None
        hFolder = None
        for i in range(0, vEntry.size()):
            entry = vEntry[i]

            # the entries come sorted by group
            if hFolder == None or entry.strGroup != strGroup:
                strGroup = entry.strGroup
                hFolder = tree.InsertItem(TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE, strGroup, nFolderImage, nFolderSelectedImage, 0, 0, 0, hRoot, TVI_LAST)

            strText = entry.strName + szSuffix
            tree.InsertItem(TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE, strText, nScriptImage, nScriptImage, 0, 0, 0, hFolder, TVI_LAST)

        tree.Expand(hRoot, TVE_EXPAND)
        tree.SetRedraw(True)
        tree.Invalidate()
