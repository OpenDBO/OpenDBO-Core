# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/infutil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/infutil.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# infutil.h -- types and macros common to blocks and codes
# Copyright (C) 1995-1998 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

# WARNING: this file should *not* be used by applications. It is
# part of the implementation of the compression library and is
# subject to change. Applications should only use zlib.h.

# #ifndef _INFUTIL_H  (preprocessor? i barely know her)
_INFUTIL_H = True

# typedef enum  (no idea what this block is)
if True:
    TYPE, /* get type bits (3, including end bit) */
    LENS, /* get lengths for stored */
    STORED, /* processing stored block */
    TABLE, /* get table lengths */
    BTREE, /* get bit lengths tree for a dynamic block */
    DTREE, /* get length, distance trees for a dynamic block */
    CODES, /* processing fixed or dynamic block */
    DRY, /* output remaining window bytes */
    DONE, /* finished last block, done */
    BAD} /* got a data error -= 1stuck here */
    inflate_block_mode

    # inflate blocks semi-private state
    @dataclass  # was a struct
    class inflate_blocks_state:

        # mode
        self.mode: "inflate_block_mode" = None
        /* current inflate_block mode */

        # mode dependent information
        # union  (no idea what this block is)
        if True:
            left: "uInt" = None
            /* if STORED, bytes left to copy */
            # struct  (no idea what this block is)
            if True:
                uInt table; /* table lengths (14 bits) */
                uInt index; /* index into blens (or border) */
                blens: "uIntf" = None
                /* bit lengths of codes */
                bb: "uInt" = None
                /* bit length tree depth */
                tb: "inflate_huft" = None
                /* bit length decoding tree */
            /* if DTREE, decoding info for trees */
            # struct  (no idea what this block is)
            if True:
                inflate_codes_statef
                *codes
            /* if CODES, current state */
        /* submode */
        self.last: "uInt" = None
        /* True if self block is the last block */

        # mode independent information
        self.bitk: "uInt" = None
        /* bits in bit buffer */
        self.bitb: "uLong" = None
        /* bit buffer */
        self.hufts: "inflate_huft" = None
        /* single malloc for tree space */
        self.window: "Bytef" = None
        /* sliding window */
        self.end: "Bytef" = None
        /* one byte after sliding window */
        self.read: "Bytef" = None
        /* window read pointer */
        self.write: "Bytef" = None
        /* window write pointer */
        self.checkfn: "check_func" = None
        /* check function */
        self.check: "uLong" = None
        /* check on output */



    # defines for inflate input/output
    # update pointers and return
    UPDBITS = {s.bitb=b;s.bitk=k;}
    UPDIN = {z.avail_in=n;z.total_in+=p-z.next_in;z.next_in=p;}
    UPDOUT = {s.write=q;}
    UPDATE = {UPDBITS UPDIN UPDOUT}
    LEAVE = {UPDATE return inflate_flush(s,z,r);}
    # get bytes and bits
    LOADIN = {p=z.next_in;n=z.avail_in;b=s.bitb;k=s.bitk;}
    NEEDBYTE = {ifr=Z_OK;else LEAVE}
    NEXTBYTE = (n -= 1,*p += 1)
    NEEDBITS = lambda j: {while(k<(j)){NEEDBYTE;b|=(NEXTBYTE)<<k;k+=8;}}
    DUMPBITS = lambda j: {b>>=(j);k-=(j);}
    # output bytes
    WAVAIL = (q<s.read?s.read-q-1:s.end-q)
    LOADOUT = {q=s.write;m=WAVAIL;}
    WRAP = {if(q==s.end and s.read!=s.window){q=s.window;m=WAVAIL;}}
    FLUSH = {UPDOUT r=inflate_flush(s,z,r); LOADOUT}
    NEEDOUT = {if(m==0){WRAP if(m==0){FLUSH WRAP if(m==0) LEAVE}}r=Z_OK;}
    OUTBYTE = lambda a: {*q += 1=(a);m -= 1;}
    # load local pointers
    LOAD = {LOADIN LOADOUT}

    # masks for lower bits (size given to avoid silly warnings with Visual C++)
    inflate_mask = [None] * 17  # was uInt[17]

    # copy as much as possible from the sliding window to the output area
    extern int inflate_flush OF(( inflate_blocks_statef *, z_streamp , int))

    @dataclass  # was a struct
    class internal_state:
        self.dummy: "int" = None

    # #endif
