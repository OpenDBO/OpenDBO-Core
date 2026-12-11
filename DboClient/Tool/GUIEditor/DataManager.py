# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/DataManager.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/DataManager.cpp` (628 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ..datamanager import *  # noqa: F403 (it is fine)
from GUIFileView import *  # noqa: F403 (it is fine)
from LayerMisc import *  # noqa: F403 (it is fine)
from SurfaceListDlg import *  # noqa: F403 (it is fine)
from ResourceListDlg import *  # noqa: F403 (it is fine)
from GUIFileInfoView import *  # noqa: F403 (it is fine)
from GUIResourceView import *  # noqa: F403 (it is fine)

CONFIGFILE = ".\\GUIEditor.cfg"

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_mgrSurface( &m_mgrResource )
    m_bRsrFileLoad = False
    m_bSrfFileLoad = False

def __del__(self):
    SaveConfig()

    ClearResourceList()
    ClearSurfaceList()

def ClearResourceList(self) -> None:
    it: "listResourceData.iterator" = None

    for it in range(m_listResourceData.begin(), m_listResourceData.end()):
        del (*it)

    m_listResourceData.clear()

def ClearSurfaceList(self) -> None:
    it: "listSurfaceData.iterator" = None

    for it in range(m_listSurfaceData.begin(), m_listSurfaceData.end()):
        del (*it)

    m_listSurfaceData.clear()

def AddResourceData(self, pResourceData) -> "BOOL":
    m_listResourceData.push_back( pResourceData )

    return True

def AddSurfaceData(self, pSurfaceData) -> "BOOL":
    m_listSurfaceData.push_back( pSurfaceData )

    return True

def RemoveResourceData(self, nIndex) -> "BOOL":
    it: "listResourceData.iterator" = None

    it = m_listResourceData.begin()

    for i in range(1, nIndex):
        it += 1

    del (*it)
    m_listResourceData.erase( it )

    return True

def RemoveSurfaceData(self, nIndex) -> "BOOL":
    it: "listSurfaceData.iterator" = None

    it = m_listSurfaceData.begin()

    for i in range(1, nIndex):
        it += 1

    del (*it)
    m_listSurfaceData.erase( it )

    return True

def GetResourceData(self, nIndex) -> "RESOURCEDATA":
    it: "listResourceData.iterator" = None

    if nIndex < 1:
        return None

    it = m_listResourceData.begin()

    for i in range(1, nIndex):
        it += 1

    return (*it)

def GetResourceData(self, strName) -> "RESOURCEDATA":
    it: "listResourceData.iterator" = None

    for it in range(m_listResourceData.begin(), m_listResourceData.end()):
        if strName == (*it)._strName:
            return (*it)

    return None

def GetResourceDataFromFilename(self, strName) -> "RESOURCEDATA":
    it: "listResourceData.iterator" = None

    for it in range(m_listResourceData.begin(), m_listResourceData.end()):
        if strName == (*it)._strFileName:
            return (*it)

    return None

def GetSurfaceData(self, nIndex) -> "SURFACEDATA":
    it: "listSurfaceData.iterator" = None

    if nIndex < 1:
        return None

    it = m_listSurfaceData.begin()

    for i in range(1, nIndex):
        it += 1

    return (*it)

def GetSurfaceData(self, strName) -> "SURFACEDATA":
    it: "listSurfaceData.iterator" = None

    for it in range(m_listSurfaceData.begin(), m_listSurfaceData.end()):
        if strName== (*it)._strName:
            return (*it)

    return None

def LoadRsrFile(self, strFullPath, strSubPath, bTabChange=False */) -> "BOOL":
    fileinfo: "WIN32_FIND_DATA" = None

    if FindFirstFile( strFullPath, fileinfo ) == INVALID_HANDLE_VALUE:
        return False

    if strSubPath == m_strRsrFileName:
        return True

    ClearRsrFile()

    sFilename: "str" = None
    sFilename = strFullPath

    m_pRsrParser.reset( gui.CResourceFileParser( sFilename ) )

    strError: "str" = None
    m_pRsrParser.ReadError( strError )
    if not strError.empty():
        m_pRsrParser.reset()
        return False

    m_strRsrFileName = strSubPath

    LoadResourceList()

    # 리스트 갱신
    pLayer = CLayerMisc.GetInstance().GetLayer( CLayerMisc.RESOURCE_LAYER )
    pDlg = pLayer.GetRollupDlg( CResourceLayer.RESOURCELISTDLG )
    pDlg.DisplayList()

    # 파일 표시
    m_bRsrFileLoad = True
    g_pFileInfoView.SetRsrText( strSubPath )

    # 뷰전환
    if bTabChange:
        CLayerMisc.GetInstance().SetLayer( CLayerMisc.RESOURCE_LAYER )

    return True

