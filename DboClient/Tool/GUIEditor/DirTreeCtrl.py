# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/DirTreeCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/DirTreeCtrl.cpp` (524 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DirTreeCtrl.cpp:
#
# wrapped CTreeCtrl to select and or display folders and files (optional )
#

from stdafx import *  # noqa: F403 (it is fine)

from DirTreeCtrl import *  # noqa: F403 (it is fine)
from SortStringArray import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CDirTreeCtrl

def __init__(self):
    m_strRoot = ""  # Auf Leer setzen

def __del__(self):
    m_imgList.Detach()


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CDirTreeCtrl)
    def ON_NOTIFY_REFLECT(arg0, arg1):
        #}}AFX_MSG_MAP
        def END_MESSAGE_MAP():

            #///////////////////////////////////////////////////////////////////////////
            # Behandlungsroutinen f? Nachrichten CDirTreeCtrl

            def DisplayTree(self, strRoot, bFiles) -> "BOOL":
                dwStyle = GetStyle()  # read the windowstyle
                if dwStyle & TVS_EDITLABELS:
                    # Don't allow the user to edit ItemLabels
                    ModifyStyle( TVS_EDITLABELS , 0 )

                # Display the DirTree with the Rootname e.g. C:\
                # if Rootname == NULL then Display all Drives on this PC
                # First, we need the system-ImageList

                DeleteAllItems()

                if not GetSysImgList():
                    return False
                m_bFiles = bFiles  # if TRUE, Display Path- and Filenames
                if strRoot == None or strRoot[0] == '\0':
                    if not DisplayDrives():
                        return False
                    m_strRoot = ""
                else:
                    m_strRoot = strRoot

                    m_strRoot.Replace('/', '\\')  # Correct Back-Slash

                    if m_strRoot.Right(1) != '\\':
                        m_strRoot += "\\"
                    hParent = AddItem( TVI_ROOT, m_strRoot )
                    DisplayPath( hParent, strRoot )
                return True
#///////////////////////////////////////////////
def GetSysImgList(self) -> "BOOL":
    pass  # TODO(snake): port the rest of this
    #///////////////////////////////////////////////
if True:  # scoped block (python does not have those, so here is an if)
    shFinfo: "SHFILEINFO" = None
    hImgList = None

    if GetImageList( TVSIL_NORMAL ):
        m_imgList.Detach()

    hImgList = SHGetFileInfo( "C:\\", 0, shFinfo, len( shFinfo ), SHGFI_SYSICONINDEX | SHGFI_SMALLICON )
    if not hImgList:
        m_strError = "Cannot retrieve the Handle of SystemImageList!"
        return False

    m_imgList.m_hImageList = hImgList

    SetImageList( m_imgList, TVSIL_NORMAL )
    return True  # OK

def DisplayDrives(self) -> "BOOL":
    #
    # Displaying the Availible Drives on this PC
    # This are the First Items in the TreeCtrl
    #
    DeleteAllItems()
    szDrives = [None] * 128  # was char[128]
    pDrive: "char" = None

    if not GetLogicalDriveStrings( len(szDrives), szDrives ):
        m_strError = "Error Getting Logical DriveStrings!"
        return False

    pDrive = szDrives
    while *pDrive:
        hParent = AddItem( TVI_ROOT, pDrive )
        if FindSubDir( pDrive ):
            InsertItem( "", 0, 0, hParent )
        pDrive += strlen( pDrive ) + 1


    return True


def DisplayPath(self, hParent, strPath) -> None:
    #
    # Displaying the Path in the TreeCtrl
    #
    find: "CFileFind" = None
    strPathFiles = strPath
    bFind: "BOOL" = None
    strDirArray: "CSortStringArray" = None
    strFileArray: "CSortStringArray" = None

    if strPathFiles.Right(1) != "\\":
        strPathFiles += "\\"
    strPathFiles += "*.*"

    bFind = find.FindFile( strPathFiles )

    while bFind:
        bFind = find.FindNextFile()
        if find.IsDirectory() and not find.IsDots():
            strDirArray.Add( find.GetFilePath() )
        if not find.IsDirectory() and m_bFiles:
            strFileArray.Add( find.GetFilePath() )


    strDirArray.Sort()
    SetRedraw( False )
    wait: "CWaitCursor" = None

    for i in range(0, strDirArray.GetSize()):
        hItem = AddItem( hParent, strDirArray.GetAt(i) )
        if FindSubDir( strDirArray.GetAt(i) ):
            InsertItem( "", 0, 0, hItem )

    if m_bFiles:
        strFileArray.Sort()
        for i in range(0, strFileArray.GetSize()):
            hItem = AddItem( hParent, strFileArray.GetAt(i) )


    SetRedraw( True )



