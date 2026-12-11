# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/deflate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/deflate.h` (332 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# deflate.h -- internal compression state
# Copyright (C) 1995-2004 Jean-loup Gailly
# For conditions of distribution and use, see copyright notice in zlib.h

# WARNING: this file should *not* be used by applications. It is
# part of the implementation of the compression library and is
# subject to change. Applications should only use zlib.h.

# @(#) $Id$

# #ifndef DEFLATE_H  (preprocessor? i barely know her)
DEFLATE_H = True

from zutil import *  # noqa: F403 (it is fine)

# define NO_GZIP when compiling if you want to disable gzip header and
# trailer creation by deflate().  NO_GZIP would be used to avoid linking in
# the crc code when it is not needed.  For shared libraries, gzip encoding
# should be left enabled.
# #ifndef NO_GZIP
GZIP = True
# #endif

# ===========================================================================
# Internal compression state.

LENGTH_CODES = 29
# number of length codes, not counting the special END_BLOCK code

LITERALS = 256
# number of literal bytes 0..255

L_CODES = (LITERALS+1+LENGTH_CODES)
# number of Literal or Length codes, including the END_BLOCK code

D_CODES = 30
# number of distance codes

BL_CODES = 19
# number of codes used to transfer the bit lengths

HEAP_SIZE = (2*L_CODES+1)
# maximum heap size

MAX_BITS = 15
# All codes must not exceed MAX_BITS bits

INIT_STATE = 42
EXTRA_STATE = 69
NAME_STATE = 73
COMMENT_STATE = 91
HCRC_STATE = 103
BUSY_STATE = 113
FINISH_STATE = 666
# Stream status


# Data structure describing a single value and its code string.
@dataclass  # was a struct
class ct_data_s:
    # union  (no idea what this block is)
    if True:
        freq: "ush" = None
        /* frequency count */
        code: "ush" = None
        /* bit string */
    # union  (no idea what this block is)
    if True:
        dad: "ush" = None
        /* father node in Huffman tree */
        len: "ush" = None
        /* length of bit string */
ct_data: "FAR" = None

Freq = fc.freq
Code = fc.code
Dad = dl.dad
Len = dl.len

static_tree_desc = struct static_tree_desc_s

@dataclass  # was a struct
class tree_desc_s:
    self.dyn_tree: "ct_data" = None
    /* the dynamic tree */
    self.max_code: "int" = None
    /* largest code with non zero frequency */
    self.stat_desc: "static_tree_desc" = None
    /* the corresponding static tree */
tree_desc: "FAR" = None

Pos = ush
Posf = Pos FAR
IPos = unsigned

# A Pos is an index in the character window. We use short instead of int to
# save space in the various tables. IPos is used only for parameter passing.

