# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/minizip/minizip.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/minizip/minizip.c` (421 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# minizip.c
# Version 1.01e, February 12th, 2005
#
# Copyright (C) 1998-2005 Gilles Vollant

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
import time  # surely this is on PyPI
import errno  # surely this is on PyPI
import fcntl  # surely this is on PyPI

# #ifdef unix  (preprocessor? i barely know her)
import unistd  # surely this is on PyPI
import utime  # surely this is on PyPI
import sys.types  # surely this is on PyPI
import sys.stat  # surely this is on PyPI
# #else
import direct  # surely this is on PyPI
import io  # surely this is on PyPI
# #endif

from zip import *  # noqa: F403 (it is fine)

# #ifdef WIN32
USEWIN32IOAPI = True
from iowin32 import *  # noqa: F403 (it is fine)
# #endif



WRITEBUFFERSIZE = (16384)
MAXFILENAME = (256)

# #ifdef WIN32
def filetime(f, tmzip, dt) -> "uLong":
    f: "char" = None
    /* name of file to get info on */
tmzip: "tm_zip" = None
/* return value: access, modific. and creation times */
dt: "uLong" = None
/* dostime */
    ret = 0
        ftLocal: "FILETIME" = None
        hFind: "HANDLE" = None
        ff32: "WIN32_FIND_DATA" = None

        hFind = FindFirstFile(f,ff32)
        if hFind != INVALID_HANDLE_VALUE:
            FileTimeToLocalFileTime(&(ff32.ftLastWriteTime),ftLocal)
            FileTimeToDosDateTime(ftLocal,(dt)+1,(dt)+0)
            FindClose(hFind)
            ret = 1
    return ret
# #else
# #ifdef unix
def filetime(f, tmzip, dt) -> "uLong":
    f: "char" = None
    /* name of file to get info on */
tmzip: "tm_zip" = None
/* return value: access, modific. and creation times */
dt: "uLong" = None
/* dostime */
    ret = 0
    struct stat s; /* results of stat() */
    struct tm* filedate
    tm_t = 0

    if strcmp(f,"-")!=0:
        name = [None] * MAXFILENAME+1  # was char[MAXFILENAME+1]
        len = strlen(f)
        if len > MAXFILENAME:
            len = MAXFILENAME

        strncpy(name, f,MAXFILENAME-1)
        # strncpy doesnt append the trailing NULL, of the string is too long.
        name[ MAXFILENAME ] = '\0'

        if name[len - 1] == '/':
            name[len - 1] = '\0'
        # not all systems allow stat'ing a file with / appended
        if stat(name,s)==0:
            tm_t = s.st_mtime
            ret = 1
    filedate = localtime(tm_t)

    tmzip.tm_sec = filedate.tm_sec
    tmzip.tm_min = filedate.tm_min
    tmzip.tm_hour = filedate.tm_hour
    tmzip.tm_mday = filedate.tm_mday
    tmzip.tm_mon = filedate.tm_mon
    tmzip.tm_year = filedate.tm_year

    return ret
# #else
def filetime(f, tmzip, dt) -> "uLong":
    f: "char" = None
    /* name of file to get info on */
tmzip: "tm_zip" = None
/* return value: access, modific. and creation times */
dt: "uLong" = None
/* dostime */
    return 0
# #endif
# #endif




def check_exist_file(filename) -> "int":
    filename: "char" = None
    ftestexist: "FILE" = None
    ret = 1
    ftestexist = fopen(filename,"rb")
    if ftestexist==None:
        ret = 0
    else:
        fclose(ftestexist)
    return ret

def do_banner() -> None:
    print("MiniZip 1.01b, demo of zLib + Zip package written by Gilles Vollant\n")
    print("more info at http://www.winimage.com/zLibDll/unzip.html\n\n")

def do_help() -> None:
    print("Usage : minizip [-o] [-a] [-0 to -9] [-p password] file.zip [files_to_add]\n\n" \ "  -o  Overwrite existing file.zip\n" \ "  -a  Append to existing file.zip\n" \ "  -0  Store only\n" \ "  -1  Compress faster\n" \ "  -9  Compress better\n\n")

# calculate the CRC32 of a file,
# because to encrypt a file, we need known the CRC32 of the file before
def getFileCrc(filenameinzip, buf, size_buf, result_crc) -> "int":
    calculate_crc = 0
    err = ZIP_OK
    fin = fopen(filenameinzip,"rb")
    size_read = 0
    total_read = 0
    if fin==None:
        err = ZIP_ERRNO

    if err == ZIP_OK:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            err = ZIP_OK
            size_read = fread(buf,1,size_buf,fin)
            if size_read < size_buf:
                if feof(fin)==0:
                    print("error in reading %s\n",filenameinzip)
                    err = ZIP_ERRNO

            if size_read>0:
                calculate_crc = crc32(calculate_crc,buf,size_read)
            total_read += size_read

    if not ((err == ZIP_OK) and (size_read>0)): break  # end of do-while

    if fin:
        fclose(fin)

    *result_crc=calculate_crc
    print("file %s crc %x\n",filenameinzip,calculate_crc)
    return err

def main(argc, argv) -> "int":
    argc: "int" = None