def AddItem(self, hParent, strPath) -> "HTREEITEM":
    # Adding the Item to the TreeCtrl with the current Icons
    shFinfo: "SHFILEINFO" = None
    int iIcon, iIconSel
    strTemp = strPath

    if strTemp.Right(1) != '\\':
        strTemp += "\\"
    if not SHGetFileInfo( strTemp, 0, shFinfo, len( shFinfo ), SHGFI_ICON | SHGFI_SMALLICON ):
        m_strError = "Error Gettting SystemFileInfo!"
        return None

    iIcon = shFinfo.iIcon

    # we only need the index from the system image list

    DestroyIcon( shFinfo.hIcon )

    if not SHGetFileInfo( strTemp, 0, shFinfo, len( shFinfo ), SHGFI_ICON | SHGFI_OPENICON | SHGFI_SMALLICON ):
        m_strError = "Error Gettting SystemFileInfo!"
        return None

    iIconSel = shFinfo.iIcon

    # we only need the index of the system image list

    DestroyIcon( shFinfo.hIcon )

    if strTemp.Right(1) == "\\":
        strTemp.SetAt( strTemp.GetLength() - 1, '\0' )

    if hParent == TVI_ROOT:
        return InsertItem( strTemp, iIcon, iIconSel, hParent )

    return InsertItem( GetSubPath( strTemp ), iIcon, iIconSel, hParent )

def GetSubPath(self, strPath) -> "LPCTSTR":
    #
    # getting the last SubPath from a PathString
    # e.g. C:\temp\readme.txt
    # the result = readme.txt
    strTemp: "CString" = None
    iPos: "int" = None

    strTemp = strPath
    if strTemp.Right(1) == '\\':
        strTemp.SetAt( strTemp.GetLength() - 1, '\0' )
    iPos = strTemp.ReverseFind( '\\' )
    if iPos != -1:
        strTemp = strTemp.Mid( iPos + 1)

    return strTemp

def FindSubDir(self, strPath) -> "BOOL":
    #
    # Are there subDirs ?
    #
    find: "CFileFind" = None
    strTemp = strPath
    bFind: "BOOL" = None

    if strTemp[strTemp.GetLength()-1] == '\\':
        strTemp += "*.*"
    else:
        strTemp += "\\*.*"

    bFind = find.FindFile( strTemp )


    while bFind:
        bFind = find.FindNextFile()

        if find.IsDirectory() and not find.IsDots():
            return True
        if not find.IsDirectory() and m_bFiles and not find.IsHidden():
            return True


    return False


def OnItemexpanded(self, pNMHDR, pResult) -> None:
    pNMTreeView = pNMHDR
    strPath: "CString" = None

    if pNMTreeView.itemNew.state & TVIS_EXPANDED:
        #UINT uTest = TVIS_EXPANDEDONCE;
        ExpandItem( pNMTreeView.itemNew.hItem, TVE_EXPAND )

        # Automatic Scroll Code
        if GetParentItem(pNMTreeView.itemNew.hItem) == None:  # scroll to show the
            Select(pNMTreeView.itemNew.hItem, TVGN_FIRSTVISIBLE)  # newly expanded items
        # Automatic Scroll Code End

        #
        # //
        # // Delete All items
        # // And display the subpath
        # //
        # HTREEITEM hChild = GetChildItem( pNMTreeView->itemNew.hItem );
        # while ( hChild )
        # {
        # DeleteItem( hChild );
        # hChild = GetChildItem( pNMTreeView->itemNew.hItem );
        # }
        #
        # strPath = GetFullPath( pNMTreeView->itemNew.hItem );
        # DisplayPath( pNMTreeView->itemNew.hItem, strPath );
    else:
        #
        # Delete the Items, but leave one there, for
        # expanding the item next time
        #
        hChild = GetChildItem( pNMTreeView.itemNew.hItem )

        while hChild:
            DeleteItem( hChild )
            hChild = GetChildItem( pNMTreeView.itemNew.hItem )
        InsertItem( "", pNMTreeView.itemNew.hItem )

    *pResult = 0

