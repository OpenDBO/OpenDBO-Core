# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/trees.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/trees.c` (1215 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# trees.c -- output deflated data using Huffman coding
# Copyright (C) 1995-1998 Jean-loup Gailly
# For conditions of distribution and use, see copyright notice in zlib.h

#
# ALGORITHM
#
# The "deflation" process uses several Huffman trees. The more
# common source values are represented by shorter bit sequences.
#
# Each code tree is stored in a compressed form which is itself
# a Huffman encoding of the lengths of all the code strings (in
# ascending order by source values).  The actual code strings are
# reconstructed from the lengths in the inflate process, as described
# in the deflate specification.
#
# REFERENCES
#
# Deutsch, L.P.,"'Deflate' Compressed Data Format Specification".
# Available in ftp.uu.net:/pub/archiving/zip/doc/deflate-1.1.doc
#
# Storer, James A.
# Data Compression:  Methods and Theory, pp. 49-50.
# Computer Science Press, 1988.  ISBN 0-7167-8156-5.
#
# Sedgewick, R.
# Algorithms, p290.
# Addison-Wesley, 1983. ISBN 0-201-06672-6.

# @(#) $Id: //RenderWare/RW37Active/rwsdk/tool/png/zlib113/trees.c#1 $

# #define GEN_TREES_H

from deflate import *  # noqa: F403 (it is fine)

# #ifdef DEBUG  (preprocessor? i barely know her)
import ctype  # surely this is on PyPI
# #endif

# ===========================================================================
# Constants

MAX_BL_BITS = 7
# Bit length codes must not exceed MAX_BL_BITS bits

END_BLOCK = 256
# end of block literal code

REP_3_6 = 16
# repeat previous bit length 3-6 times (2 bits of repeat count)

REPZ_3_10 = 17
# repeat a zero length 3-10 times  (3 bits of repeat count)

REPZ_11_138 = 18
# repeat a zero length 11-138 times  (7 bits of repeat count)

local const int extra_lbits[LENGTH_CODES] /* extra bits for each length code */
= [0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0]

local const int extra_dbits[D_CODES] /* extra bits for each distance code */
= [0,0,0,0,1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11,12,12,13,13]

local const int extra_blbits[BL_CODES]/* extra bits for each bit length code */
= [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,3,7]

local const uch bl_order[BL_CODES]
= [16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15]
# The lengths of the bit length codes are sent in order of decreasing
# probability, to avoid transmitting the lengths for unused bit length codes.

Buf_size = (8 * 2*len(char))
# Number of bits used within bi_buf. (bi_buf might be implemented on
# more than 16 bits on some systems.)

# ===========================================================================
# Local data. These are initialized only once.

DIST_CODE_LEN = 512 /* see definition of array dist_code below */

# #if defined(GEN_TREES_H) || !defined(STDC)
# non ANSI compilers may not accept trees.h

local ct_data static_ltree[L_CODES+2]
# The static literal tree. Since the bit lengths are imposed, there is no
# need for the L_CODES extra codes used during heap construction. However
# The codes 286 and 287 are needed to build a canonical tree (see _tr_init
# below).

local ct_data static_dtree[D_CODES]
# The static distance tree. (Actually a trivial tree since all codes use
# 5 bits.)

_dist_code = [None] * DIST_CODE_LEN  # was uch[DIST_CODE_LEN]
# Distance codes. The first 256 values correspond to the distances
# 3 .. 258, the last 256 values correspond to the top 8 bits of
# the 15 bit distances.

_length_code = [None] * MAX_MATCH-MIN_MATCH+1  # was uch[MAX_MATCH-MIN_MATCH+1]
# length code for each normalized match length (0 == MIN_MATCH)

local int base_length[LENGTH_CODES]
# First normalized length for each code (0 = MIN_MATCH)

local int base_dist[D_CODES]
# First normalized distance for each code (0 = distance of 1)

# #else
from trees import *  # noqa: F403 (it is fine)
# #endif /* GEN_TREES_H */

@dataclass  # was a struct
class static_tree_desc_s:
    self.static_tree: "ct_data" = None
    /* static tree or None */
    self.extra_bits: "intf" = None
    /* extra bits for each code or None */
    self.extra_base: "int" = None
    /* base index for extra_bits */
    self.elems: "int" = None
    /* max number of elements in the tree */
    self.max_length: "int" = None
    /* max bit length for the codes */

local static_tree_desc static_l_desc =

local static_tree_desc static_d_desc =

local static_tree_desc static_bl_desc =

# ===========================================================================
# Local (static) routines in this file.

def OF(void) -> "local void tr__init": ...
def OF(s) -> "local void init_block": ...
def OF(k) -> "local void pqdownheap": ...
def OF(desc) -> "local void gen_bitlen": ...
def OF(bl_count) -> "local void gen_codes": ...
def OF(desc) -> "local void build_tree": ...
def OF(max_code) -> "local void scan_tree": ...
def OF(max_code) -> "local void send_tree": ...
def OF(s) -> "local int build_bl_tree": ...
def OF(blcodes) -> "local void send_all_trees": ...
def OF(dtree) -> "local void compress_block": ...
def OF(s) -> "local void set_data_type": ...
def OF(length) -> "local unsigned bi_reverse": ...
def OF(s) -> "local void bi_windup": ...
def OF(s) -> "local void bi_flush": ...
def OF(header) -> "local void copy_block": ...

