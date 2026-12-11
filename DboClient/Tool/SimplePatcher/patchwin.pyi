# -*- coding: utf-8 -*-
"""
DboClient/Tool/SimplePatcher/patchwin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/SimplePatcher/patchwin.h` (189 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# -------------------------------------------------------------------------*\
# |                                                                           |
# |  FILE: PATCHWIN.H                                                         |
# |                                                                           |
# |                                                                           |
# |  RTPatch Patch Apply DLL API Header File				    |
# |  ver. 10.00                                                               |
# |                                                                           |
# |                                                                           |
# |  (C) Copyright Pocket Soft, Inc. 1997-2006.  All Rights Reserved.         |
# |                                                                           |
# \*-------------------------------------------------------------------------

# #ifndef PATCHWIN_INCLUDED  (preprocessor? i barely know her)
PATCHWIN_INCLUDED = True
import windows  # surely this is on PyPI

# -----------------------------------------------------------------------*\
# |  C++ name mangling prevention -- beginning of block                     |
# \*-----------------------------------------------------------------------
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /*__cplusplus */


    # #ifdef _WIN32

    # STRUCTURES

    @dataclass  # was a struct
    class FileAttrib:
        self.Flags: "unsigned" = None
        self.Attributes: "unsigned" = None
        self.ChangedTime: "FILETIME" = None
        self.CreateTime: "FILETIME" = None
        self.AccessTime: "FILETIME" = None
        self.Size: "long" = None

    @dataclass  # was a struct
    class PatchAsyncParm:
        self.Position: "long" = None
        self.Count: "long" = None
        self.Buffer: "void" = None

    @dataclass  # was a struct
    class PatchUserFileParm:
        self.OldName: "wchar_t" = None
        self.NewName: "wchar_t" = None
        self.SelfReg: "unsigned" = None
        self.Shared: "unsigned" = None
        self.Backup: "unsigned" = None

    @dataclass  # was a struct
    class _DIRWALKDATE:
        unsigned short Day : 5
        unsigned short Month : 4
        unsigned short Year : 7

    @dataclass  # was a struct
    class _DIRWALKTIME:
        unsigned short TwoSecs : 5
        unsigned short Minutes : 6
        unsigned short Hours : 5

    @dataclass  # was a struct
    class _MaintenanceInfo:
        self.dwSize: "DWORD" = None
        self.LastReturnCode: "int" = None
        self.UnPatched: "BOOL" = None
        self.ApplyCount: "DWORD" = None
        self.PatchNameSize: "DWORD" = None
        self.CommentSize: "DWORD" = None
        self.LastFileNameSize: "DWORD" = None
        self.LastTime: "DIRWALKTIME" = None
        self.LastDate: "DIRWALKDATE" = None
        self.PatchName: "UCHAR" = None
        self.LastFileName: "UCHAR" = None
        self.Comment: "UCHAR" = None

    # CONSTANTS

    PATCH_SUCCESS = 0
    PATCH_BUSY = -1

    # Attrib Flags
    ATTRIB_ATTRIBUTE = 0x1
    ATTRIB_CHANGED_DATE = 0x2
    ATTRIB_CREATE_DATE = 0x4
    ATTRIB_ACCESS_DATE = 0x8
    ATTRIB_SIZE = 0x10

    int /* ErrCode */
    __declspecCALLBACK
    RTPatchSetOpen( int Handle, HANDLE (CALLBACK *FileOpenPtr)( wchar_t *, int ) )

    int /* ErrCode */
    __declspecCALLBACK
    RTPatchSetDirWalk( int Handle, int (CALLBACK *DirWalkPtr)( wchar_t *, int, WIN32_FIND_DATAW * ) )

    int /* ErrCode */
    __declspecCALLBACK
    RTPatchSetCreate( int Handle, HANDLE (CALLBACK *FileCreatePtr)(wchar_t * ) )

    int /* ErrCode */
    __declspecCALLBACK
    RTPatchSetDelete( int Handle, int (CALLBACK *FileDeletePtr)(wchar_t * ) )

    int /* ErrCode */
    __declspecCALLBACK
    RTPatchSetRename( int Handle, int (CALLBACK *FileRenamePtr)(wchar_t *, wchar_t * ) )

    int /* ErrCode */
    __declspecCALLBACK
    RTPatchSetAttribSet( int Handle, int (CALLBACK *FileAttribSetPtr)(wchar_t *, struct FileAttrib *) )

    int /* ErrCode */
    __declspecCALLBACK
    RTPatchSetAttribGet( int Handle, int (CALLBACK *FileAttribGetPtr)(wchar_t *, struct FileAttrib *) )

    UINT
    __declspec( dllimport )
    CALLBACK RTPatchApply32( LPSTR CmdLine, LPVOID (CALLBACK * CallBackFn)(UINT, LPVOID), BOOL WaitFlag)

    UINT
    __declspec( dllimport )
    __cdecl RTPatchApply32NoCall( LPSTR CmdLine )

    DWORD
    __declspec( dllimport )
    WINAPI RTPatchEnumPatches ( char * szPatchEntry, MaintenanceInfo * MaintEntry, int Index)

    DWORD
    __declspec( dllimport )
    WINAPI RTPatchGetCost( LPWSTR PatchFile, LPDWORD BiggestNewFileSize, LPDWORD NewSystemSize, LPDWORD OldSystemSize, LPDWORD NumberOfFiles, BOOL EZPatch)

    # RTPatchGetCost Error Codes
    # 0: Success
    # 1: could not open patch file
    # 2: need to upgrade patchw32.dll
    # 9: corrupt patch file


    # #else
    @dataclass  # was a struct
    class PatchAsyncParm:
        self.Position: "long" = None
        self.Count: "long" = None
        self.Buffer: "void" = None

    @dataclass  # was a struct
    class PatchUserFileParm:
        self.OldName: "wchar_t" = None
        self.NewName: "wchar_t" = None
        self.SelfReg: "long" = None
        self.Shared: "long" = None
        self.Backup: "long" = None

    UINT CALLBACK RTPatchApply( LPSTR CmdLine, LPVOID (CALLBACK * CallBackFn)(UINT, LPVOID), BOOL WaitFlag)

    UINT _far _cdecl RTPatchApplyNoCall( LPSTR CmdLine )
    # #endif
    # -----------------------------------------------------------------------*\
    # C++ name mangling prevention -- end of block
    # \*-----------------------------------------------------------------------
    # #ifdef __cplusplus
# #endif

# #endif /* PATCHWIN_INCLUDED */
