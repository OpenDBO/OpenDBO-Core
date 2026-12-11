# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/minizip/miniunz.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/minizip/miniunz.c` (586 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# miniunz.c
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
# #else
import direct  # surely this is on PyPI
import io  # surely this is on PyPI
# #endif

from unzip import *  # noqa: F403 (it is fine)

CASESENSITIVITY = (0)
WRITEBUFFERSIZE = (8192)
MAXFILENAME = (256)

# #ifdef WIN32
USEWIN32IOAPI = True
from iowin32 import *  # noqa: F403 (it is fine)
# #endif
#
# mini unzip, demo of unzip package
#
# usage :
# Usage : miniunz [-exvlo] file.zip [file_to_extract] [-d extractdir]
#
# list the file in the zipfile, and print the content of FILE_ID.ZIP or README.TXT
# if it exists


# change_file_date : change the date/time of a file
# filename : the filename of the file where date/time must be modified
# dosdate : the new date at the MSDos format (4 bytes)
# tmu_date : the SAME new date at the tm_unz format
def change_file_date(filename, dosdate, tmu_date) -> None:
    filename: "char" = None
dosdate: "uLong" = None
tmu_date: "tm_unz" = None
    # #ifdef WIN32
    hFile: "HANDLE" = None
    FILETIME ftm,ftLocal,ftCreate,ftLastAcc,ftLastWrite

    hFile = CreateFile(filename,GENERIC_READ | GENERIC_WRITE, 0,None,OPEN_EXISTING,0,None)
    GetFileTime(hFile,ftCreate,ftLastAcc,ftLastWrite)
    DosDateTimeToFileTime((dosdate>>16),dosdate,ftLocal)
    LocalFileTimeToFileTime(ftLocal,ftm)
    SetFileTime(hFile,ftm,ftLastAcc,ftm)
    CloseHandle(hFile)
    # #else
    # #ifdef unix
    struct utimbuf ut
    struct tm newdate
    newdate.tm_sec = tmu_date.tm_sec
    newdate.tm_min=tmu_date.tm_min
    newdate.tm_hour=tmu_date.tm_hour
    newdate.tm_mday=tmu_date.tm_mday
    newdate.tm_mon=tmu_date.tm_mon
    if tmu_date.tm_year > 1900:
        newdate.tm_year=tmu_date.tm_year - 1900
    else:
        newdate.tm_year=tmu_date.tm_year
    newdate.tm_isdst=-1

    ut.actime=ut.modtime=mktime(newdate)
    utime(filename,ut)
    # #endif
    # #endif


# mymkdir and change_file_date are not 100 % portable
# As I don't know well Unix, I wait feedback for the unix portion

def mymkdir(dirname) -> "int":
    dirname: "char" = None
    ret = 0
    # #ifdef WIN32
    ret = mkdir(dirname)
    # #else
    # #ifdef unix
    ret = mkdir (dirname,0775)
    # #endif
    # #endif
    return ret

def makedir(newdir) -> "int":
    newdir: "char" = None
    buffer: "char" = None
    p: "char" = None
    len = strlen(newdir)

    if len <= 0:
        return 0

    buffer = malloc(len+1)
    strcpy(buffer,newdir)

    if buffer[len-1] == '/':
        buffer[len-1] = '\0'
    if mymkdir(buffer) == 0:
        free(buffer)
        return 1

    p = buffer+1
    while 1:
        hold: "char" = None

        while *p and *p != '\\' and *p != '/':
            p += 1
        hold = *p
        *p = 0
        if (mymkdir(buffer) == -1) and (errno == ENOENT):
            print("couldn't create directory %s\n",buffer)
            free(buffer)
            return 0
        if hold == 0:
            break
        *p += 1 = hold
    free(buffer)
    return 1

def do_banner() -> None:
    print("MiniUnz 1.01b, demo of zLib + Unz package written by Gilles Vollant\n")
    print("more info at http://www.winimage.com/zLibDll/unzip.html\n\n")

def do_help() -> None:
    print("Usage : miniunz [-e] [-x] [-v] [-l] [-o] [-p password] file.zip [file_to_extr.] [-d extractdir]\n\n" \ "  -e  Extract without pathname (junk paths)\n" \ "  -x  Extract with pathname\n" \ "  -v  list files\n" \ "  -l  list files\n" \ "  -d  directory to extract into\n" \ "  -o  overwrite files without prompting\n" \ "  -p  extract crypted file using password\n\n")