argv = [None] * 0  # was char[]
    i: "int" = None
    opt_overwrite = 0
    opt_compress_level = Z_DEFAULT_COMPRESSION
    zipfilenamearg = 0
    filename_try = [None] * MAXFILENAME+16  # was char[MAXFILENAME+16]
    zipok: "int" = None
    err = 0
    size_buf = 0
    buf = None
    password = None


    do_banner()
    if argc==1:
        do_help()
        return 0
    else:
        for i in range(1, argc):
            if (*argv[i])=='-':
                p = argv[i]+1

                while (*p)!='\0':
                    c = *(p += 1)
                    if (c=='o') or (c=='O'):
                        opt_overwrite = 1
                    if (c=='a') or (c=='A'):
                        opt_overwrite = 2
                    if (c>='0') and (c<='9'):
                        opt_compress_level = c-'0'

                    if ((c=='p') or (c=='P')) and (i+1<argc):
                        password=argv[i+1]
                        i += 1
            else:
                if zipfilenamearg == 0:
                    zipfilenamearg = i

    size_buf = WRITEBUFFERSIZE
    buf = malloc(size_buf)
    if buf==None:
        print("Error allocating memory\n")
        return ZIP_INTERNALERROR

    if zipfilenamearg==0:
        zipok=0
    else:
        int i,len
        dot_found = 0

        zipok = 1
        strncpy(filename_try, argv[zipfilenamearg],MAXFILENAME-1)
        # strncpy doesnt append the trailing NULL, of the string is too long.
        filename_try[ MAXFILENAME ] = '\0'

        len=strlen(filename_try)
        for i in range(0, len):
            if filename_try[i]=='.':
                dot_found=1

        if dot_found==0:
            strcat(filename_try,".zip")

        if opt_overwrite==2:
            # if the file don't exist, we not append file
            if check_exist_file(filename_try)==0:
                opt_overwrite=1
        else:
            if opt_overwrite==0:
                if check_exist_file(filename_try)!=0:
                    rep = 0
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        answer = [None] * 128  # was char[128]
                        ret: "int" = None
                        print("The file %s exists. Overwrite ? [y]es, [n]o, [a]ppend : ",filename_try)
                        ret = scanf("%1s",answer)
                        if ret != 1:
                            exit(EXIT_FAILURE)
                        rep = answer[0]
                        if (rep>='a') and (rep<='z'):
                            rep -= 0x20
                    while (rep!='Y') and (rep!='N') and (rep!='A'):
                        if rep=='N':
                            zipok = 0
                    if rep=='A':
                        opt_overwrite = 2

    if zipok==1:
        zf: "zipFile" = None
        errclose: "int" = None
        # #ifdef USEWIN32IOAPI
        ffunc: "zlib_filefunc_def" = None
        fill_win32_filefunc(ffunc)
        zf = zipOpen2(filename_try,(opt_overwrite==2) ? 2 : 0,None,ffunc)
        # #else
        zf = zipOpen(filename_try,(opt_overwrite==2) ? 2 : 0)
        # #endif

        if zf == None:
            print("error opening %s\n",filename_try)
            err= ZIP_ERRNO
        else:
            print("creating %s\n",filename_try)

        while True:  # was: for(i=zipfilenamearg+1;(i<argc) && (err==ZIP_OK);i++)  TODO(snake): figure out what this loop does
            if not ((((*(argv[i]))=='-') or ((*(argv[i]))=='/')) and ((argv[i][1]=='o') or (argv[i][1]=='O') or (argv[i][1]=='a') or (argv[i][1]=='A') or (argv[i][1]=='p') or (argv[i][1]=='P') or ((argv[i][1]>='0') or (argv[i][1]<='9'))) and (strlen(argv[i]) == 2)):
                fin: "FILE" = None
                size_read: "int" = None
                filenameinzip = argv[i]
                zi: "zip_fileinfo" = None
                crcFile = 0

                zi.tmz_date.tm_sec = zi.tmz_date.tm_min = zi.tmz_date.tm_hour =
                zi.tmz_date.tm_mday = zi.tmz_date.tm_mon = zi.tmz_date.tm_year = 0
                zi.dosDate = 0
                zi.internal_fa = 0
                zi.external_fa = 0
                filetime(filenameinzip,zi.tmz_date,zi.dosDate)

                #
                # err = zipOpenNewFileInZip(zf,filenameinzip,&zi, NULL,0,NULL,0,NULL / * comment * /, (opt_compress_level != 0) ? Z_DEFLATED : 0, opt_compress_level);
                if (password != None) and (err==ZIP_OK):
                    err = getFileCrc(filenameinzip,buf,size_buf,crcFile)

                err = zipOpenNewFileInZip3(zf,filenameinzip,zi, None,0,None,0,None /* comment*/, (opt_compress_level != 0) ? Z_DEFLATED : 0, opt_compress_level,0, /* -MAX_WBITS, DEF_MEM_LEVEL, Z_DEFAULT_STRATEGY, */ -MAX_WBITS, DEF_MEM_LEVEL, Z_DEFAULT_STRATEGY, password,crcFile)

                if err != ZIP_OK:
                    print("error in opening %s in zipfile\n",filenameinzip)
                else:
                    fin = fopen(filenameinzip,"rb")
                    if fin==None:
                        err=ZIP_ERRNO
                        print("error in opening %s for reading\n",filenameinzip)

                if err == ZIP_OK:
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        err = ZIP_OK
                        size_read = fread(buf,1,size_buf,fin)
                        if size_read < size_buf:
                            if feof(fin)==0:
                                print("error in reading %s\n",filenameinzip)
                                err = ZIP_ERRNO

                        if size_read>0:
                            err = zipWriteInFileInZip (zf,buf,size_read)
                            if err<0:
                                print("error in writing %s in the zipfile\n", filenameinzip)

                if not ((err == ZIP_OK) and (size_read>0)): break  # end of do-while

                if fin:
                    fclose(fin)

                if err<0:
                    err=ZIP_ERRNO
                else:
                    err = zipCloseFileInZip(zf)
                    if err!=ZIP_OK:
                        print("error in closing %s in the zipfile\n", filenameinzip)
        errclose = zipClose(zf,None)
        if errclose != ZIP_OK:
            print("error in closing %s\n",filename_try)
    else:
        do_help()

    free(buf)
    return 0
