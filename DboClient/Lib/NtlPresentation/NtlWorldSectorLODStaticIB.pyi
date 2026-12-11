# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldSectorLODStaticIB.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldSectorLODStaticIB.h` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _STATICIB_H_  (preprocessor? i barely know her)
_STATICIB_H_ = True

import d3d9  # surely this is on PyPI
import assert  # surely this is on PyPI

#///////////////////////////
# D. Sim Dietrich Jr.
# sim.dietrich@nvidia.com
#////////////////////

# template < class IndexType > class StaticIB  (duck typing has entered the chat)
if True:  # scoped block (python does not have those, so here is an if)


    mpIB: "LPDIRECT3DINDEXBUFFER9" = None

    mIndexCount: "int" = None

    mPosition: "int" = None

    mbLocked: "bool" = None

    mDesc: "D3DINDEXBUFFER_DESC" = None



    def GetIndexCount() -> "int":
        return mIndexCount

    def StaticIB(pD3D, theIndexCount):
        mpIB = 0
        mPosition = 0

        mbLocked = False

        mIndexCount = theIndexCount

        memset( mDesc, 0x00, len( mDesc ) )
        if len( IndexType ) == 2:
            mDesc.Format = D3DFMT_INDEX16
        else:
            assert( len( IndexType ) == 4 )
            mDesc.Format = D3DFMT_INDEX32

        mDesc.Size = len( IndexType ) * theIndexCount
        mDesc.Type = D3DRTYPE_INDEXBUFFER
        mDesc.Pool = D3DPOOL_MANAGED  #D3DPOOL_DEFAULT;

        mDesc.Usage = D3DUSAGE_WRITEONLY

        hr = pD3D.CreateIndexBuffer( mIndexCount * len( IndexType ), mDesc.Usage, mDesc.Format, mDesc.Pool, mpIB, None)

        assert( ( hr == D3D_OK ) and ( mpIB ) )

    def GetInterface() -> "LPDIRECT3DINDEXBUFFER9":
        return mpIB

    def Lock(theLockCount, theStartIndex) -> "IndexType":
        theStartIndex = 0
        pLockedData = 0

        # Ensure there is enough space in the IB for this data
        if theLockCount > mIndexCount:
            assert( False )
            return 0

        if mpIB:
            dwFlags = D3DLOCK_NOSYSLOCK

            dwSize = 0

            hr = mpIB.Lock( mPosition * len( IndexType ), theLockCount * len( IndexType ), VOID( pLockedData ), dwFlags )

            assert( hr == D3D_OK )
            if hr == D3D_OK:
                assert( pLockedData != 0 )
                mbLocked = True
                theStartIndex = mPosition
                mPosition += theLockCount

        return pLockedData

    def Unlock() -> None:
        if ( mbLocked ) and ( mpIB ):
            hr = mpIB.Unlock()
            assert( hr == D3D_OK )
            mbLocked = False

    ~StaticIB()
        Unlock()
        if mpIB:
            mpIB.Release()


StaticIB16 = StaticIB< unsigned short >
StaticIB32 = StaticIB< unsigned int >

# #endif  _STATICIB_H_