def do_list(uf) -> "int":
    uf: "unzFile" = None
    i: "uLong" = None
    gi: "unz_global_info" = None
    err: "int" = None

    err = unzGetGlobalInfo (uf,gi)
    if err!=UNZ_OK:
        print("error %d with zipfile in unzGetGlobalInfo \n",err)
    print(" Length  Method   Size  Ratio   Date    Time   CRC-32     Name\n")
    print(" ------  ------   ----  -----   ----    ----   ------     ----\n")
    for i in range(0, gi.number_entry):
        filename_inzip = [None] * 256  # was char[256]
        file_info: "unz_file_info" = None
        ratio = 0
        string_method: "char" = None
        charCrypt = ' '
        err = unzGetCurrentFileInfo(uf,file_info,filename_inzip,len(filename_inzip),None,0,None,0)
        if err!=UNZ_OK:
            print("error %d with zipfile in unzGetCurrentFileInfo\n",err)
            break
        if file_info.uncompressed_size>0:
            ratio = (file_info.compressed_size*100)/file_info.uncompressed_size

        # display a '*' if the file is crypted
        if (file_info.flag & 1) != 0:
            charCrypt='*'

        if file_info.compression_method==0:
            string_method="Stored"
        else:
            if file_info.compression_method==Z_DEFLATED:
                iLevel = ((file_info.flag & 0x6)/2)
                if iLevel==0:
                    string_method="Defl:N"
                elif iLevel==1:
                    string_method="Defl:X"
                elif (iLevel==2) or (iLevel==3):
                    string_method="Defl:F"
                    /* 2:fast , 3 : extra fast*/
        else:
            string_method="Unkn. "

        print("%7lu  %6s%c%7lu %3lu%%  %2.2lu-%2.2lu-%2.2lu  %2.2lu:%2.2lu  %8.8lx   %s\n", file_info.uncompressed_size,string_method, charCrypt, file_info.compressed_size, ratio, file_info.tmu_date.tm_mon + 1, file_info.tmu_date.tm_mday, file_info.tmu_date.tm_year % 100, file_info.tmu_date.tm_hour,file_info.tmu_date.tm_min, file_info.crc,filename_inzip)
        if (i+1)<gi.number_entry:
            err = unzGoToNextFile(uf)
            if err!=UNZ_OK:
                print("error %d with zipfile in unzGoToNextFile\n",err)
                break

    return 0


def do_extract_currentfile(uf, popt_extract_without_path, popt_overwrite, password) -> "int":
    uf: "unzFile" = None
popt_extract_without_path: "int" = None
popt_overwrite: "int" = None
password: "char" = None
    filename_inzip = [None] * 256  # was char[256]
    filename_withoutpath: "char" = None
    p: "char" = None
    err = UNZ_OK
    fout = None
    buf: "void" = None
    size_buf: "uInt" = None

    file_info: "unz_file_info" = None
    ratio = 0
    err = unzGetCurrentFileInfo(uf,file_info,filename_inzip,len(filename_inzip),None,0,None,0)

    if err!=UNZ_OK:
        print("error %d with zipfile in unzGetCurrentFileInfo\n",err)
        return err

    size_buf = WRITEBUFFERSIZE
    buf = malloc(size_buf)
    if buf==None:
        print("Error allocating memory\n")
        return UNZ_INTERNALERROR

    p = filename_withoutpath = filename_inzip
    while (*p) != '\0':
        if ((*p)=='/') or ((*p)=='\\'):
            filename_withoutpath = p+1
        p += 1

    if (*filename_withoutpath)=='\0':
        if (*popt_extract_without_path)==0:
            print("creating directory: %s\n",filename_inzip)
            mymkdir(filename_inzip)
    else:
        write_filename: "char" = None
        skip = 0

        if (*popt_extract_without_path)==0:
            write_filename = filename_inzip
        else:
            write_filename = filename_withoutpath

        err = unzOpenCurrentFilePassword(uf,password)
        if err!=UNZ_OK:
            print("error %d with zipfile in unzOpenCurrentFilePassword\n",err)

        if ((*popt_overwrite)==0) and (err==UNZ_OK):
            rep = 0
            ftestexist: "FILE" = None
            ftestexist = fopen(write_filename,"rb")
            if ftestexist!=None:
                fclose(ftestexist)
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    answer = [None] * 128  # was char[128]
                    ret: "int" = None

                    print("The file %s exists. Overwrite ? [y]es, [n]o, [A]ll: ",write_filename)
                    ret = scanf("%1s",answer)
                    if ret != 1:
                        exit(EXIT_FAILURE)
                    rep = answer[0]
                    if (rep>='a') and (rep<='z'):
                        rep -= 0x20
                while (rep!='Y') and (rep!='N') and (rep!='A'):
                    pass  # TODO(snake): port the rest of this

                if rep == 'N':
                    skip = 1

            if rep == 'A':
                *popt_overwrite=1

        if (skip==0) and (err==UNZ_OK):
            fout=fopen(write_filename,"wb")

            # some zipfile don't contain directory alone before file
            if (fout==None) and ((*popt_extract_without_path)==0) and (filename_withoutpath!=filename_inzip):
                c = *(filename_withoutpath-1)
                *(filename_withoutpath-1)='\0'
                makedir(write_filename)
                *(filename_withoutpath-1)=c
                fout=fopen(write_filename,"wb")

            if fout==None:
                print("error opening %s\n",write_filename)

        if fout!=None:
            print(" extracting: %s\n",write_filename)

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                err = unzReadCurrentFile(uf,buf,size_buf)
                if err<0:
                    print("error %d with zipfile in unzReadCurrentFile\n",err)
                    break
                if err>0:
                    if fwrite(buf,err,1,fout)!=1:
                        print("error in writing extracted file\n")
                        err=UNZ_ERRNO
                        break
            while err>0:
                if fout:
                    fclose(fout)

            if err==0:
                change_file_date(write_filename,file_info.dosDate, file_info.tmu_date)

        if err==UNZ_OK:
            err = unzCloseCurrentFile (uf)
            if err!=UNZ_OK:
                print("error %d with zipfile in unzCloseCurrentFile\n",err)
        else:
            unzCloseCurrentFile(uf); /* don't lose the error */

    free(buf)
    return err