def LoadSrfFile(self, strFullPath, strSubPath) -> "BOOL":
    fileinfo: "WIN32_FIND_DATA" = None

    if FindFirstFile( strFullPath, fileinfo ) == INVALID_HANDLE_VALUE:
        return False

    if strSubPath == m_strSrfFileName:
        return True

    ClearSrfFile()

    sFilename: "str" = None
    sFilename = strFullPath

    if not m_mgrSurface.AddPage( sFilename ):
        return False

    # 파일 표시
    m_strSrfFileName = strSubPath
    m_bSrfFileLoad = True
    g_pFileInfoView.SetSrfText( strSubPath )

    LoadSurfaceList()

    # 리스트 갱신
    pLayer = CLayerMisc.GetInstance().GetLayer( CLayerMisc.SURFACE_LAYER )
    pDlg = pLayer.GetRollupDlg( CSurfaceLayer.SURFACELISTDLG )
    pDlg.DisplayList()

    # 뷰전환
    CLayerMisc.GetInstance().SetLayer( CLayerMisc.SURFACE_LAYER )

    return True

def SaveRsrFile(self) -> "BOOL":
    strFilename: "CString" = None
    if not FileDialogOpen( strFilename, RSR, False ):
        return False

    # File 열기
    pFile = None
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    eValue = fopen_s( pFile, strFilename, "wt" )
    if eValue:
        return False
    # #else
    pFile = fopen( strFilename, "wt" )
    if not pFile:
        return False
    # #endif

    fseek( pFile, 0, SEEK_SET )
    it: "listResourceData.iterator" = None

    # 저장
    for it in range(m_listResourceData.begin(), m_listResourceData.end()):
        fprintf( pFile, "resource \"%s\"\n{\n", (*it)._strName )
        fprintf( pFile, "\thandle\t= %d;\n", (*it)._nHandle )
        fprintf( pFile, "\tfile\t= \"%s\";\n}\n\n", (*it)._strFileName )

    fclose( pFile )

    # 파일 표시
    m_strRsrFileName = g_pFileView.GetTreeCtrl().GetSubPath( strFilename )
    m_bRsrFileLoad = True
    g_pFileInfoView.SetRsrText( m_strRsrFileName )
    pLayer = CLayerMisc.GetInstance().GetLayer( CLayerMisc.RESOURCE_LAYER )
    pDlg = pLayer.GetRollupDlg( CResourceLayer.RESOURCELISTDLG )
    pDlg.DisplayList()

    return True

def SaveSrfFile(self) -> "BOOL":
    strFilename: "CString" = None
    if not FileDialogOpen( strFilename, SRF, False ):
        return False

    # File 열기
    pFile = None
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    eValue = fopen_s( pFile, strFilename, "wt" )
    if eValue:
        return False
    # #else
    pFile = fopen( strFilename, "wt" )
    if not pFile:
        return False
    # #endif

    fseek( pFile, 0, SEEK_SET )
    it: "listSurfaceData.iterator" = None

    # 저장
    for it in range(m_listSurfaceData.begin(), m_listSurfaceData.end()):
        fprintf( pFile, "surface \"%s\"\n{\n", (*it)._strName )
        fprintf( pFile, "\tresource_file\t= \"%s\";\n", (*it)._strResourceFileName )
        fprintf( pFile, "\tresource_name\t= \"%s\";\n\n", (*it)._strResourceName )
        fprintf( pFile, "\tx\t\t= %d;\n", (*it)._rcCoord.left )
        fprintf( pFile, "\ty\t\t= %d;\n", (*it)._rcCoord.top )
        fprintf( pFile, "\twidth\t\t= %d;\n", (*it)._rcCoord.right )
        fprintf( pFile, "\theight\t\t= %d;\n\n", (*it)._rcCoord.bottom )
        fprintf( pFile, "\tcolor_red\t= %d;\n", (*it)._cRed )
        fprintf( pFile, "\tcolor_green\t= %d;\n", (*it)._cGreen )
        fprintf( pFile, "\tcolor_blue\t= %d;\n", (*it)._cBlue )
        fprintf( pFile, "\tcolor_alpha\t= %d;\n\n", (*it)._cAlpha )
        fprintf( pFile, "\tuv_left\t\t= %d;\n", (*it)._rcUV.left )
        fprintf( pFile, "\tuv_top\t\t= %d;\n", (*it)._rcUV.top )
        fprintf( pFile, "\tuv_right\t= %d;\n", (*it)._rcUV.right )
        fprintf( pFile, "\tuv_bottom\t= %d;\n\n", (*it)._rcUV.bottom )
        fprintf( pFile, "\thandle\t\t= %d;\n", (*it)._nHandle )
        fprintf( pFile, "\tblend\t\t= %s;\n}\n\n", (*it)._strBlendFunction )

    fclose( pFile )

    # 파일 표시
    m_strSrfFileName = g_pFileView.GetTreeCtrl().GetSubPath( strFilename )
    m_bSrfFileLoad = True
    g_pFileInfoView.SetSrfText( m_strSrfFileName )
    pLayer = CLayerMisc.GetInstance().GetLayer( CLayerMisc.SURFACE_LAYER )
    pDlg = pLayer.GetRollupDlg( CSurfaceLayer.SURFACELISTDLG )
    pDlg.DisplayList()

    return True

