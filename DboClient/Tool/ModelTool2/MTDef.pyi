# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MTDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/MTDef.h` (206 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
import tchar  # surely this is on PyPI
import shlobj  # surely this is on PyPI

# WINDOW NAME
MT_WINDOW_NAME = ("ModelTool")

TREEITEM_VECTOR = list
VWChar = list

# File Open Filter
FILTER_TEXTURE = "Texture File (*.png;*.dds)|*.png;*.dds||"
FILTER_CLUMP = "Clump File (*.dff)|*.dff||"
FILTER_ANIM = "Animation File (*.anm)|*.anm||"
FILTER_UVANIM = "UV Anim File (*.uva)|*.uva||"
FILTER_SOUND = "Sound File(*.wav;*.ogg;*.mp3)|*.wav;*.ogg;*.mp3||"

# 애니메이션 폴더 정의
PATH_ANIM_HUMAN_FEMALE = "\\character\\animation_humanfemale\\"
PATH_ANIM_HUMAN_MALE = "\\character\\animation_humanmale\\"
PATH_ANIM_MAJIN_MALE = "\\character\\animation_majinmale\\"
PATH_ANIM_NAMEK = "\\character\\animation_namek\\"
PATH_ANIM_MOB = "\\character\\animation_mob\\"
PATH_ANIM_NPC = "\\character\\animation_npc\\"

# Path
MT_PATH_CHARACTER = "\\devdata\\Character\\"
MT_PATH_OBJECT = "\\devdata\\Object\\"
MT_PATH_ITEM = "\\devdata\\Item\\"
MT_PATH_TOOL = "\\Tool\\ModelTool\\"
PROPERTY_LIST_VER = L"2.0"
PROPERTY_LIST_CHAR_PATH = "./devdata/Character/"
PROPERTY_LIST_OBJECT_PATH = "./devdata/Object/"
PROPERTY_LIST_ITEM = "./devdata/Item/"
MT_PATH_NAVI_MESH = "\\Tool\\ToolShareData\\NaviModel\\"

# File
MT_TREE_ITEM = "TreeItem.XML"
MT_TREE_VEHICLE = "TreeVehicle.xml"
MT_TREE_PC = "TreePC.xml"

FRAME_FIX_FPS = 30.0 ///< Frame Fix 수치

#/ 한 애니메이션의 최대 HitEvent 개수
MAX_HIT_EVENT_COUNT = 16

#/ 안전하게 싱글톤 객체를 가져오는 매크로 함수
GetSafeInstance = lambda class: if(class.GetInstance()) class.GetInstance()

# Face camera Size
FACE_CAMERA_SIZE = 128

class EModelToolMode(IntEnum):
    MT_MODE_CLUMP = auto()
    MT_MODE_PC = auto()
    MT_MODE_MOB = auto()
    MT_MODE_ITEM = auto()
    MT_MODE_OBJECT = auto()
    MT_MODE_NPC = auto()
    MT_MODE_VEHICLE = auto()
    MT_MODE_NONE = auto()

# 상대경로/절대 경로에서 파일이름만 추출하는 함수
def GetFileNameFromPath(szFilePath) -> "char":
    if not szFilePath:
        return ""

    index = strstr(szFilePath, "\\")
    ret = None
    while index:
        ret = index + 1
        index = strstr(ret, "\\")

    return ret

def GetFileNameFromPath(strFilePath) -> "CString":
    nIndex = strFilePath.ReverseFind('\\')
    if nIndex:
        nLength = strFilePath.GetLength() - nIndex - 1
        strFilePath = strFilePath.Right(nLength)

    return strFilePath

#/ creates a folder and its parents (relative to the current folder or absolute)
def CreateFolder(szFolder) -> None:
    szFullPath = [0,]
    if szFolder and _fullpath(szFullPath, szFolder, MAX_PATH):
        SHCreateDirectoryExA(None, szFullPath, None)

#/ creates the folders of a file path, a game install can have only the pack files
def CreateFolderForFile(szFilePath) -> None:
    if not szFilePath:
        return

    strFolder = szFilePath
    nIndex = max(strFolder.ReverseFind('\\'), strFolder.ReverseFind('/'))
    if nIndex <= 0:
        return

    CreateFolder(strFolder.Left(nIndex))

# 사운드 파일의 하위 경로명만 추출하는 함수
def GetSoundFilePath(strFilePath) -> "CString":
    strFilePath.MakeUpper()
    nIndex = strFilePath.Find("SOUND\\")
    if nIndex:
        nLength = strFilePath.GetLength() - nIndex - 6
        strFilePath = strFilePath.Right(nLength)

    return strFilePath

# 절대경로로부터 상대경로를 받아온다.
def GetLinkPathFromPath(strFilePath, strAbsPath) -> "CString":
    strFilePath.MakeUpper()
    strAbsPath.MakeUpper()
    strFilePath.Replace(strAbsPath, "")

    return strFilePath

def FindFileFromPath(strFileName, strPath) -> "CString":
    strFileName.MakeUpper()

    finder: "CFileFind" = None
    CString strWildcard(strPath)
    strWildcard += ("\\*.*")  # start working for files

    bWorking = finder.FindFile(strWildcard)

    while bWorking:
        bWorking = finder.FindNextFile()

        # skip . and .. files; otherwise, we'd
        # recur infinitely!
        if finder.IsDots():
            continue

        # if it's a directory, recursively search it
        if finder.IsDirectory():
            str = finder.GetFilePath()
            strPathName = finder.GetFileName()

            strRet = FindFileFromPath(strFileName, str)
            if strRet != "":
                return strRet
        else:
            strSearchName = finder.GetFileName()
            strSearchName.MakeUpper()
            if strFileName == strSearchName:
                return finder.GetFilePath()

    finder.Close()

    return ""

# 뒤의 문자열이 앞의 문자열에 포함되었는지를 반환한다. (대소문자 구별없이)
def FindNoCase(strDest, strFind) -> "BOOL":
    strDest.MakeUpper()
    strFind.MakeUpper()

    nIndex = strDest.Find(strFind)

    return nIndex != -1?True:False

# 오브젝트용 이펙트(Wrd, Obj)인지를 반환한다.
def MTLogic_IsObjectEffect(szEffectName) -> "BOOL":
    USES_CONVERSION
    strEffectName = (szEffectName)

    return FindNoCase(strEffectName, "Wrd") or FindNoCase(strEffectName, "Obj")
