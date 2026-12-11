# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/RTTI.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/RTTI.h` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# pragma once: Python only imports a module once, so this is now a feature

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# 커스텀 리얼 타임 타입 인포메이션 입니다.
# 일단 템플릿, 다중상속 검증 안됬습니다. 일반 상속 완벽 구현되구여
# 참고 서적은 게임 코딩 컴플릿 이구여
# 스트링 비교해서 적용하는거니까 실시간은 하지 마시구여
# 구현은 밑에 보세여
#
# 우선 헤더에서여 다음과 같이 너주구여 mfc랑 비슷합니다.
#
#
#
# class C호동
# {
# NTL_RTTI_SYSTEM_DECL;
# };
#
# class C형석 : public C호동
# {
# NTL_RTTI_SYSTEM_DECL;
#
# void 호동씨쵝오();
# };
#
# class C우디 : public C호동
# {
# NTL_RTTI_SYSTEM_DECL;
#
# void 우동동바보();
# };
#
# class C준철 : public C호동
# {
# NTL_RTTI_SYSTEM_DECL;
#
# void 맨날나만가지구머라그래();
# };
# 구현부에서는 다음과 같이 해줍니다.
#
# 우리는 우동동을 부모로 상속 받았다고 합니다.
#
# NTL_RTTI_SYSTEM_IMPL_NOPARENT(C호동);
# NTL_RTTI_SYSTEM_IMPL(C형석, C호동);
# NTL_RTTI_SYSTEM_IMPL(C우디, C호동);
# NTL_RTTI_SYSTEM_IMPL(C준철, C호동);


# 이렇게 해놓구여
# C호동 *pATM1 = new C형석;
# C호동 *pATM2 = new C우디;
# C호동 *pATM3 = new C준철;
#
# 대충 이렇게 되겠져 그담에 실시간에 임의의 호동포인터가 먼지를 알아내려면
# 다음과 같습니다.
#
# void On호동명령L버튼클릭()
#{
#
#	// 현재 호동 포인터가 준철 포인터진 알려면
#	if(pATM->GetCRTTIS().DerivesFrom(C준철::s_CRTTIS))
#  {
#      // 그리구 여기서 타입 캐스트 하고 준철씨의 함수를 부릅니다.
#      reinterpret_cast<C준철*>(pATM3)->맨날나만가지구머라그래();
#
#      // 이렇게 됩니다.
#  }
#
#}


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

import string  # surely this is on PyPI
import iostream  # surely this is on PyPI

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

NTL_RTTI_SYSTEM_DECL = True
\
def GetCRTTIS() -> "CNtlRTTI":
    return s_CRTTIS
s_CRTTIS: "CNtlRTTI" = None

NTL_RTTI_SYSTEM_IMPL_NOPARENT = lambda name: None
def s_CRTTIS(self, name) -> "CNtlRTTI": ...

NTL_RTTI_SYSTEM_IMPL = lambda name, parent: None
def s_CRTTIS(self, name, s_CRTTIS) -> "CNtlRTTI": ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlRTTI:
    # public:  (we are all consenting adults here)
    def __init__(self, className): ...
    def __init__(self, className, baseRTTI): ...

    # public:  (we are all consenting adults here)
    def GetClassName(self) -> "str": ...
    def IsExactly(self, rtti) -> "bool": ...
    def DerivesFrom(self, rtti) -> "bool": ...

    # private:  (we are all consenting adults here)
    def __init__(self, obj): ...
    self.operator = (const CNtlRTTI& obj)

    # private:  (we are all consenting adults here)
    self.m_className: "str" = None
    self.m_pBaseRTTI: "CNtlRTTI" = None

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
