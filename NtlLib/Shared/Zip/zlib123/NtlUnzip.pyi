# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/NtlUnzip.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/NtlUnzip.h` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_UNZIP_H_  (preprocessor? i barely know her)
_NTL_UNZIP_H_ = True


# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif


    from zconf import *  # noqa: F403 (it is fine)
    from ioapi import *  # noqa: F403 (it is fine)


    UNZIP_BUFFER_SIZE = (2048)
    UNZIP_COMMENT_SIZE = (2048)


    @dataclass  # was a struct
    class sUZ_FILEINFO:
        self.szFileName = [None] * UNZIP_BUFFER_SIZE + 1  # was char[UNZIP_BUFFER_SIZE + 1]
        self.szComment = [None] * UNZIP_COMMENT_SIZE + 1  # was char[UNZIP_COMMENT_SIZE + 1]

        self.dwVersion: "DWORD" = None
        self.dwVersionNeeded: "DWORD" = None
        self.dwFlags: "DWORD" = None
        self.dwCompressionMethod: "DWORD" = None
        self.dwDosDate: "DWORD" = None
        self.dwCRC: "DWORD" = None
        self.dwCompressedSize: "DWORD" = None
        self.dwUncompressedSize: "DWORD" = None
        self.dwInternalAttrib: "DWORD" = None
        self.dwExternalAttrib: "DWORD" = None
        self.bFolder: "bool" = None


    class ZEXPORT CNtlUnzip
        # Static methods
        # public:  (we are all consenting adults here)
        static bool Unzip( const char* szFileName, const char* szFolder = 0, bool bIgnoreFilePath = False )

        # protected:  (we are all consenting adults here)
        static bool CreateFolder( const char* szFolder )
        static bool CreateFilePath( const char* szFilePath )
        static bool SetFileModTime( const char* szFilePath, DWORD dwDosDate )

        static voidpf ZCALLBACK Open_File_Func( voidpf opaque, const char* filename, int mode )
        static uLong ZCALLBACK Read_File_Func( voidpf opaque, voidpf stream, void* buf, uLong size )
        static uLong ZCALLBACK Write_File_Func( voidpf opaque, voidpf stream, const void* buf, uLong size )
        static long ZCALLBACK Tell_File_Func( voidpf opaque, voidpf stream )
        static long ZCALLBACK Seek_File_Func( voidpf opaque, voidpf stream, uLong offset, int origin )
        static int ZCALLBACK Close_file_Func( voidpf opaque, voidpf stream )
        static int ZCALLBACK TestError_File_Func( voidpf opaque, voidpf stream )

        # Member variables
        # protected:  (we are all consenting adults here)
        m_hZipFile: "void" = None
        m_szOutputFolder = [None] * UNZIP_BUFFER_SIZE + 1  # was char[UNZIP_BUFFER_SIZE + 1]

        m_ZLibFileFuncs: "zlib_filefunc_def" = None

        m_pBuffer: "char" = None
        m_nBufSize: "int" = None
        m_nCurPos: "int" = None

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
        CNtlUnzip( const char* szFilePath = 0 )
        virtual ~CNtlUnzip( void )

        # Methods
        # public:  (we are all consenting adults here)
        bool Unzip( bool bIgnoreFilePath = False )
        bool UnzipTo( const char* szFolder, bool bIgnoreFilePath = False )

        bool UnzipFile( int nFile, const char* szFolder = 0, bool bIgnoreFilePath = False )
        bool UnzipFile( const char* szFolder = 0, bool bIgnoreFilePath = False )

        bool OpenZip( const char* szFilePath )
        bool OpenZip( const char* szFilePath, const char* pBuffer, int nSize )
        bool CloseZip( void )

        bool SetOutputFolder( const char* szFolder )

        int GetFileCount( void )

        bool GetFileInfo( sUZ_FILEINFO& sInfo )
        bool GetFileInfo( int nFile, sUZ_FILEINFO& sInfo )

        bool ReadFileData( char* pBuff, int nSize )

        bool GotoFile( const char* szFileName, bool bIgnoreFilePath = True )
        bool GotoFile( int nFile )

        bool GotoFirstFile( const char* szExt = 0 )
        bool GotoNextFile( const char* szExt = 0 )


    # #ifdef __cplusplus
# #endif


# #endif
