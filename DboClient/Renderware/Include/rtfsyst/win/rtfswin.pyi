# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtfsyst/win/rtfswin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtfsyst/win/rtfswin.h` (133 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Win File System Module
#
# Copyright (c) Criterion Software Limited

# #ifndef RTFSWIN_H  (preprocessor? i barely know her)
RTFSWIN_H = True

# RWPUBLIC

#
# \defgroup rtfswin Windows
# \ingroup  rtfsyst
#
# The Windows file system allows for synchronous and asynchronous file
# operations to be performed. This file system uses a driver internal
# read and write bufferring system.

#
# \defgroup rtfswindatatypes Data Types
# \ingroup  rtfswin
#
# Windows File System Data Types.
# RWPUBLICEND

from rtfsyst import *  # noqa: F403 (it is fine)

# #if !defined(RTFS_H)

# RWPUBLIC
import windows  # surely this is on PyPI

WIN_FS_MAX_PATH_LENGTH = 256
WIN_SECTOR_SIZE_MAX = 2048

RtWinFile = struct RtWinFile
#
# \ingroup rtfswindatatypes
# \struct RtWinFile
# File object used by the Windows file system. It describes the current state
# of a specific file on the Windows file system.
@dataclass  # was a struct
class RtWinFile:
    self.file: "RtFile" = None
    /**< Parent \ref RtFile object. */
    self.fp: "HANDLE" = None
    /**< Windows file handle. */
    self.overlap: "OVERLAPPED" = None
    /**< Structure for dealing with asynchronous
    file loading. */
    self.eventHandle: "HANDLE" = None
    /**< Event handle for dealing with asynchronous
    file loading. */

RtWinFileSystem = struct RtWinFileSystem
#
# \ingroup rtfswindatatypes
# \struct RtWinFileSystem
# This represents the Windows file system. The Windows file system
# contains a number of Windows specific files. This number is specified
# during the initialization (see \ref RtWinFSystemInit).
@dataclass  # was a struct
class RtWinFileSystem:
    self.wfs: "RtFileSystem" = None
    /**< Parent \ref RtFileSystem object. */
    self.sectorSize: "RwUInt32" = None
    /**< Sector size for self file system. */
    self.files: "RtWinFile" = None
    /**< Windows file system files. */

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # RWPUBLICEND

    RtFile *
    TkWinFSGetFileObject( RtFileSystem *winFileSystem, RwUInt32 index )

    RtFileSystemError
    TkWinFSystemFOpen( RtFileSystem *fs, RtFile *file, const RwChar *filename, RwUInt32 flags)

    void
    TkWinFSystemFClose( RtFile *file)

    RwUInt32
    TkWinFSystemFRead( RtFile *file, void *pBuffer, RwUInt32 nBytes )

    RwUInt32
    TkWinFSystemFWrite( RtFile *file, const void *buffer, RwUInt32 nBytes )

    TkWinFSystemSetPosition( RtFile *file, RwInt32 offset, RtFileSeekMethod fPosition )

    RtFileStatus
    TkWinFSystemFSync( RtFile *file, RwBool block )

    RwBool
    TkWinFSystemAbort( RtFile *file )

    RtFileStatus
    TkWinFSystemFileGetStatus( RtFile *file )

    RtFileSystemStatus
    TkWinFSGetStatus( void )

    # RWPUBLIC

    RtFileSystem *
    RtWinFSystemInit( RwInt32 maxNbOpenFiles, RwChar *deviceName, RwChar *fileSystemName )

    # #ifdef __cplusplus
# #endif  /* cplusplus */

# RWPUBLICEND

# #endif /* !defined(RTFS_H) */

# #endif /* RTFSWIN_H */
