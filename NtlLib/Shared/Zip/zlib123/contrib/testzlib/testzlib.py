# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/testzlib/testzlib.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/testzlib/testzlib.c` (276 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import windows  # surely this is on PyPI

from zlib import *  # noqa: F403 (it is fine)


def MyDoMinus64(R, A, B) -> None:
    R.HighPart = A.HighPart - B.HighPart
    if A.LowPart >= B.LowPart:
        R.LowPart = A.LowPart - B.LowPart
    else:
        R.LowPart = A.LowPart - B.LowPart
        R.HighPart -= 1

# #ifdef _M_X64  (preprocessor? i barely know her)
# see http://msdn2.microsoft.com/library/twchhe95(en-us,vs.80).aspx for __rdtsc
def __rdtsc() -> "__int64": ...
def BeginCountRdtsc(pbeginTime64) -> None:
    #   printf("rdtsc = %I64x\n",__rdtsc());
    pbeginTime64.QuadPart=__rdtsc()

def GetResRdtsc(beginTime64, fComputeTimeQueryPerf) -> "LARGE_INTEGER":
    LIres: "LARGE_INTEGER" = None
    res = __rdtsc()-((beginTime64.QuadPart))
    LIres.QuadPart=res
    # printf("rdtsc = %I64x\n",__rdtsc());
    return LIres
# #else
# #ifdef _M_IX86
def myGetRDTSC32(pbeginTime64) -> None:
    DWORD dwEdx,dwEax
    _asm
        rdtsc
        mov dwEax,eax
        mov dwEdx,edx
    pbeginTime64.LowPart=dwEax
    pbeginTime64.HighPart=dwEdx

def BeginCountRdtsc(pbeginTime64) -> None:
    myGetRDTSC32(pbeginTime64)

def GetResRdtsc(beginTime64, fComputeTimeQueryPerf) -> "LARGE_INTEGER":
    LARGE_INTEGER LIres,endTime64
    myGetRDTSC32(endTime64)

    LIres.LowPart=LIres.HighPart=0
    MyDoMinus64(LIres,endTime64,beginTime64)
    return LIres
# #else
def myGetRDTSC32(pbeginTime64) -> None:
    pass  # TODO(snake): port the rest of this

def BeginCountRdtsc(pbeginTime64) -> None:
    pass  # TODO(snake): port the rest of this

def GetResRdtsc(beginTime64, fComputeTimeQueryPerf) -> "LARGE_INTEGER":
    lr: "LARGE_INTEGER" = None
    lr.QuadPart=0
    return lr
# #endif
# #endif

def BeginCountPerfCounter(pbeginTime64, fComputeTimeQueryPerf) -> None:
    if (not fComputeTimeQueryPerf) or (not QueryPerformanceCounter(pbeginTime64)):
        pbeginTime64.LowPart = GetTickCount()
        pbeginTime64.HighPart = 0

def GetMsecSincePerfCounter(beginTime64, fComputeTimeQueryPerf) -> "DWORD":
    LARGE_INTEGER endTime64,ticksPerSecond,ticks
    DWORDLONG ticksShifted,tickSecShifted
    dwLog = 16+0
    dwRet: "DWORD" = None
    if (not fComputeTimeQueryPerf) or (not QueryPerformanceCounter(endTime64)):
        dwRet = (GetTickCount() - beginTime64.LowPart)*1
    else:
        MyDoMinus64(ticks,endTime64,beginTime64)
        QueryPerformanceFrequency(ticksPerSecond)


            ticksShifted = Int64ShrlMod32(*(DWORDLONG*)&ticks,dwLog)
            tickSecShifted = Int64ShrlMod32(*(DWORDLONG*)&ticksPerSecond,dwLog)


        dwRet = (((ticksShifted)*1000)/(tickSecShifted))
        dwRet *=1
    return dwRet

def ReadFileMemory(filename, plFileSize, pFilePtr) -> "int":
    stream: "FILE" = None
    ptr: "void" = None
    retVal = 1
    stream=fopen(filename, "rb")
    if stream==None:
        return 0

    fseek(stream,0,SEEK_END)

    *plFileSize=ftell(stream)
    fseek(stream,0,SEEK_SET)
    ptr=malloc((*plFileSize)+1)
    if ptr==None:
        retVal=0
    else:
        if fread(ptr, 1, *plFileSize,stream) != (*plFileSize):
            retVal=0
    fclose(stream)
    *pFilePtr=ptr
    return retVal