def ClearRsrFile(self) -> None:
    ClearResourceList()
    m_bRsrFileLoad = False
    m_pRsrParser.reset()
    m_strRsrFileName = CString( "" )
    g_pFileInfoView.SetRsrText( CString( "" ) )


def ClearSrfFile(self) -> None:
    sFilename: "str" = None
    sFilename = m_strSrfFileName

    ClearSurfaceList()
    m_bSrfFileLoad = False
    m_mgrSurface.RemovePage( sFilename )
    m_strSrfFileName = CString( "" )
    g_pFileInfoView.SetSrfText( CString( "" ) )

def FileDialogOpen(self, pFilename, eFileType, bLoad) -> "BOOL":
    bOpenDlg = bLoad
    dwFlags = OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT

    lpszDefExt: "LPCTSTR" = None
    lpszFilter: "LPCTSTR" = None
    strFileName: "CString" = None

    match eFileType:
        case RSR:
            lpszDefExt = "rsr"
        lpszFilter = "Resource Script File(*.rsr)|*.rsr|"
        break
        case SRF:
            lpszDefExt = "srf"
        lpszFilter = "Surface Script File(*.srf)|*.srf|"
        break
        case FRM:
            lpszDefExt = "frm"
        lpszFilter = "Component Script File(*.frm)|*.frm|"
        break

    CFileDialog openDlg( bOpenDlg, lpszDefExt, "", dwFlags, lpszFilter )
    openDlg.m_ofn.lpstrInitialDir = m_strWorkDir

    if openDlg.DoModal() != IDOK:
        return False

    (*pFilename) = openDlg.GetPathName()

    return True

def LoadResourceList(self) -> None:
    if not m_pRsrParser:
        return

    stlSortMap = m_pRsrParser.GetSortedComponents()
    it: "gui.CResourceFileParser.stlCOMPONENT_SORT_MAP.const_iterator" = None

    for it in range(stlSortMap.begin(), stlSortMap.end()):
        pInfo = (*it).second
        LoadResourceData( pInfo )

def LoadSurfaceList(self) -> None:
    pPage = None
    sFilename = m_strSrfFileName
    pPage = m_mgrSurface.GetSurfacePage( sFilename )

    stlSortMap = pPage.GetParser().GetSortedComponents()
    it: "gui.CSurfaceFileParser.stlCOMPONENT_SORT_MAP.const_iterator" = None

    for it in range(stlSortMap.begin(), stlSortMap.end()):
        pInfo = (*it).second
        LoadSurfaceData( pInfo )

def LoadResourceData(self, pInfo) -> None:
    pData = RESOURCEDATA
    option = pInfo.Options

    pData._strName = pInfo.name.c_str()

    if option.Exists( "handle" ):
        pData._nHandle = option.GetValueAsInt( "handle" )
    if option.Exists( "file" ):
        pData._strFileName = option.GetValue( "file" ).c_str()

    m_listResourceData.push_back( pData )

def LoadSurfaceData(self, pInfo) -> None:
    pData = SURFACEDATA
    option = pInfo.Options

    pData._strName = pInfo.name.c_str()

    if option.Exists( "resource_file" ):
        pData._strResourceFileName = option.GetValue( "resource_file" ).c_str()
    if option.Exists( "resource_name" ):
        pData._strResourceName = option.GetValue( "resource_name" ).c_str()

    if option.Exists( "x" ):
        pData._rcCoord.left = option.GetValueAsInt( "x" )
    if option.Exists( "y" ):
        pData._rcCoord.top = option.GetValueAsInt( "y" )
    if option.Exists( "width" ):
        pData._rcCoord.right = option.GetValueAsInt( "width" )
    if option.Exists( "height" ):
        pData._rcCoord.bottom = option.GetValueAsInt( "height" )

    if option.Exists( "color_red" ):
        pData._cRed = option.GetValueAsInt( "color_red" )
    if option.Exists( "color_green" ):
        pData._cGreen = option.GetValueAsInt( "color_green" )
    if option.Exists( "color_blue" ):
        pData._cBlue = option.GetValueAsInt( "color_blue" )
    if option.Exists( "color_alpha" ):
        pData._cAlpha = option.GetValueAsInt( "color_alpha" )

    if option.Exists( "uv_left" ):
        pData._rcUV.left = option.GetValueAsInt( "uv_left" )
    if option.Exists( "uv_top" ):
        pData._rcUV.top = option.GetValueAsInt( "uv_top" )
    if option.Exists( "uv_right" ):
        pData._rcUV.right = option.GetValueAsInt( "uv_right" )
    if option.Exists( "uv_bottom" ):
        pData._rcUV.bottom = option.GetValueAsInt( "uv_bottom" )

    if option.Exists( "handle" ):
        pData._nHandle = option.GetValueAsInt( "handle" )
    if option.Exists( "blend" ):
        pData._strBlendFunction = option.GetValue( "blend" ).c_str()

    m_listSurfaceData.push_back( pData )

