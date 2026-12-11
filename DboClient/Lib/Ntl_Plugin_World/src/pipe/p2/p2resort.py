# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/p2resort.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/p2resort.c` (344 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


SMALLSUBFILETHRESHOLD = 5

# comment out this define to remove the "small subfile" optimisation;
# for further information, see:
#
# Sedgewick, "Algorithms in C++", Addison-Wesley, 1992, pp. 124 - 126
#
# essentially: partitions of size <= this value will be left unsorted,
# to be handled by a later insertion sort pass
#
# DIGEST: seems to be a good thing to do if elements are relatively
# small (i.e. if swap()s are not excessively costly)

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)

from p2resort import *  # noqa: F403 (it is fine)
from p2core import *  # noqa: F403 (it is fine)


RwUInt32: "static" = None
_msbitpos(RwUInt32 un)
    RWFUNCTION(RWSTRING("_msbitpos"))

    if un != 0:
        pos = 0

        while (un >>= 1) != 0:
            pos += 1

        RWRETURN(pos)
    else:
        RWRETURN((RwUInt32) ~ 0)

SWAPVIATYPE = lambda type: None
{ \
while _elementSize >= len(type):
    \
{ \
t0 = *_l, \
t1 = *_r; \
\
*_r = t0; \
*_l = t1; \
\
_l += len(type), _r += len(type), _elementSize -= len(type); \
\

_swap = lambda l, r, elementSize: None
{ \
_l = (l); \
_r = (r); \
_elementSize = (elementSize); \
\
SWAPVIATYPE(RwUInt32); \

@dataclass  # was a struct
class tagStackEntry:
    self.l: "RwUInt8" = None
    self.r: "RwUInt8" = None
    self.bit: "RwUInt32" = None
StackEntry

PUSH = lambda _l, _r, _bit: ( stackptr.l = (_l ),
stackptr.r = (_r ), \
stackptr.bit = (_bit), \
stackptr += 1 )

POP = lambda _l, _r, _bit: ( stackptr -= 1,
_l = stackptr.l , \
_r = stackptr.r , \
_bit = stackptr.bit )

STACKEMPTY = lambda : ( stackptr == stack[0] )

# for further information on radix exchange sort, see:
#
# Sedgewick, "Algorithms in C++", Addison-Wesley, 1992, pp. 135 - 139
#
# interesting feature of this algorithm is its suitably (as qsort()) to multiprocessing;
# once a partition has been created it can be acted on in isolation, so new partitions
# can be farmed out to new threads...

void: "static" = None
_repartition(RwUInt8 * l, RwUInt8 * r, RwUInt32 elementSize, RwUInt32 elementKeyOffset, RwUInt32 partitioningBit)

    StackEntry stack[32], *stackptr = stack[0]

    RWFUNCTION(RWSTRING("_repartition"))

    PUSH(l, r, partitioningBit)

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { /* self loop pops deferred partitions off stack */
    POP(l, r, partitioningBit)

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { /* self loop explores down through left partitions as far as poss., deferring rights */
    savel = l, *saver = r

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { /* self loop sorts a partition on partitioningBit */
    while ((*(l + elementKeyOffset)) & partitioningBit) == 0:
        l += elementSize

        if l > r:
            /* convergence: < l are established zeros
        * > r are established ones */
            raise GotoError('Convergence')  # python does not do goto. we are sorry.

    while ((*(r + elementKeyOffset)) & partitioningBit) != 0:
        r -= elementSize

        if l > r:
            /* convergence: < l are established zeros
        * > r are established ones */
            raise GotoError('Convergence')  # python does not do goto. we are sorry.

    _swap(l, r, elementSize)

    l += elementSize
    r -= elementSize
while not (l > r):

    Convergence:
        pass  # TODO(snake): port the rest of this
if (partitioningBit >>= 1) == 0:
    break

    defer_l = r + elementSize,
    *defer_r = saver

    # #ifdef SMALLSUBFILETHRESHOLD  (preprocessor? i barely know her)
    if defer_r >= defer_l + elementSize * SMALLSUBFILETHRESHOLD:
        # #else /* SMALLSUBFILETHRESHOLD */
        if defer_r > defer_l:
            /* 2 or more elements in sub-partition */
    # #endif /* SMALLSUBFILETHRESHOLD */
    if True:  # scoped block (python does not have those, so here is an if)
        PUSH(defer_l, defer_r, partitioningBit)

r = l - elementSize
l = savel
# #ifdef SMALLSUBFILETHRESHOLD
while r >= l + elementSize * SMALLSUBFILETHRESHOLD:
    # #else /* SMALLSUBFILETHRESHOLD */
    while r > l:
        /* 2 or more elements in sub-partition */
# #endif /* SMALLSUBFILETHRESHOLD */
while not STACKEMPTY():

    def RWRETURNVOID(): ...

# requires that first element is in correct place (otherwise may underrun array);
# _rx_rxRadixExchangeSort() ensures this is the case prior to calling

void: "static" = None
_insertionsort(RwUInt8 * elements, RwUInt32 numElements, RwUInt32 elementSize, RwUInt32 elementKeyOffset)
    RWFUNCTION(RWSTRING("_insertionsort"))

    while elements += elementSize, numElements -= 1:
        RwUInt32 keyToPlace =

        *(elements + elementKeyOffset)

        p = elements

        # element is not in correct place? if not, swap back to insertion point

        while p -= elementSize, *(p + elementKeyOffset) > keyToPlace:
            _swap(p, p + elementSize, elementSize)

    RWRETURNVOID()

void
_rx_rxRadixExchangeSort(void *elements, RwUInt32 numElements, RwUInt32 elementSize, RwUInt32 elementKeyOffset, RwUInt32 keyLo, RwUInt32 keyHi)
    RWFUNCTION(RWSTRING("_rx_rxRadixExchangeSort"))

    if elements != None and elementKeyOffset + len(RwUInt32) <= elementSize and keyLo < keyHi:
        # #ifdef SMALLSUBFILETHRESHOLD
        if numElements > SMALLSUBFILETHRESHOLD:
            # #else /* SMALLSUBFILETHRESHOLD */
            if numElements > 1:
                /* 2 or more elements */
        # #endif /* SMALLSUBFILETHRESHOLD */
        if True:  # scoped block (python does not have those, so here is an if)
            _repartition(elements, elements + (numElements - 1) * elementSize, elementSize, elementKeyOffset, 1 << _msbitpos(keyHi))

        # #ifdef SMALLSUBFILETHRESHOLD
        if numElements > 1:
            # max. size of unsorted partition is SMALLSUBFILETHRESHOLD, so
            # search from 0 to SMALLSUBFILETHRESHOLD - 1 for lowest key value;
            # having lowest key element in correct place allows elimination of
            # conditional from insertion sort inner loop

            i = SMALLSUBFILETHRESHOLD - 1
            RwUInt32 minKey, minKeyIndex

            if i > numElements - 1:
                i = numElements - 1

            minKey =
            *((elements) +
            i * elementSize + elementKeyOffset)
            minKeyIndex = i

            i -= 1

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                RwUInt32 key =
                *((elements) +
                i * elementSize + elementKeyOffset)

                if key < minKey:
                    minKey = key
                    minKeyIndex = i
            while i -= 1:

                if minKeyIndex != 0:
                    _swap(elements, (elements) + minKeyIndex * elementSize, elementSize)

            _insertionsort(elements, numElements, elementSize, elementKeyOffset)
        # #endif /* SMALLSUBFILETHRESHOLD */

    RWRETURNVOID()

void
_rxSelectionSort(void *elements, RwUInt32 numElements, RwUInt32 elementSize, RwUInt32 elementKeyOffset, RwUInt32 keyLo, RwUInt32 keyHi)
    RWFUNCTION(RWSTRING("_rxSelectionSort"))

    if elements != None and elementKeyOffset + len(RwUInt32) <= elementSize and keyLo < keyHi and numElements > 1 /* 2 or more elements */:
        elem = elements

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            RwUInt32 minKey =
            *(elem + elementKeyOffset)
            minKeyPtr = None

            scan = elem
            n = numElements

            while scan += elementSize, n -= 1:
                RwUInt32 key =

                *(scan + elementKeyOffset)

                if key < minKey:
                    minKey = key
                    minKeyPtr = scan

            if minKeyPtr != None:
                _swap(minKeyPtr, elem, elementSize)
        while elem += elementSize, numElements -= 1:
            pass  # TODO(snake): port the rest of this

        RWRETURNVOID()