def main(argc, argv) -> "int":
    BlockSizeCompress = 0x8000
    BlockSizeUncompress = 0x8000
    cprLevel = Z_DEFAULT_COMPRESSION
    lFileSize: "long" = None
    FilePtr: "char" = None
    lBufferSizeCpr: "long" = None
    lBufferSizeUncpr: "long" = None
    lCompressedSize = 0
    CprPtr: "char" = None
    UncprPtr: "char" = None
    long lSizeCpr,lSizeUncpr
    DWORD dwGetTick,dwMsecQP
    LARGE_INTEGER li_qp,li_rdtsc,dwResRdtsc

    if argc<=1:
        print("run TestZlib <File> [BlockSizeCompress] [BlockSizeUncompress] [compres. level]\n")
        return 0

    if ReadFileMemory(argv[1],lFileSize,FilePtr)==0:
        print("error reading %s\n",argv[1])
        return 1
    else:
        print("file %s read, %u bytes\n",argv[1],lFileSize)

    if argc>=3:
        BlockSizeCompress=atol(argv[2])

    if argc>=4:
        BlockSizeUncompress=atol(argv[3])

    if argc>=5:
        cprLevel=atol(argv[4])

    lBufferSizeCpr = lFileSize + (lFileSize/0x10) + 0x200
    lBufferSizeUncpr = lBufferSizeCpr

    CprPtr=malloc(lBufferSizeCpr + BlockSizeCompress)

    BeginCountPerfCounter(li_qp,True)
    dwGetTick=GetTickCount()
    BeginCountRdtsc(li_rdtsc)
        zcpr: "z_stream" = None
        ret = Z_OK
        lOrigToDo = lFileSize
        lOrigDone = 0
        step = 0
        memset(zcpr,0,len(z_stream))
        deflateInit(zcpr,cprLevel)

        zcpr.next_in = FilePtr
        zcpr.next_out = CprPtr


        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            all_read_before = zcpr.total_in
            zcpr.avail_in = min(lOrigToDo,BlockSizeCompress)
            zcpr.avail_out = BlockSizeCompress
            ret=deflate(zcpr,(zcpr.avail_in==lOrigToDo) ? Z_FINISH : Z_SYNC_FLUSH)
            lOrigDone += (zcpr.total_in-all_read_before)
            lOrigToDo -= (zcpr.total_in-all_read_before)
            step += 1
        if not (ret==Z_OK): break  # end of do-while

        lSizeCpr=zcpr.total_out
        deflateEnd(zcpr)
        dwGetTick=GetTickCount()-dwGetTick
        dwMsecQP=GetMsecSincePerfCounter(li_qp,True)
        dwResRdtsc=GetResRdtsc(li_rdtsc,True)
        print("total compress size = %u, in %u step\n",lSizeCpr,step)
        print("time = %u msec = %f sec\n",dwGetTick,dwGetTick/(double)1000.)
        print("defcpr time QP = %u msec = %f sec\n",dwMsecQP,dwMsecQP/(double)1000.)
        print("defcpr result rdtsc = %I64x\n\n",dwResRdtsc.QuadPart)

    CprPtr=realloc(CprPtr,lSizeCpr)
    UncprPtr=malloc(lBufferSizeUncpr + BlockSizeUncompress)

    BeginCountPerfCounter(li_qp,True)
    dwGetTick=GetTickCount()
    BeginCountRdtsc(li_rdtsc)
        zcpr: "z_stream" = None
        ret = Z_OK
        lOrigToDo = lSizeCpr
        lOrigDone = 0
        step = 0
        memset(zcpr,0,len(z_stream))
        inflateInit(zcpr)

        zcpr.next_in = CprPtr
        zcpr.next_out = UncprPtr


        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            all_read_before = zcpr.total_in
            zcpr.avail_in = min(lOrigToDo,BlockSizeUncompress)
            zcpr.avail_out = BlockSizeUncompress
            ret=inflate(zcpr,Z_SYNC_FLUSH)
            lOrigDone += (zcpr.total_in-all_read_before)
            lOrigToDo -= (zcpr.total_in-all_read_before)
            step += 1
        if not (ret==Z_OK): break  # end of do-while

        lSizeUncpr=zcpr.total_out
        inflateEnd(zcpr)
        dwGetTick=GetTickCount()-dwGetTick
        dwMsecQP=GetMsecSincePerfCounter(li_qp,True)
        dwResRdtsc=GetResRdtsc(li_rdtsc,True)
        print("total uncompress size = %u, in %u step\n",lSizeUncpr,step)
        print("time = %u msec = %f sec\n",dwGetTick,dwGetTick/(double)1000.)
        print("uncpr  time QP = %u msec = %f sec\n",dwMsecQP,dwMsecQP/(double)1000.)
        print("uncpr  result rdtsc = %I64x\n\n",dwResRdtsc.QuadPart)

    if lSizeUncpr==lFileSize:
        if memcmp(FilePtr,UncprPtr,lFileSize)==0:
            print("compare ok\n")


    return 0