class Anonymous:  # namespace (namespaces are just classes if you squint)
    def IsDataFolder(strDir) -> "BOOL":
        dwAttributes = GetFileAttributes( ( strDir + "\\texture\\gui" ) )
        return dwAttributes != INVALID_FILE_ATTRIBUTES and ( dwAttributes & FILE_ATTRIBUTE_DIRECTORY )

# The pictures of a .rsr are found in the work folder or its texture\gui, and the .rsr of a .srf in its gui folder:
# when the work folder doesn't hold the file, use the folder above it that holds texture\gui.
def UseWorkDirFor(self, strFullPath) -> None:
    strFile = strFullPath
    strFile.MakeLower()
    strWorkDir = m_strWorkDir
    strWorkDir.TrimRight( '\\' )
    strWorkDir.MakeLower()
    if not strWorkDir.IsEmpty() and IsDataFolder( m_strWorkDir ) and strFile.Find( strWorkDir + "\\" ) == 0:
        return

    strDir = strFullPath
    nPos: "int" = None
    while ( nPos = strDir.ReverseFind( '\\' ) ) > 0:
        strDir = strDir.Left( nPos )
        if IsDataFolder( strDir ):
            SetWorkDir( strDir )
            return

def OpenFile(self, strFullPath) -> "BOOL":
    strName = strFullPath.Mid( strFullPath.ReverseFind( '\\' ) + 1 )
    strExt = strName.Mid( strName.ReverseFind( '.' ) + 1 )
    strExt.MakeLower()

    strPath = strFullPath
    UseWorkDirFor( strPath )

    # a list shows its first entry, so the picture is there at once
    if strExt == "rsr":
        if not LoadRsrFile( strPath, strName, True ):
            return False

        pLayer = CLayerMisc.GetInstance().GetLayer( CLayerMisc.RESOURCE_LAYER )
        (pLayer.GetRollupDlg( CResourceLayer.RESOURCELISTDLG )).SelectFirst()
        return True

    if strExt == "srf":
        if not LoadSrfFile( strPath, strName ):
            return False

        CLayerMisc.GetInstance().SetLayer( CLayerMisc.SURFACE_LAYER )
        pLayer = CLayerMisc.GetInstance().GetLayer( CLayerMisc.SURFACE_LAYER )
        (pLayer.GetRollupDlg( CSurfaceLayer.SURFACELISTDLG )).SelectFirst()
        return True

    if strExt == "png" or strExt == "dds" or strExt == "bmp" or strExt == "tga" or strExt == "jpg":
        return g_pResourceView.LoadImage( strPath, strName )

    return False

def SetWorkDir(self, strDir) -> None:
    m_strWorkDir = strDir
    g_pFileInfoView.SetWorkDirText( strDir )

def LoadConfig(self) -> "BOOL":
    pFile = None
    buf = [None] * 256  # was char[256]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    eValue = fopen_s( pFile, CONFIGFILE, "rb" )
    if eValue:
        return False
    # #else
    pFile = fopen( strFilename, "rb" )
    if not pFile:
        return False

    # #endif

    fread( buf, 256, 1, pFile )
    SetWorkDir( CString( buf ) )

    g_pFileView.GetTreeCtrl().SetSelPath( buf )

    fclose( pFile )

    return True

def SaveConfig(self) -> "BOOL":
    pFile = None
    buf = [None] * 256  # was char[256]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    eValue = fopen_s( pFile, CONFIGFILE, "wb" )
    if eValue:
        return False

    strcpy_s( buf, 256, m_strWorkDir )
    # #else
    pFile = fopen( strFilename, "wb" )
    if not pFile:
        return False

    strcpy( buf, m_strWorkDir )
    # #endif

    fwrite( buf, 256, 1, pFile )

    fclose( pFile )

    return True
