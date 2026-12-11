# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/PSMngConfig.py

Python module, lovingly hand-ported from `DboClient/Tool/PatchServerManager/PSMngConfig.cpp` (296 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: PSMngConfig.cpp
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


from StdAfx import *  # noqa: F403 (it is fine)
from PSMngConfig import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from Utility import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CPSMngConfig
#
#////////////////////////////////////////////////////////////////////////


BUILD_ROOT_PATH = _T( "CONFIG/BUILD_ROOT_PATH" )
BUILD_CLIENT_FULL_VER_PATH = _T( "CONFIG/BUILD_CLIENT_FULL_VER_PATH" )
BUILD_HISTORY_DATA_PATH = _T( "CONFIG/BUILD_HISTORY_DATA_PATH" )
BUILD_ROLLBACK_DATA_PATH = _T( "CONFIG/BUILD_ROLLBACK_DATA_PATH" )
BUILD_UPLOAD_DATA_PATH = _T( "CONFIG/BUILD_UPLOAD_DATA_PATH" )
BUILD_CUR_PATCH_VER_LIST_FILENAME = _T( "CONFIG/BUILD_CUR_PATCH_VER_LIST_FILENAME" )

PATCH_ROOT_PATH = _T( "CONFIG/PATCH_ROOT_PATH" )
PATCH_CLIENT_FULL_VER_PATH = _T( "CONFIG/PATCH_CLIENT_FULL_VER_PATH" )
PATCH_LANGUAGE_PATH = _T( "CONFIG/PATCH_LANGUAGE_PATH" )
PATCH_WEB_PATH = _T( "CONFIG/PATCH_WEB_PATH" )
PATCH_PATCH_VER_LIST_FILENAME = _T( "CONFIG/PATCH_PATCH_VER_LIST_FILENAME" )

INTEGRITY_BUILD_FILE_NAME = _T( "CONFIG/INTEGRITY_BUILD_FILE_NAME" )
INTEGRITY_BUILD_SKIP_ENTITY = _T( "CONFIG/INTEGRITY_BUILD_SKIP_ENTITY" )
INTEGRITY_BUILD_SKIP_ENTITY_ATTR_NAME = _T( "NAME" )
INTEGRITY_BUILD_SKIP_ENTITY_ATTR_TYPE = _T( "TYPE" )

INTEGRITY_BUILD_SKIP_ENTITY_ATTR_TYPE_FILE = _T( "FILE" )
INTEGRITY_BUILD_SKIP_ENTITY_ATTR_TYPE_FOLDER = _T( "FOLDER" )


def Load(self, strPath) -> "bool":
    doc: "CNtlXMLDoc" = None
    if not doc.Create():
        return False

    pPath = strPath

    if not doc.Load( pPath ):
        return False

    szBuffer = [ 0, ]

    if not doc.GetDataWithXPath( BUILD_ROOT_PATH, szBuffer, 4096 ):
        return False

    m_strBuildRootPath = szBuffer

    if not doc.GetDataWithXPath( BUILD_CLIENT_FULL_VER_PATH, szBuffer, 4096 ):
        return False

    m_strBuildClientFullVerPath = szBuffer

    if not doc.GetDataWithXPath( BUILD_HISTORY_DATA_PATH, szBuffer, 4096 ):
        return False

    m_strBuildHistoryDataPath = szBuffer

    if not doc.GetDataWithXPath( BUILD_ROLLBACK_DATA_PATH, szBuffer, 4096 ):
        return False

    m_strBuildRollbackPath = szBuffer

    if not doc.GetDataWithXPath( BUILD_UPLOAD_DATA_PATH, szBuffer, 4096 ):
        return False

    m_strBuildUploadDataPath = szBuffer

    if not doc.GetDataWithXPath( BUILD_CUR_PATCH_VER_LIST_FILENAME, szBuffer, 4096 ):
        return False

    m_strBuildCurPatchVerListFileName = szBuffer

    if not doc.GetDataWithXPath( PATCH_ROOT_PATH, szBuffer, 4096 ):
        return False

    m_strPatchRootPath = szBuffer

    if not doc.GetDataWithXPath( PATCH_CLIENT_FULL_VER_PATH, szBuffer, 4096 ):
        return False

    m_strPatchClientFullVerPath = szBuffer

    if not doc.GetDataWithXPath( PATCH_LANGUAGE_PATH, szBuffer, 4096 ):
        return False

    m_strPatchLanguagePath = szBuffer

    if not doc.GetDataWithXPath( PATCH_WEB_PATH, szBuffer, 4096 ):
        return False

    m_strPatchWebPath = szBuffer

    if not doc.GetDataWithXPath( PATCH_PATCH_VER_LIST_FILENAME, szBuffer, 4096 ):
        return False

    m_strPatchPatchVerListFileName = szBuffer

    if not doc.GetDataWithXPath( INTEGRITY_BUILD_FILE_NAME, szBuffer, 4096 ):
        return False

    m_strIntegrityBuildFileName = szBuffer

    pIBEntityList = doc.SelectNodeList( INTEGRITY_BUILD_SKIP_ENTITY )

    if pIBEntityList:
        lCnt: "long" = None

        if S_OK != pIBEntityList.get_length( lCnt ):
            pIBEntityList.Release()

            return False

        sEntityInfo: "sINTEGRITY_SKIP_ENTITY_INFO" = None

        for i in range(0, lCnt):
            pEntityNode: "IXMLDOMNode" = None

            if S_OK != pIBEntityList.get_item( i, pEntityNode ):
                pIBEntityList.Release()

                return False

            if not doc.GetTextWithAttributeName( pEntityNode, INTEGRITY_BUILD_SKIP_ENTITY_ATTR_NAME, szBuffer, 4096 ):
                pEntityNode.Release()

                pIBEntityList.Release()

                return False

            sEntityInfo.strName = szBuffer

            if not doc.GetTextWithAttributeName( pEntityNode, INTEGRITY_BUILD_SKIP_ENTITY_ATTR_TYPE, szBuffer, 4096 ):
                pEntityNode.Release()

                pIBEntityList.Release()

                return False

            sEntityInfo.strType = szBuffer

            pEntityNode.Release()

            sEntityInfo.strName.MakeLower()
            sEntityInfo.strType.MakeLower()

            if sEntityInfo.strType == CString( INTEGRITY_BUILD_SKIP_ENTITY_ATTR_TYPE_FOLDER ).MakeLower() or sEntityInfo.strType == CString( INTEGRITY_BUILD_SKIP_ENTITY_ATTR_TYPE_FILE ).MakeLower():
                strKey = sEntityInfo.strName + sEntityInfo.strType

                m_defIntegritySkipEntityList[strKey] = sEntityInfo
            else:
                pIBEntityList.Release()

                return False

        pIBEntityList.Release()

        strCheckPath = m_strPatchRootPath
        AttachBackSlash( strCheckPath )
        strCheckPath += m_strPatchClientFullVerPath
        AttachBackSlash( strCheckPath )
        strCheckPath += _T("*")

        FindFileData: "WIN32_FIND_DATA" = None

        hFind = FindFirstFile( strCheckPath, FindFileData )

        if INVALID_HANDLE_VALUE != hFind:
            nCnt = 0

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                    if _T('.') != FindFileData.cFileName[0]:
                        nCnt += 1
                else:
                    nCnt += 1
            while FindNextFile( hFind, FindFileData ) != 0:

                FindClose( hFind )

            if nCnt > 0:
                m_bIsInitClientFullVer = False
            else:
                m_bIsInitClientFullVer = True
        else:
            m_bIsInitClientFullVer = True

    return True


def HasIntegrityEntity(self, pEntityName, bFolder) -> "bool":
    strKey = pEntityName

    if bFolder:
        strKey += INTEGRITY_BUILD_SKIP_ENTITY_ATTR_TYPE_FOLDER
    else:
        strKey += INTEGRITY_BUILD_SKIP_ENTITY_ATTR_TYPE_FILE

    strKey.MakeLower()

    return (m_defIntegritySkipEntityList.find( strKey ) == m_defIntegritySkipEntityList.end() ? False : True)


def IsInitClientFullVer(self) -> "bool":
    return m_bIsInitClientFullVer
