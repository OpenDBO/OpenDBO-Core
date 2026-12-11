# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/NtlZip.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/NtlZip.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_ZIP_H_  (preprocessor? i barely know her)
_NTL_ZIP_H_ = True


# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif


    from zconf import *  # noqa: F403 (it is fine)


    ZIP_BUFFER_SIZE = (2048)


    @dataclass  # was a struct
    class sZ_FILEINFO:
        self.nFileCount: "int" = None
        self.nFolderCount: "int" = None
        self.dwUncompressedSize: "DWORD" = None


    class ZEXPORT CNtlZip
        # Static
        # public:  (we are all consenting adults here)
        static bool ZipFile( const char* szFilePath )
        static bool ZipFolder( const char* szFilePath, bool bIgnoreFilePath )

        # Member variables
        # protected:  (we are all consenting adults here)
        m_hZipFile: "void" = None
        m_szRootFolder = [None] * ZIP_BUFFER_SIZE + 1  # was char[ZIP_BUFFER_SIZE + 1]
        m_sInfo: "sZ_FILEINFO" = None

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
        CNtlZip( const char* szFilePath = 0, const char* szRootFolder = 0, bool bAppend = False )
        virtual ~CNtlZip( void )

        # Methods
        # public:  (we are all consenting adults here)
        bool OpenZip( const char* szFilePath, const char* szRootFolder = 0, bool bAppend = False )
        bool CloseZip( void )

        void GetFileInfo( sZ_FILEINFO& sInfo )

        bool AddFileToZip( const char* szFilePath, bool bIgnoreFilePath = False )
        bool AddFileToZip( const char* szFilePath, const char* pWriteBuf, int nWriteSize, bool bIgnoreFilePath = False )
        bool AddFileToZip( const char* szFilePath, const char* szRelFolderPath )
        bool AddFileToZip( const char* szFilePath, const char* pWriteBuf, int nWriteSize, const char* szRelFolderPath )
        bool AddFolderToZip( const char* szFolderPath, bool bIgnoreFilePath = False )

        # Implementations
        # protected:  (we are all consenting adults here)
        void PrepareSourcePath( char* szPath )


    # #ifdef __cplusplus
# #endif


# #endif