def do_extract(uf, opt_extract_without_path, opt_overwrite, password) -> "int":
    uf: "unzFile" = None
opt_extract_without_path: "int" = None
opt_overwrite: "int" = None
password: "char" = None
    i: "uLong" = None
    gi: "unz_global_info" = None
    err: "int" = None
    fout = None

    err = unzGetGlobalInfo (uf,gi)
    if err!=UNZ_OK:
        print("error %d with zipfile in unzGetGlobalInfo \n",err)

    for i in range(0, gi.number_entry):
        if do_extract_currentfile(uf,opt_extract_without_path, opt_overwrite, password) != UNZ_OK:
            break

        if (i+1)<gi.number_entry:
            err = unzGoToNextFile(uf)
            if err!=UNZ_OK:
                print("error %d with zipfile in unzGoToNextFile\n",err)
                break

    return 0

def do_extract_onefile(uf, filename, opt_extract_without_path, opt_overwrite, password) -> "int":
    uf: "unzFile" = None
filename: "char" = None
opt_extract_without_path: "int" = None
opt_overwrite: "int" = None
password: "char" = None
    err = UNZ_OK
    if unzLocateFile(uf,filename,CASESENSITIVITY)!=UNZ_OK:
        print("file %s not found in the zipfile\n",filename)
        return 2

    if do_extract_currentfile(uf,opt_extract_without_path, opt_overwrite, password) == UNZ_OK:
        return 0
    else:
        return 1


def main(argc, argv) -> "int":
    argc: "int" = None
argv = [None] * 0  # was char[]
    zipfilename = None
    filename_to_extract = None
    password = None
    filename_try = ""
    i: "int" = None
    opt_do_list = 0
    opt_do_extract = 1
    opt_do_extract_withoutpath = 0
    opt_overwrite = 0
    opt_extractdir = 0
    dirname = None
    uf = None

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
                    if (c=='l') or (c=='L'):
                        opt_do_list = 1
                    if (c=='v') or (c=='V'):
                        opt_do_list = 1
                    if (c=='x') or (c=='X'):
                        opt_do_extract = 1
                    if (c=='e') or (c=='E'):
                        opt_do_extract = opt_do_extract_withoutpath = 1
                    if (c=='o') or (c=='O'):
                        opt_overwrite=1
                    if (c=='d') or (c=='D'):
                        opt_extractdir=1
                        dirname=argv[i+1]

                    if ((c=='p') or (c=='P')) and (i+1<argc):
                        password=argv[i+1]
                        i += 1
            else:
                if zipfilename == None:
                    zipfilename = argv[i]
                elif (filename_to_extract==None) and (not opt_extractdir):
                    filename_to_extract = argv[i]

    if zipfilename!=None:

        # #ifdef USEWIN32IOAPI
        ffunc: "zlib_filefunc_def" = None
        # #endif

        strncpy(filename_try, zipfilename,MAXFILENAME-1)
        # strncpy doesnt append the trailing NULL, of the string is too long.
        filename_try[ MAXFILENAME ] = '\0'

        # #ifdef USEWIN32IOAPI
        fill_win32_filefunc(ffunc)
        uf = unzOpen2(zipfilename,ffunc)
        # #else
        uf = unzOpen(zipfilename)
        # #endif
        if uf==None:
            strcat(filename_try,".zip")
            # #ifdef USEWIN32IOAPI
            uf = unzOpen2(filename_try,ffunc)
            # #else
            uf = unzOpen(filename_try)
            # #endif

    if uf==None:
        print("Cannot open %s or %s.zip\n",zipfilename,zipfilename)
        return 1
    print("%s opened\n",filename_try)

    if opt_do_list==1:
        return do_list(uf)
    elif opt_do_extract==1:
        if opt_extractdir and chdir(dirname):
            print("Error changing into %s, aborting\n", dirname)
            exit(-1)

        if filename_to_extract == None:
            return do_extract(uf,opt_do_extract_withoutpath,opt_overwrite,password)
        else:
            return do_extract_onefile(uf,filename_to_extract, opt_do_extract_withoutpath,opt_overwrite,password)
    unzCloseCurrentFile(uf)

    return 0