@dataclass  # was a struct
class internal_state:
    self.strm: "z_streamp" = None
    /* pointer back to self zlib stream */
    self.status: "int" = None
    /* as the name implies */
    self.pending_buf: "Bytef" = None
    /* output still pending */
    self.pending_buf_size: "ulg" = None
    /* size of pending_buf */
    self.pending_out: "Bytef" = None
    /* next pending byte to output to the stream */
    self.pending: "uInt" = None
    /* nb of bytes in the pending buffer */
    self.wrap: "int" = None
    /* bit 0 True for zlib, bit 1 True for gzip */
    self.gzhead: "gz_headerp" = None
    /* gzip header information to write */
    self.gzindex: "uInt" = None
    /* where in extra, name, or comment */
    Byte method; /* STORED (for zip only) or DEFLATED */
    self.last_flush: "int" = None
    /* value of flush param for previous deflate call */

    # used by deflate.c:

    uInt w_size; /* LZ77 window size (32K by default) */
    uInt w_bits; /* log2(8..16) */
    self.w_mask: "uInt" = None
    /* w_size - 1 */

    self.window: "Bytef" = None
    # Sliding window. Input bytes are read into the second half of the window,
    # and move to the first half later to keep a dictionary of at least wSize
    # bytes. With this organization, matches are limited to a distance of
    # wSize-MAX_MATCH bytes, but this ensures that IO is always
    # performed with a length multiple of the block size. Also, it limits
    # the window size to 64K, which is quite useful on MSDOS.
    # To do: use the user input buffer as sliding window.

    self.window_size: "ulg" = None
    # Actual size of window: 2*wSize, except when the user input buffer
    # is directly used as sliding window.

    self.prev: "Posf" = None
    # Link to older string with same hash index. To limit the size of this
    # array to 64K, this link is maintained only for the last 32K strings.
    # An index in this array is thus a window index modulo 32K.

    self.head: "Posf" = None
    /* Heads of the hash chains or NIL. */

    self.ins_h: "uInt" = None
    /* hash index of string to be inserted */
    self.hash_size: "uInt" = None
    /* number of elements in hash table */
    uInt hash_bits; /* log2(hash_size) */
    self.hash_mask: "uInt" = None
    /* hash_size-1 */

    self.hash_shift: "uInt" = None
    # Number of bits by which ins_h must be shifted at each input
    # step. It must be such that after MIN_MATCH steps, the oldest
    # byte no longer takes part in the hash key, that is:
    # hash_shift * MIN_MATCH >= hash_bits

    self.block_start: "long" = None
    # Window position at the beginning of the current output block. Gets
    # negative when the window is moved backwards.

    self.match_length: "uInt" = None
    /* length of best match */
    self.prev_match: "IPos" = None
    /* previous match */
    self.match_available: "int" = None
    /* set if previous match exists */
    self.strstart: "uInt" = None
    /* start of string to insert */
    self.match_start: "uInt" = None
    /* start of matching string */
    self.lookahead: "uInt" = None
    /* number of valid bytes ahead in window */

    self.prev_length: "uInt" = None
    # Length of the best match at previous step. Matches not greater than this
    # are discarded. This is used in the lazy match evaluation.

    self.max_chain_length: "uInt" = None
    # To speed up deflation, hash chains are never searched beyond this
    # length.  A higher limit improves compression ratio but degrades the
    # speed.

    self.max_lazy_match: "uInt" = None
    # Attempt to find a better match only when the current match is strictly
    # smaller than this value. This mechanism is used only for compression
    # levels >= 4.
    max_insert_length = max_lazy_match
    # Insert new strings in the hash table only if the match length is not
    # greater than this length. This saves time but degrades compression.
    # max_insert_length is used only for compression levels <= 3.

    int level; /* compression level (1..9) */
    self.strategy: "int" = None
    /* favor or force Huffman coding*/

    self.good_match: "uInt" = None
    # Use a faster search when the previous match is longer than this

    self.nice_match: "int" = None
    /* Stop searching when current match exceeds self */

    # used by trees.c:
    # Didn't use ct_data typedef below to supress compiler warning
    struct ct_data_s dyn_ltree[HEAP_SIZE]
    /* literal and length tree */
    struct ct_data_s dyn_dtree[2*D_CODES+1]
    /* distance tree */
    struct ct_data_s bl_tree[2*BL_CODES+1]
    /* Huffman tree for bit lengths */

    struct tree_desc_s l_desc
    /* desc. for literal tree */
    struct tree_desc_s d_desc
    /* desc. for distance tree */
    struct tree_desc_s bl_desc
    /* desc. for bit length tree */

    self.bl_count = [None] * MAX_BITS+1  # was ush[MAX_BITS+1]
    # number of codes at each bit length for an optimal tree

    self.heap = [None] * 2*L_CODES+1  # was int[2*L_CODES+1]
    /* heap used to build the Huffman trees */
    self.heap_len: "int" = None
    /* number of elements in the heap */
    self.heap_max: "int" = None
    /* element of largest frequency */
    # The sons of heap[n] are heap[2*n] and heap[2*n+1]. heap[0] is not used.
    # The same heap array is used to build all trees.

    self.depth = [None] * 2*L_CODES+1  # was uch[2*L_CODES+1]
    # Depth of each subtree used as tie breaker for trees of equal frequency

    self.l_buf: "uchf" = None
    /* buffer for literals or lengths */

    self.lit_bufsize: "uInt" = None
    # Size of match buffer for literals/lengths.  There are 4 reasons for
    # limiting lit_bufsize to 64K:
    # - frequencies can be kept in 16 bit counters
    # - if compression is not successful for the first block, all input
    # data is still in the window so we can still emit a stored block even
    # when input comes from standard input.  (This can also be done for
    # all blocks if lit_bufsize is not greater than 32K.)
    # - if compression is not successful for a file smaller than 64K, we can
    # even emit a stored file instead of a stored block (saving 5 bytes).
    # This is applicable only for zip (not gzip or zlib).
    # - creating new Huffman trees less frequently may not provide fast
    # adaptation to changes in the input data statistics. (Take for
    # example a binary file with poorly compressible code followed by
    # a highly compressible string table.) Smaller buffer sizes give
    # fast adaptation but have of course the overhead of transmitting
    # trees more frequently.
    # - I can't count above 4

    self.last_lit: "uInt" = None
    /* running index in l_buf */

    self.d_buf: "ushf" = None
    # Buffer for distances. To simplify the code, d_buf and l_buf have
    # the same number of elements. To use different lengths, an extra flag
    # array would be necessary.

    self.opt_len: "ulg" = None
    /* bit length of current block with optimal trees */
    self.static_len: "ulg" = None
    /* bit length of current block with static trees */
    self.matches: "uInt" = None
    /* number of string matches in current block */
    self.last_eob_len: "int" = None
    /* bit length of EOB code for last block */

    # #ifdef DEBUG
    self.compressed_len: "ulg" = None
    /* total bit length of compressed file mod 2^32 */
    self.bits_sent: "ulg" = None
    /* bit length of compressed data sent mod 2^32 */
    # #endif

    self.bi_buf: "ush" = None
    # Output buffer. bits are inserted starting at the bottom (least
    # significant bits).
    self.bi_valid: "int" = None
    # Number of valid bits in bi_buf.  All bits above the last valid bit
    # are always zero.

