# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPetition.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlPetition.cpp` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-- include ------------------------------------------------------------------------
from stdafx import *  # noqa: F403 (it is fine)
from NtlPetition import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI
#-----------------------------------------------------------------------------------

#//------------------------------------------------------------------------------
#//	author:  sooshia
#//	date:    2008-09-04
#//	Purpose: 선택된 카테고리의 enum값을 반환
#//------------------------------------------------------------------------------
#int Category2SelToEnum( int nCurrentSel1, int nCurrentSel2 )
#{
#	int nCategoryIndexStart[PETITION_CATEGORY_1_COUNT+1] = {0,};
#	for (int i=0 ; i<PETITION_CATEGORY_1_COUNT ; i++)
#	{
#		nCategoryIndexStart[i+1] = nCategoryIndexStart[i] + g_nPetitionCategory1to2[i];
#	}
#
#	return nCategoryIndexStart[nCurrentSel1] + nCurrentSel2;
#}

#------------------------------------------------------------------------------
#	author:  sooshia
#	date:    2008-09-04
#	Purpose: 카테고리2의 enum값을 받아서 몇 번째 selection에 해당하는지 반환
#------------------------------------------------------------------------------
def PetitionCategory2ToSelectionPos(nCategory2) -> "int":
    if nCategory2<0 or nCategory2>=PETITION_CATEGORY_2_COUNT:
        return -1  # error

    nCategoryIndexStart = [0,]
    for i in range(0, PETITION_CATEGORY_1_COUNT):
        nCategoryIndexStart[i+1] = nCategoryIndexStart[i] + g_nPetitionCategory1to2[i]
        if nCategory2>=nCategoryIndexStart[i] and nCategory2<nCategoryIndexStart[i+1]:
            return nCategory2-nCategoryIndexStart[i]
    return -1  # invalid

#------------------------------------------------------------------------------
#	author:  sooshia
#	date:    2008-10-24
#	Purpose: 카테고리1의 enum값을 받아서 이에 해당하는 카테고리2의 enum값을 반환
#------------------------------------------------------------------------------
def PetitionCategory1To2(nCategory1) -> "list":
    vecCategory2Value: "list" = None
    if nCategory1<0 or nCategory1>=PETITION_CATEGORY_1_COUNT:
        vecCategory2Value.clear()
        return vecCategory2Value  # error

    nCategoryIndexStart = [0,]
    for i in range(0, PETITION_CATEGORY_1_COUNT):
        nCategoryIndexStart[i+1] = nCategoryIndexStart[i] + g_nPetitionCategory1to2[i]

    for nCategory2 in range(nCategoryIndexStart[nCategory1], nCategoryIndexStart[nCategory1+1]):
        vecCategory2Value.push_back(nCategory2)

    return vecCategory2Value

#------------------------------------------------------------------------------
#	author:  sooshia
#	date:    2008-10-24
#	Purpose: 카테고리2의 enum값을 받아서 이에 해당하는 카테고리1의 enum값을 반환
#------------------------------------------------------------------------------
def PetitionCategory2To1(nCategory2) -> "int":
    if nCategory2<0 or nCategory2>=PETITION_CATEGORY_2_COUNT:
        return -1  # error

    nCategoryIndexStart = [0,]
    for i in range(0, PETITION_CATEGORY_1_COUNT):
        nCategoryIndexStart[i+1] = nCategoryIndexStart[i] + g_nPetitionCategory1to2[i]
        if nCategory2>=nCategoryIndexStart[i] and nCategory2<nCategoryIndexStart[i+1]:
            return i
    return -1  # invalid