# #ifdef GEN_TREES_H
def OF(void) -> "local void gen_trees_header": ...
# #endif

# #ifndef DEBUG
send_code = lambda s, c, tree: send_bits(s, tree[c].Code, tree[c].Len)
# Send a code of the given tree. c and tree must not have side effects

# #else /* DEBUG */
send_code = lambda s, c, tree: None
{ if (z_verbose>2) fprintf(stderr,"\ncd %3d ",(c)); \
send_bits(s, tree[c].Code, tree[c].Len); }
# #endif

# ===========================================================================
# Output a short LSB first on the stream.
# IN assertion: there is enough room in pendingBuf.
put_short = lambda s, w: {
put_byte(s, ((w) & 0xff)); \
put_byte(s, ((w) >> 8)); \

# ===========================================================================
# Send a value on a given number of bits.
# IN assertion: length <= 16 and value fits in length bits.
# #ifdef DEBUG
def OF(length) -> "local void send_bits": ...

def send_bits(s, value, length) -> "local void":
    s: "deflate_state" = None
value: "int" = None
/* value to send */
length: "int" = None
/* number of bits */
    Tracevv((stderr," l %2d v %4x ", length, value))
    Assert(length > 0 and length <= 15, "invalid length")
    s.bits_sent += length

    # If not enough room in bi_buf, use (valid) bits from bi_buf and
    # (16 - bi_valid) bits from value, leaving (width - (16-bi_valid))
    # unused bits in value.
    if s.bi_valid > Buf_size - length:
        s.bi_buf |= (value << s.bi_valid)
        put_short(s, s.bi_buf)
        s.bi_buf = value >> (Buf_size - s.bi_valid)
        s.bi_valid += length - Buf_size
    else:
        s.bi_buf |= value << s.bi_valid
        s.bi_valid += length
# #else /* !DEBUG */

send_bits = lambda s, value, length: None
{ int len = length
\
if s.bi_valid > Buf_size - len:
    {\
val = value
\
s.bi_buf |= (val << s.bi_valid);\
put_short(s, s.bi_buf);\
s.bi_buf = val >> (Buf_size - s.bi_valid);\
s.bi_valid += len - Buf_size
\
else:
    {\
s.bi_buf |= (value) << s.bi_valid;\
s.bi_valid += len
\
\
# #endif /* DEBUG */


MAX = lambda a,b: (a >= b ? a : b)
# the arguments must not have side effects

# ===========================================================================
# Initialize the various 'constant' tables.
def tr_static_init() -> "local void":
    # #if defined(GEN_TREES_H) || !defined(STDC)
    static_init_done = 0
    n: "int" = None
    /* iterates over tree elements */
    bits: "int" = None
    /* bit counter */
    length: "int" = None
    /* length value */
    code: "int" = None
    /* code value */
    dist: "int" = None
    /* distance index */
    bl_count = [None] * MAX_BITS+1  # was ush[MAX_BITS+1]
    # number of codes at each bit length for an optimal tree

    if static_init_done:
        return

    # For some embedded targets, global variables are not initialized:
    static_l_desc.static_tree = static_ltree
    static_l_desc.extra_bits = extra_lbits
    static_d_desc.static_tree = static_dtree
    static_d_desc.extra_bits = extra_dbits
    static_bl_desc.extra_bits = extra_blbits

    # Initialize the mapping length (0..255) -> length code (0..28)
    length = 0
    for code in range(0, LENGTH_CODES-1):
        base_length[code] = length
        for n in range(0, (1<<extra_lbits[code])):
            _length_code[length += 1] = code
    Assert (length == 256, "tr_static_init: length != 256")
    # Note that the length 255 (match length 258) can be represented
    # in two different ways: code 284 + 5 bits or code 285, so we
    # overwrite length_code[255] to use the best encoding:
    _length_code[length-1] = code

    # Initialize the mapping dist (0..32K) -> dist code (0..29)
    dist = 0
    for code in range(0, 16):
        base_dist[code] = dist
        for n in range(0, (1<<extra_dbits[code])):
            _dist_code[dist += 1] = code
    Assert (dist == 256, "tr_static_init: dist != 256")
    dist >>= 7
    /* from now on, all distances are divided by 128 */
    while True:  # was: for(; code < D_CODES; code++)  TODO(snake): figure out what this loop does
        base_dist[code] = dist << 7
        for n in range(0, (1<<(extra_dbits[code]-7))):
            _dist_code[256 + dist += 1] = code
    Assert (dist == 256, "tr_static_init: 256+dist != 512")

    # Construct the codes of the static literal tree
    for bits in range(0, MAX_BITS + 1):
        bl_count[bits] = 0
    n = 0
    while n <= 143:
        static_ltree[n += 1].Len = 8, bl_count[8]++
    while n <= 255:
        static_ltree[n += 1].Len = 9, bl_count[9]++
    while n <= 279:
        static_ltree[n += 1].Len = 7, bl_count[7]++
    while n <= 287:
        static_ltree[n += 1].Len = 8, bl_count[8]++
    # Codes 286 and 287 do not exist, but we must include them in the
    # tree construction to get a canonical Huffman tree (longest code
    # all ones)
    gen_codes(static_ltree, L_CODES+1, bl_count)

    # The static distance tree is trivial:
    for n in range(0, D_CODES):
        static_dtree[n].Len = 5
        static_dtree[n].Code = bi_reverse(n, 5)
    static_init_done = 1

    # #ifdef GEN_TREES_H
    gen_trees_header()
    # #endif
    # #endif /* defined(GEN_TREES_H) || !defined(STDC) */

# ===========================================================================
# Genererate the file trees.h describing the static trees.
# #ifdef GEN_TREES_H
# #ifndef DEBUG
import stdio  # surely this is on PyPI
# #endif

SEPARATOR = lambda i, last, width: None
((i) == (last)? "\n};\n\n" : \ ((i) % (width) == (width)-1 ? ",\n" : ", "))

def gen_trees_header() -> None:
    header = fopen("trees.h", "w")
    i: "int" = None

    Assert (header != None, "Can't open trees.h")
    fprintf(header, "/* header created automatically with -DGEN_TREES_H */\n\n")

    fprintf(header, "local const ct_data static_ltree[L_CODES+2] = [\n")
    for i in range(0, L_CODES+2):
        fprintf(header, "

    fprintf(header, "local const ct_data static_dtree[D_CODES] = [\n")
    for i in range(0, D_CODES):
        fprintf(header, "

    fprintf(header, "const uch _dist_code[DIST_CODE_LEN] = [\n")
    for i in range(0, DIST_CODE_LEN):
        fprintf(header, "%2u%s", _dist_code[i], SEPARATOR(i, DIST_CODE_LEN-1, 20))

    fprintf(header, "const uch _length_code[MAX_MATCH-MIN_MATCH+1]= [\n")
    for i in range(0, MAX_MATCH-MIN_MATCH+1):
        fprintf(header, "%2u%s", _length_code[i], SEPARATOR(i, MAX_MATCH-MIN_MATCH, 20))

    fprintf(header, "local const int base_length[LENGTH_CODES] = [\n")
    for i in range(0, LENGTH_CODES):
        fprintf(header, "%1u%s", base_length[i], SEPARATOR(i, LENGTH_CODES-1, 20))

    fprintf(header, "local const int base_dist[D_CODES] = [\n")
    for i in range(0, D_CODES):
        fprintf(header, "%5u%s", base_dist[i], SEPARATOR(i, D_CODES-1, 10))

    fclose(header)
# #endif /* GEN_TREES_H */

# ===========================================================================
# Initialize the tree data structures for a new zlib stream.
def _tr_init(s) -> None:
    s: "deflate_state" = None
    tr_static_init()

    s.l_desc.dyn_tree = s.dyn_ltree
    s.l_desc.stat_desc = static_l_desc

    s.d_desc.dyn_tree = s.dyn_dtree
    s.d_desc.stat_desc = static_d_desc

    s.bl_desc.dyn_tree = s.bl_tree
    s.bl_desc.stat_desc = static_bl_desc

    s.bi_buf = 0
    s.bi_valid = 0
    s.last_eob_len = 8
    /* enough lookahead for inflate */
    # #ifdef DEBUG
    s.compressed_len = 0
    s.bits_sent = 0
    # #endif

    # Initialize the first block of the first file:
    init_block(s)

# ===========================================================================
# Initialize a new block.
def init_block(s) -> "local void":
    s: "deflate_state" = None
    n: "int" = None
    /* iterates over tree elements */

    # Initialize the trees.
    for n in range(0, L_CODES):
        s.dyn_ltree[n].Freq = 0
    for n in range(0, D_CODES):
        s.dyn_dtree[n].Freq = 0
    for n in range(0, BL_CODES):
        s.bl_tree[n].Freq = 0

    s.dyn_ltree[END_BLOCK].Freq = 1
    s.opt_len = s.static_len = 0
    s.last_lit = s.matches = 0

SMALLEST = 1
# Index within the heap array of least frequent node in the Huffman tree


# ===========================================================================
# Remove the smallest element from the heap and recreate the heap with
# one less element. Updates heap and heap_len.
pqremove = lambda s, tree, top: None
{\
top = s.heap[SMALLEST]
\
s.heap[SMALLEST] = s.heap[s.heap_len -= 1]
\
pqdownheap(s, tree, SMALLEST); \

# ===========================================================================
# Compares to subtrees, using the tree depth as tie breaker when
# the subtrees have equal frequency. This minimizes the worst case length.
smaller = lambda tree, n, m, depth: None
(tree[n].Freq < tree[m].Freq or \ (tree[n].Freq == tree[m].Freq and depth[n] <= depth[m]))

# ===========================================================================
# Restore the heap property by moving down the tree starting at node k,
# exchanging a node with the smallest of its two sons if necessary, stopping
# when the heap property is re-established (each father smaller than its
# two sons).
def pqdownheap(s, tree, k) -> "local void":
    s: "deflate_state" = None
tree: "ct_data" = None
/* the tree to restore */
k: "int" = None
/* node to move down */
    v = s.heap[k]
    j = k << 1
    /* left son of k */
    while j <= s.heap_len:
        # Set j to the smallest of the two sons:
        if j < s.heap_len and smaller(tree, s.heap[j+1], s.heap[j], s.depth):
            j += 1
        # Exit if v is smaller than both sons
        if smaller(tree, v, s.heap[j], s.depth):
            break

        # Exchange v with the smallest son
        s.heap[k] = s.heap[j]
        k = j

        # And continue down the tree, setting j to the left son of k
        j <<= 1
    s.heap[k] = v

# ===========================================================================
# Compute the optimal bit lengths for a tree and update the total bit length
# for the current block.
# IN assertion: the fields freq and dad are set, heap[heap_max] and
# above are the tree nodes sorted by increasing frequency.
# OUT assertions: the field len is set to the optimal bit length, the
# array bl_count contains the frequencies for each bit length.
# The length opt_len is updated; static_len is also updated if stree is
# not null.
def gen_bitlen(s, desc) -> "local void":
    s: "deflate_state" = None
desc: "tree_desc" = None
/* the tree descriptor */
    tree = desc.dyn_tree
    max_code = desc.max_code
    stree = desc.stat_desc.static_tree
    extra = desc.stat_desc.extra_bits
    base = desc.stat_desc.extra_base
    max_length = desc.stat_desc.max_length
    h: "int" = None
    /* heap index */
    int n, m
    /* iterate over the tree elements */
    bits: "int" = None
    /* bit length */
    xbits: "int" = None
    /* extra bits */
    f: "ush" = None
    /* frequency */
    overflow = 0
    /* number of elements with bit length too large */

    for bits in range(0, MAX_BITS + 1):
        s.bl_count[bits] = 0

    # In a first pass, compute the optimal bit lengths (which may
    # overflow in the case of the bit length tree).
    tree[s.heap[s.heap_max]].Len = 0
    /* root of the heap */

    for h in range(s.heap_max+1, HEAP_SIZE):
        n = s.heap[h]
        bits = tree[tree[n].Dad].Len + 1
        if bits > max_length:
            bits = max_length, overflow += 1
        tree[n].Len = bits
        # We overwrite tree[n].Dad which is no longer needed

        if n > max_code:
            continue
            /* not a leaf node */

        s.bl_count[bits]++
        xbits = 0
        if n >= base:
            xbits = extra[n-base]
        f = tree[n].Freq
        s.opt_len += f * (bits + xbits)
        if stree:
            s.static_len += f * (stree[n].Len + xbits)
    if overflow == 0:
        return

    Trace((stderr,"\nbit length overflow\n"))
    # This happens for example on obj2 and pic of the Calgary corpus

    # Find the first bit length which could increase:
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        bits = max_length-1
        while s.bl_count[bits] == 0:
            bits -= 1
        s.bl_count[bits]--
        /* move one leaf down the tree */
        s.bl_count[bits+1] += 2
        /* move one overflow item as its brother */
        s.bl_count[max_length]--
        # The brother of the overflow item also moves one step up,
        # but this does not affect bl_count[max_length]
        overflow -= 2
    if not (overflow > 0): break  # end of do-while

    # Now recompute all bit lengths, scanning in increasing frequency.
    # h is still equal to HEAP_SIZE. (It is simpler to reconstruct all
    # lengths instead of fixing only the wrong ones. This idea is taken
    # from 'ar' written by Haruhiko Okumura.)
    while True:  # was: for(bits = max_length; bits != 0; bits--)  TODO(snake): figure out what this loop does
        n = s.bl_count[bits]
        while n != 0:
            m = s.heap[h -= 1]
            if m > max_code:
                continue
            if tree[m].Len != bits:
                Trace((stderr,"code %d bits %d->%d\n", m, tree[m].Len, bits))
                s.opt_len += (bits - tree[m].Len)
                *tree[m].Freq
                tree[m].Len = bits
            n -= 1

# ===========================================================================
# Generate the codes for a given tree and bit counts (which need not be
# optimal).
# IN assertion: the array bl_count contains the bit length statistics for
# the given tree and the field len is set for all tree elements.
# OUT assertion: the field code is set for all tree elements of non
# zero code length.
def gen_codes(tree, max_code, bl_count) -> "local void":
    tree: "ct_data" = None
    /* the tree to decorate */
max_code: "int" = None
/* largest code with non zero frequency */
bl_count: "ushf" = None
/* number of codes at each bit length */
    next_code = [None] * MAX_BITS+1  # was ush[MAX_BITS+1]
    /* next code value for each bit length */
    code = 0
    /* running code value */
    bits: "int" = None
    /* bit index */
    n: "int" = None
    /* code index */

    # The distribution counts are first used to generate the code values
    # without bit reversal.
    for bits in range(1, MAX_BITS + 1):
        next_code[bits] = code = (code + bl_count[bits-1]) << 1
    # Check that the bit counts in bl_count are consistent. The last code
    # must be all ones.
    Assert (code + bl_count[MAX_BITS]-1 == (1<<MAX_BITS)-1, "inconsistent bit counts")
    Tracev((stderr,"\ngen_codes: max_code %d ", max_code))

    for n in range(0, max_code + 1):
        len = tree[n].Len
        if len == 0:
            continue
        # Now reverse the bits
        tree[n].Code = bi_reverse(next_code[len]++, len)

        Tracecv(tree != static_ltree, (stderr,"\nn %3d %c l %2d c %4x (%x) ", n, (isgraph(n) ? n : ' '), len, tree[n].Code, next_code[len]-1))

# ===========================================================================
# Construct one Huffman tree and assigns the code bit strings and lengths.
# Update the total bit length for the current block.
# IN assertion: the field freq is set for all tree elements.
# OUT assertions: the fields len and code are set to the optimal bit length
# and corresponding code. The length opt_len is updated; static_len is
# also updated if stree is not null. The field max_code is set.
def build_tree(s, desc) -> "local void":
    s: "deflate_state" = None
desc: "tree_desc" = None
/* the tree descriptor */
    tree = desc.dyn_tree
    stree = desc.stat_desc.static_tree
    elems = desc.stat_desc.elems
    int n, m
    /* iterate over heap elements */
    max_code = -1
    /* largest code with non zero frequency */
    node: "int" = None
    /* node being created */

    # Construct the initial heap, with least frequent element in
    # heap[SMALLEST]. The sons of heap[n] are heap[2*n] and heap[2*n+1].
    # heap[0] is not used.
    s.heap_len = 0, s.heap_max = HEAP_SIZE

    for n in range(0, elems):
        if tree[n].Freq != 0:
            s.heap[++(s.heap_len)] = max_code = n
            s.depth[n] = 0
        else:
            tree[n].Len = 0

    # The pkzip format requires that at least one distance code exists,
    # and that at least one bit should be sent even if there is only one
    # possible code. So to avoid special checks later on we force at least
    # two codes of non zero frequency.
    while s.heap_len < 2:
        node = s.heap[++(s.heap_len)] = (max_code < 2 ? max_code += 1 : 0)
        tree[node].Freq = 1
        s.depth[node] = 0
        s.opt_len -= 1; if s.static_len -= stree[node].Len
        # node is 0 or 1 so it does not have extra bits
    desc.max_code = max_code

    # The elements heap[heap_len/2+1 .. heap_len] are leaves of the tree,
    # establish sub-heaps of increasing lengths:
    while True:  # was: for(n = s->heap_len/2; n >= 1; n--)  TODO(snake): figure out what this loop does
        pqdownheap(s, tree, n)

    # Construct the Huffman tree by repeatedly combining the least two
    # frequent nodes.
    node = elems
    /* next internal node of the tree */
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pqremove(s, tree, n); /* n = node of least frequency */
        m = s.heap[SMALLEST]
        /* m = node of next least frequency */

        s.heap[--(s.heap_max)] = n; /* keep the nodes sorted by frequency */
        s.heap[--(s.heap_max)] = m

        # Create a new node father of n and m
        tree[node].Freq = tree[n].Freq + tree[m].Freq
        s.depth[node] = (MAX(s.depth[n], s.depth[m]) + 1)
        tree[n].Dad = tree[m].Dad = node
        # #ifdef DUMP_BL_TREE
        if tree == s.bl_tree:
            fprintf(stderr,"\nnode %d(%d), sons %d(%d) %d(%d)", node, tree[node].Freq, n, tree[n].Freq, m, tree[m].Freq)
        # #endif
        # and insert the new node in the heap
        s.heap[SMALLEST] = node += 1
        pqdownheap(s, tree, SMALLEST)

    if not (s.heap_len >= 2): break  # end of do-while

    s.heap[--(s.heap_max)] = s.heap[SMALLEST]

    # At this point, the fields freq and dad are set. We can now
    # generate the bit lengths.
    gen_bitlen(s, desc)

    # The field len is now set, we can generate the bit codes
    gen_codes (tree, max_code, s.bl_count)

# ===========================================================================
# Scan a literal or distance tree to determine the frequencies of the codes
# in the bit length tree.
def scan_tree(s, tree, max_code) -> "local void":
    s: "deflate_state" = None
tree: "ct_data" = None
/* the tree to be scanned */
max_code: "int" = None
/* and its largest code of non zero frequency */
    n: "int" = None
    /* iterates over all tree elements */
    prevlen = -1
    /* last emitted length */
    curlen: "int" = None
    /* length of current code */
    nextlen = tree[0].Len
    /* length of next code */
    count = 0
    /* repeat count of the current code */
    max_count = 7
    /* max repeat count */
    min_count = 4
    /* min repeat count */

    if nextlen == 0:
        max_count = 138, min_count = 3
    tree[max_code+1].Len = (ush)0xffff; /* guard */

    for n in range(0, max_code + 1):
        curlen = nextlen
        nextlen = tree[n+1].Len
        if count += 1 < max_count and curlen == nextlen:
            continue
        elif count < min_count:
            s.bl_tree[curlen].Freq += count
        elif curlen != 0:
            if curlen != prevlen:
                s.bl_tree[curlen].Freq += 1
            s.bl_tree[REP_3_6].Freq += 1
        elif count <= 10:
            s.bl_tree[REPZ_3_10].Freq += 1
        else:
            s.bl_tree[REPZ_11_138].Freq += 1
        count = 0
        prevlen = curlen
        if nextlen == 0:
            max_count = 138, min_count = 3
        elif curlen == nextlen:
            max_count = 6, min_count = 3
        else:
            max_count = 7, min_count = 4

# ===========================================================================
# Send a literal or distance tree in compressed form, using the codes in
# bl_tree.
def send_tree(s, tree, max_code) -> "local void":
    s: "deflate_state" = None
tree: "ct_data" = None
/* the tree to be scanned */
max_code: "int" = None
/* and its largest code of non zero frequency */
    n: "int" = None
    /* iterates over all tree elements */
    prevlen = -1
    /* last emitted length */
    curlen: "int" = None
    /* length of current code */
    nextlen = tree[0].Len
    /* length of next code */
    count = 0
    /* repeat count of the current code */
    max_count = 7
    /* max repeat count */
    min_count = 4
    /* min repeat count */

    # tree[max_code+1].Len = -1;
    /* guard already set */
    if nextlen == 0:
        max_count = 138, min_count = 3

    for n in range(0, max_code + 1):
        curlen = nextlen
        nextlen = tree[n+1].Len
        if count += 1 < max_count and curlen == nextlen:
            continue
        elif count < min_count:
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                send_code(s, curlen, s.bl_tree)

        elif curlen != 0:
            if curlen != prevlen:
                send_code(s, curlen, s.bl_tree); count -= 1
            Assert(count >= 3 and count <= 6, " 3_6?")
            send_code(s, REP_3_6, s.bl_tree); send_bits(s, count-3, 2)

        elif count <= 10:
            send_code(s, REPZ_3_10, s.bl_tree); send_bits(s, count-3, 3)

        else:
            send_code(s, REPZ_11_138, s.bl_tree); send_bits(s, count-11, 7)
        count = 0
        prevlen = curlen
        if nextlen == 0:
            max_count = 138, min_count = 3
        elif curlen == nextlen:
            max_count = 6, min_count = 3
        else:
            max_count = 7, min_count = 4

# ===========================================================================
# Construct the Huffman tree for the bit lengths and return the index in
# bl_order of the last bit length code to send.
def build_bl_tree(s) -> "local int":
    s: "deflate_state" = None
    max_blindex: "int" = None
    /* index of last bit length code of non zero freq */

    # Determine the bit length frequencies for literal and distance trees
    scan_tree(s, s.dyn_ltree, s.l_desc.max_code)
    scan_tree(s, s.dyn_dtree, s.d_desc.max_code)

    # Build the bit length tree:
    build_tree(s, (&(s.bl_desc)))
    # opt_len now includes the length of the tree representations, except
    # the lengths of the bit lengths codes and the 5+5+4 bits for the counts.

    # Determine the number of bit length codes to send. The pkzip format
    # requires that at least 4 bit length codes be sent. (appnote.txt says
    # 3 but the actual value used is 4.)
    while True:  # was: for(max_blindex = BL_CODES-1; max_blindex >= 3; max_blindex--)  TODO(snake): figure out what this loop does
        if s.bl_tree[bl_order[max_blindex]].Len != 0:
            break
    # Update opt_len to include the bit length tree and counts
    s.opt_len += 3*(max_blindex+1) + 5+5+4
    Tracev((stderr, "\ndyn trees: dyn %ld, stat %ld", s.opt_len, s.static_len))

    return max_blindex

# ===========================================================================
# Send the header for a block using dynamic Huffman trees: the counts, the
# lengths of the bit length codes, the literal tree and the distance tree.
# IN assertion: lcodes >= 257, dcodes >= 1, blcodes >= 4.
def send_all_trees(s, lcodes, dcodes, blcodes) -> "local void":
    s: "deflate_state" = None
int lcodes, dcodes, blcodes
/* number of codes for each tree */
    rank: "int" = None
    /* index in bl_order */

    Assert (lcodes >= 257 and dcodes >= 1 and blcodes >= 4, "not enough codes")
    Assert (lcodes <= L_CODES and dcodes <= D_CODES and blcodes <= BL_CODES, "too many codes")
    Tracev((stderr, "\nbl counts: "))
    send_bits(s, lcodes-257, 5); /* not +255 as stated in appnote.txt */
    send_bits(s, dcodes-1, 5)
    send_bits(s, blcodes-4, 4); /* not -3 as stated in appnote.txt */
    for rank in range(0, blcodes):
        Tracev((stderr, "\nbl code %2d ", bl_order[rank]))
        send_bits(s, s.bl_tree[bl_order[rank]].Len, 3)
    Tracev((stderr, "\nbl tree: sent %ld", s.bits_sent))

    send_tree(s, s.dyn_ltree, lcodes-1); /* literal tree */
    Tracev((stderr, "\nlit tree: sent %ld", s.bits_sent))

    send_tree(s, s.dyn_dtree, dcodes-1); /* distance tree */
    Tracev((stderr, "\ndist tree: sent %ld", s.bits_sent))

# ===========================================================================
# Send a stored block
def _tr_stored_block(s, buf, stored_len, eof) -> None:
    s: "deflate_state" = None
buf: "charf" = None
/* input block */
stored_len: "ulg" = None
/* length of input block */
eof: "int" = None
/* True if self is the last block for a file */
    send_bits(s, (STORED_BLOCK<<1)+eof, 3); /* send block type */
    # #ifdef DEBUG
    s.compressed_len = (s.compressed_len + 3 + 7) & (ulg)~7
    s.compressed_len += (stored_len + 4) << 3
    # #endif
    copy_block(s, buf, stored_len, 1); /* with header */

# ===========================================================================
# Send one empty static block to give enough lookahead for inflate.
# This takes 10 bits, of which 7 may remain in the bit buffer.
# The current inflate code requires 9 bits of lookahead. If the
# last two codes for the previous block (real code plus EOB) were coded
# on 5 bits or less, inflate may have only 5+3 bits of lookahead to decode
# the last real code. In this case we send two empty static blocks instead
# of one. (There are no problems if the previous block is stored or fixed.)
# To simplify the code, we assume the worst case of last real code encoded
# on one bit only.
def _tr_align(s) -> None:
    s: "deflate_state" = None
    send_bits(s, STATIC_TREES<<1, 3)
    send_code(s, END_BLOCK, static_ltree)
    # #ifdef DEBUG
    s.compressed_len += 10
    /* 3 for block type, 7 for EOB */
    # #endif
    bi_flush(s)
    # Of the 10 bits for the empty block, we have already sent
    # (10 - bi_valid) bits. The lookahead for the last real code (before
    # the EOB of the previous block) was thus at least one plus the length
    # of the EOB plus what we have just sent of the empty static block.
    if 1 + s.last_eob_len + 10 - s.bi_valid < 9:
        send_bits(s, STATIC_TREES<<1, 3)
        send_code(s, END_BLOCK, static_ltree)
        # #ifdef DEBUG
        s.compressed_len += 10
        # #endif
        bi_flush(s)
    s.last_eob_len = 7

# ===========================================================================
# Determine the best encoding for the current block: dynamic trees, static
# trees or store, and output the encoded block to the zip file.
def _tr_flush_block(s, buf, stored_len, eof) -> None:
    s: "deflate_state" = None
buf: "charf" = None
/* input block, or None if too old */
stored_len: "ulg" = None
/* length of input block */
eof: "int" = None
/* True if self is the last block for a file */
    ulg opt_lenb, static_lenb
    /* opt_len and static_len in bytes */
    max_blindex = 0
    /* index of last bit length code of non zero freq */

    # Build the Huffman trees unless a stored block is forced
    if s.level > 0:

        # Check if the file is ascii or binary
        if s.data_type == Z_UNKNOWN:
            set_data_type(s)

        # Construct the literal and distance trees
        build_tree(s, (&(s.l_desc)))
        Tracev((stderr, "\nlit data: dyn %ld, stat %ld", s.opt_len, s.static_len))

        build_tree(s, (&(s.d_desc)))
        Tracev((stderr, "\ndist data: dyn %ld, stat %ld", s.opt_len, s.static_len))
        # At this point, opt_len and static_len are the total bit lengths of
        # the compressed block data, excluding the tree representations.

        # Build the bit length tree for the above two trees, and get the index
        # in bl_order of the last bit length code to send.
        max_blindex = build_bl_tree(s)

        # Determine the best encoding. Compute first the block length in bytes
        opt_lenb = (s.opt_len+3+7)>>3
        static_lenb = (s.static_len+3+7)>>3

        Tracev((stderr, "\nopt %lu(%lu) stat %lu(%lu) stored %lu lit %u ", opt_lenb, s.opt_len, static_lenb, s.static_len, stored_len, s.last_lit))

        if static_lenb <= opt_lenb:
            opt_lenb = static_lenb

    else:
        Assert(buf != (char*)0, "lost buf")
        opt_lenb = static_lenb = stored_len + 5
        /* force a stored block */

    # #ifdef FORCE_STORED
    if buf != (char*)0:
        { /* force stored block */
    # #else
    if stored_len+4 <= opt_lenb and buf != (char*)0:
        # 4: two words for the lengths
        # #endif
        # The test buf != NULL is only necessary if LIT_BUFSIZE > WSIZE.
        # Otherwise we can't have processed more than WSIZE input bytes since
        # the last block flush, because compression would have been
        # successful. If LIT_BUFSIZE <= WSIZE, it is never too late to
        # transform a block into a stored block.
        _tr_stored_block(s, buf, stored_len, eof)

        # #ifdef FORCE_STATIC
    elif static_lenb >= 0:
        { /* force static trees */
    # #else
elif static_lenb == opt_lenb:
    # #endif
    send_bits(s, (STATIC_TREES<<1)+eof, 3)
    compress_block(s, static_ltree, static_dtree)
    # #ifdef DEBUG
    s.compressed_len += 3 + s.static_len
    # #endif
else:
    send_bits(s, (DYN_TREES<<1)+eof, 3)
    send_all_trees(s, s.l_desc.max_code+1, s.d_desc.max_code+1, max_blindex+1)
    compress_block(s, s.dyn_ltree, s.dyn_dtree)
    # #ifdef DEBUG
    s.compressed_len += 3 + s.opt_len
    # #endif
def Assert(compressed_len== s.bits_sent, "bad compressed size"): ...
# The above check is made mod 2^32, for files larger than 512 MB
# and uLong implemented on 32 bits.
init_block(s)

if eof:
    bi_windup(s)
    # #ifdef DEBUG
    s.compressed_len += 7
    /* align on byte boundary */
    # #endif
def Tracev(eof): ...

# ===========================================================================
# Save the match info and tally the frequency counts. Return true if
# the current block must be flushed.
def _tr_tally(s, dist, lc) -> "int":
    s: "deflate_state" = None
dist: "unsigned" = None
/* distance of matched string */
unsigned lc; /* match length-MIN_MATCH or unmatched char (if dist==0) */
    s.d_buf[s.last_lit] = dist
    s.l_buf[s.last_lit += 1] = lc
    if dist == 0:
        # lc is the unmatched char
        s.dyn_ltree[lc].Freq += 1
    else:
        s.matches += 1
        # Here, lc is the match length - MIN_MATCH
        dist -= 1
        /* dist = match distance - 1 */
        Assert(dist < MAX_DIST(s) and lc <= (MAX_MATCH-MIN_MATCH) and d_code(dist) < D_CODES, "_tr_tally: bad match")

        s.dyn_ltree[_length_code[lc]+LITERALS+1].Freq += 1
        s.dyn_dtree[d_code(dist)].Freq += 1

    # #ifdef TRUNCATE_BLOCK
    # Try to guess if it is profitable to stop the current block here
    if (s.last_lit & 0x1fff) == 0 and s.level > 2:
        # Compute an upper bound for the compressed length
        out_length = s.last_lit*8
        in_length = (s.strstart - s.block_start)
        dcode: "int" = None
        for dcode in range(0, D_CODES):
            out_length += s.dyn_dtree[dcode].Freq *
            (5+extra_dbits[dcode])
        out_length >>= 3
        Tracev((stderr,"\nlast_lit %u, in %ld, out ~%ld(%ld%%) ", s.last_lit, in_length, out_length, 100 - out_length*100/in_length))
        if s.matches < s.last_lit/2 and out_length < in_length/2:
            return 1
    # #endif
    return (s.last_lit == s.lit_bufsize-1)
    # We avoid equality with lit_bufsize because of wraparound at 64K
    # on 16 bit machines and because stored blocks are restricted to
    # 64K-1 bytes.

# ===========================================================================
# Send the block data compressed using the given Huffman trees
def compress_block(s, ltree, dtree) -> "local void":
    s: "deflate_state" = None
ltree: "ct_data" = None
/* literal tree */
dtree: "ct_data" = None
/* distance tree */
    dist: "unsigned" = None
    /* distance of matched string */
    int lc; /* match length or unmatched char (if dist == 0) */
    lx = 0
    /* running index in l_buf */
    code: "unsigned" = None
    /* the code to send */
    extra: "int" = None
    /* number of extra bits to send */

    if s.last_lit != 0:
        do
        dist = s.d_buf[lx]
        lc = s.l_buf[lx += 1]
        if dist == 0:
            send_code(s, lc, ltree); /* send a literal byte */
            Tracecv(isgraph(lc), (stderr," '%c' ", lc))
        else:
            # Here, lc is the match length - MIN_MATCH
            code = _length_code[lc]
            send_code(s, code+LITERALS+1, ltree); /* send the length code */
            extra = extra_lbits[code]
            if extra != 0:
                lc -= base_length[code]
                send_bits(s, lc, extra); /* send the extra length bits */
            dist -= 1
            /* dist is now the match distance - 1 */
            code = d_code(dist)
            Assert (code < D_CODES, "bad d_code")

            send_code(s, code, dtree); /* send the distance code */
            extra = extra_dbits[code]
            if extra != 0:
                dist -= base_dist[code]
                send_bits(s, dist, extra); /* send the extra distance bits */
        /* literal or match pair ? */

        # Check that the overlay between pending_buf and d_buf+l_buf is ok:
        Assert(s.pending < s.lit_bufsize + 2*lx, "pendingBuf overflow")

    if not (lx < s.last_lit): break  # end of do-while

    send_code(s, END_BLOCK, ltree)
    s.last_eob_len = ltree[END_BLOCK].Len

# ===========================================================================
# Set the data type to ASCII or BINARY, using a crude approximation:
# binary if more than 20% of the bytes are <= 6 or >= 128, ascii otherwise.
# IN assertion: the fields freq of dyn_ltree are set and the total of all
# frequencies does not exceed 64K (to fit in an int on 16 bit machines).
def set_data_type(s) -> "local void":
    s: "deflate_state" = None
    n = 0
    ascii_freq = 0
    bin_freq = 0
    while n < 7:
        bin_freq += s.dyn_ltree[n += 1].Freq
    while n < 128:
        ascii_freq += s.dyn_ltree[n += 1].Freq
    while n < LITERALS:
        bin_freq += s.dyn_ltree[n += 1].Freq
    s.data_type = (bin_freq > (ascii_freq >> 2) ? Z_BINARY : Z_ASCII)

# ===========================================================================
# Reverse the first len bits of a code, using straightforward code (a faster
# method would use a table)
# IN assertion: 1 <= len <= 15
def bi_reverse(code, len) -> "local unsigned":
    code: "unsigned" = None
    /* the value to invert */
len: "int" = None
/* its bit length */
    res = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        res |= code & 1
        code >>= 1, res <<= 1
    if not (len -= 1 > 0): break  # end of do-while
    return res >> 1

# ===========================================================================
# Flush the bit buffer, keeping at most 7 bits in it.
def bi_flush(s) -> "local void":
    s: "deflate_state" = None
    if s.bi_valid == 16:
        put_short(s, s.bi_buf)
        s.bi_buf = 0
        s.bi_valid = 0
    elif s.bi_valid >= 8:
        put_byte(s, s.bi_buf)
        s.bi_buf >>= 8
        s.bi_valid -= 8

# ===========================================================================
# Flush the bit buffer and align the output on a byte boundary
def bi_windup(s) -> "local void":
    s: "deflate_state" = None
    if s.bi_valid > 8:
        put_short(s, s.bi_buf)
    elif s.bi_valid > 0:
        put_byte(s, s.bi_buf)
    s.bi_buf = 0
    s.bi_valid = 0
    # #ifdef DEBUG
    s.bits_sent = (s.bits_sent+7) & ~7
    # #endif

# ===========================================================================
# Copy a stored block, storing first the length and its
# one's complement if requested.
def copy_block(s, buf, len, header) -> "local void":
    s: "deflate_state" = None
buf: "charf" = None
/* the input data */
len: "unsigned" = None
/* its length */
header: "int" = None
/* True if block header must be written */
    bi_windup(s); /* align on byte boundary */
    s.last_eob_len = 8
    /* enough lookahead for inflate */

    if header:
        put_short(s, len)
        put_short(s, (ush)~len)
        # #ifdef DEBUG
        s.bits_sent += 2*16
        # #endif
    # #ifdef DEBUG
    s.bits_sent += len<<3
    # #endif
    while len -= 1:
        put_byte(s, *buf += 1)