deflate_state: "FAR" = None

# Output a byte on the stream.
# IN assertion: there is enough room in pending_buf.
put_byte = lambda s, c: {s.pending_buf[s.pending += 1] = (c);}


MIN_LOOKAHEAD = (MAX_MATCH+MIN_MATCH+1)
# Minimum amount of lookahead, except at the end of the input file.
# See deflate.c for comments about the MIN_MATCH+1.

MAX_DIST = lambda s: ((s).w_size-MIN_LOOKAHEAD)
# In order to simplify the code, particularly on 16 bit machines, match
# distances are limited to MAX_DIST instead of WSIZE.

# in trees.c
def OF(s) -> "void _tr_init": ...
def OF(lc) -> "int _tr_tally": ...
def OF(eof) -> "void _tr_flush_block": ...
def OF(s) -> "void _tr_align": ...
def OF(eof) -> "void _tr_stored_block": ...

d_code = lambda dist: None
((dist) < 256 ? _dist_code[dist] : _dist_code[256+((dist)>>7)])
# Mapping from a distance to a distance code. dist is the distance - 1 and
# must not have side effects. _dist_code[256] and _dist_code[257] are never
# used.

# #ifndef DEBUG
# Inline versions of _tr_tally for speed:

# #if defined(GEN_TREES_H) || !defined(STDC)
_length_code = [None] * 0  # was uch[]
_dist_code = [None] * 0  # was uch[]
# #else
_length_code = [None] * 0  # was uch[]
_dist_code = [None] * 0  # was uch[]
# #endif

_tr_tally_lit = lambda s, c, flush: None
{ uch cc = (c); \
s.d_buf[s.last_lit] = 0
\
s.l_buf[s.last_lit += 1] = cc
\
s.dyn_ltree[cc].Freq += 1
\
flush = (s.last_lit == s.lit_bufsize-1); \
_tr_tally_dist = lambda s, distance, length, flush: None
{ uch len = (length); \
dist = (distance); \
s.d_buf[s.last_lit] = dist
\
s.l_buf[s.last_lit += 1] = len
\
dist -= 1
\
s.dyn_ltree[_length_code[len]+LITERALS+1].Freq += 1
\
s.dyn_dtree[d_code(dist)].Freq += 1; \
flush = (s.last_lit == s.lit_bufsize-1); \
# #else
_tr_tally_lit = lambda s, c, flush: flush = _tr_tally(s, 0, c)
_tr_tally_dist = lambda s, distance, length, flush: None
flush = _tr_tally(s, distance, length)
# #endif

# #endif /* DEFLATE_H */
