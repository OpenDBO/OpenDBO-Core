# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlResourceFileManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlResourceFileManager.h` (195 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceFileManager.h
#	Desc		:
#	Begin		:	2004.9.23
#	Copyright	:	占쏙옙 2004 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************
# pragma once: Python only imports a module once, so this is now a feature

# #pragma warning(disable:4346)
# #pragma warning(disable:4183)
# #pragma warning(disable:4267)

import winsock2  # surely this is on PyPI
import windows  # surely this is on PyPI
import vector  # surely this is on PyPI
import string  # surely this is on PyPI
import map  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)


@dataclass  # was a struct
class STRING_COMPARE_NOCASE:
    def compare_nocase(self, c1, c2) -> "bool":
        return toupper(c1) < toupper(c2)
    def __operator___(self, lhs, rhs) -> "bool":
        return lexicographical_compare(lhs.begin(), lhs.end(), rhs.begin(), rhs.end(), compare_nocase)

class CNtlResourceFileManager:
    # protected:  (we are all consenting adults here)
    # public:  (we are all consenting adults here)
    smdef_Entity = dict

    self.m_smEntity: "smdef_Entity" = None
    self.m_strPath: "str" = None

    svdef_String = list
    self.m_svExt: "svdef_String" = None

    # public:  (we are all consenting adults here)
    #				CNtlResourceFileManager()					{ }

    def size(self) -> "RwInt32":
        return m_smEntity.size()
    def empty(self) -> "RwBool":
        return m_smEntity.empty() ? True: False

    # protected:  (we are all consenting adults here)
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass

    def Destroy(self) -> "RwBool":
        m_smEntity.clear()
        return True

    def AddExt(self, strExt) -> None:
        m_svExt.push_back(strExt)
    def SetPath(self, strPath) -> None:
        m_strPath = strPath

    def IsExt(self, strFileName) -> "RwBool":
        if m_svExt.empty():
            return True

        RwChar strExt[MAX_PATH], strName[NTL_MAX_DIR_PATH]

        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
        strcpy_s(strName, NTL_MAX_DIR_PATH, strFileName)
        _strlwr_s(strName, NTL_MAX_DIR_PATH)
        # #else
        strcpy(strName, strFileName)
        strlwr(strName)
        # #endif

        it: "svdef_String.iterator" = None
        for it in range(m_svExt.begin(), m_svExt.end()):
            # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
            strcpy_s(strExt, MAX_PATH, (*it).c_str())
            _strlwr_s(strExt, MAX_PATH)
            # #else
            strcpy(strExt, (*it).c_str())
            strlwr(strExt)
            # #endif

            if strstr(strName, strExt) != None:
                return True
        return False


    def GetPathName(self, strFileName) -> "RwChar":
        it = m_smEntity.find(strFileName)
        if it != m_smEntity.end():
            return (*it).second.c_str()
        return None

    def IsFile(self, strFileName) -> "RwBool":
        return GetPathName(strFileName) ? True : False

    def InsertFile(self, strFileName, strPathName) -> None:
        if IsFile(strFileName) == False:
            m_smEntity.insert(smdef_Entity.value_type(strFileName, strPathName))

    #------------------------------------------------------------------
    #	FuncName	: LoadPath()
    #	Desc		:
    #	Parameter	:
    #	Return		:
    #------------------------------------------------------------------
    def LoadPath(self, path) -> "RwBool":
        m_strPath = path
        strCurDir = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
        GetCurrentDirectory(NTL_MAX_DIR_PATH, strCurDir)

        if not SetCurrentDirectory(path):
            return False

        SubLoadPath()

        SetCurrentDirectory(strCurDir)
        return True

    def SubLoadPath(self) -> None:
        strCurPath = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
        GetCurrentDirectory(NTL_MAX_DIR_PATH, strCurPath)

        strFullFileName: "str" = None

        FindFileData: "WIN32_FIND_DATA" = None
        hFile = FindFirstFile("*.*", FindFileData)
        if hFile == INVALID_HANDLE_VALUE:
            return

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            strFullFileName = strCurPath
            strFullFileName += "\\"
            strFullFileName += FindFileData.cFileName

            if FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                #  ���丮�̸�
                if FindFileData.cFileName[0] == '.':
                    pass  # TODO(snake): port the rest of this
                    #  Dot ���丮�� ��ŵ�Ѵ�.
                else:
                    SetCurrentDirectory(strFullFileName.c_str())
                    SubLoadPath()
            else:
                if IsExt(FindFileData.cFileName):
                    InsertFile(FindFileData.cFileName, strFullFileName.c_str())
        if not (FindNextFile(hFile, FindFileData)): break  # end of do-while

        FindClose(hFile)