def GetFullPath(self, hItem) -> "CString":
    # get the Full Path of the item
    strReturn: "CString" = None
    strTemp: "CString" = None
    hParent = hItem

    strReturn = ""

    while hParent:

        strTemp = GetItemText( hParent )
        strTemp += "\\"
        strReturn = strTemp + strReturn
        hParent = GetParentItem( hParent )

    strReturn.TrimRight( '\\' )

    return strReturn


def SetSelPath(self, strPath) -> "BOOL":
    # Setting the Selection in the Tree
    hParent = TVI_ROOT
    iLen = strlen(strPath) + 2
    pszPath = char[iLen]
    pPath = pszPath
    bRet = False

    if not IsValidPath( strPath ):
        del pszPath  # this must be added 29.03.99
        return False

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    strcpy_s( pszPath, iLen, strPath )
    _strupr_s( pszPath, iLen )
    # #else
    strcpy( pszPath, strPath )
    strupr( pszPath )
    # #endif

    if pszPath[strlen(pszPath)-1] != '\\':
        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
        strcat_s( pszPath, iLen, "\\" )
        # #else
        strcat( pszPath, "\\" )
        # #endif

    iLen2 = strlen( pszPath )

    for i in range(0, iLen2):
        if pszPath[i] == '\\':
            SetRedraw( False )
            pszPath[i] = '\0'
            hParent = SearchSiblingItem( hParent, pPath )
            if not hParent:  # Not found!
                break
            else:
                # Info:
                # the notification OnItemExpanded
                # will not called every time
                # after the call Expand.
                # You must call Expand with TVE_COLLAPSE | TVE_COLLAPSERESET
                # to Reset the TVIS_EXPANDEDONCE Flag

                uState: "UINT" = None
                uState = GetItemState( hParent, TVIS_EXPANDEDONCE )
                if uState:
                    Expand( hParent, TVE_EXPAND )
                    Expand( hParent, TVE_COLLAPSE | TVE_COLLAPSERESET )
                    InsertItem("", hParent )  # insert a blank child-item
                    Expand( hParent, TVE_EXPAND )  # now, expand send a notification
                else:
                    Expand( hParent, TVE_EXPAND )
            pPath += strlen(pPath) + 1

    del pszPath

    if hParent:  # Ok the last subpath was found
        SelectItem( hParent )  # select the last expanded item
        bRet = True
    else:
        bRet = False

    SetRedraw( True )

    return bRet

def SearchSiblingItem(self, hItem, strText) -> "HTREEITEM":
    hFound = GetChildItem( hItem )
    strTemp: "CString" = None
    while hFound:
        strTemp = GetItemText( hFound )
        strTemp.MakeUpper()
        if strTemp == strText:
            return hFound
        hFound = GetNextItem( hFound, TVGN_NEXT )

    return None


def ExpandItem(self, hItem, nCode) -> None:
    strPath: "CString" = None

    if nCode == TVE_EXPAND:
        hChild = GetChildItem( hItem )
        while hChild:
            DeleteItem( hChild )
            hChild = GetChildItem( hItem )

        strPath = GetFullPath( hItem )
        DisplayPath( hItem, strPath )

def IsValidPath(self, strPath) -> "BOOL":
    # This function check the Pathname

    hChild: "HTREEITEM" = None
    strItem: "CString" = None
    strTempPath = strPath
    bFound = False
    find: "CFileFind" = None

    hChild = GetChildItem( TVI_ROOT )
    strTempPath.MakeUpper()
    strTempPath.TrimRight('\\')

    while hChild:
        strItem = GetItemText( hChild )
        strItem.MakeUpper()
        if strItem == strTempPath.Mid( 0, strItem.GetLength() ):
            bFound = True
            break
        hChild = GetNextItem( hChild, TVGN_NEXT )

    if not bFound:
        return False

    strTempPath += "\\nul"
    if find.FindFile( strTempPath ):
        return True

    return False
