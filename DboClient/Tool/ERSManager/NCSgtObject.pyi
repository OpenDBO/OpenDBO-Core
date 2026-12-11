# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSManager/NCSgtObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ERSManager/NCSgtObject.h` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import windows  # surely this is on PyPI
import assert  # surely this is on PyPI


# template <class T> class NCSgtObject  (duck typing has entered the chat)


# NCSgtObject<classname>와 동일.
# #if !defined (NCSGT)  (preprocessor? i barely know her)
NCSGT = lambda classname: None
Sgt##classname
# #endif /* NCSGT */


#-------------------------------------------------------------
# ! '싱글톤-오브젝트' 관련 매크로 정의.
# # NCDeclareSGT	: 해당클래스 앞에 Sgt를 붙인 이름을
# #				 '싱글톤-오브젝트'로 명한다.
# #
# # NCDefInitSGT,
# # NCInitSGT		: '싱글톤-오브젝트'를 초기화하는 함수를 호출.
# # NCDestroySGT	: '싱글톤-오브젝트'를 해제시키는 함수를 호출.
# #
# # NCGetSGT		: '싱글톤-오브젝트'를 참조하는데 사용.
#------------------------------------------------------------
# #if !defined (NCDeclareSGT)
NCDeclareSGT = lambda classname: None
classname: "class" = None
\
# typedef NCSgtObject<classname> NCSGT(classname)
# #endif /* NCDeclareSGT */


# #if !defined (NCDefInitSGT)
NCDefInitSGT = lambda classname: None
def NCSGT(Init):  # default constructor
    # #endif /* NCDefInitSGT */

    # #if !defined (NCInitSGT)
    NCInitSGT = lambda classname, argu: None
    { \
def NCSGT(classname):
    assert( not NCSGT(classname).ms_pObject ); \
def NCSGT(classname):
    # #endif /* NCInitSGT */


    # #if !defined (NCDestroySGT)
    NCDestroySGT = lambda classname: None
    def NCSGT(Destroy):
        # #endif /* NCDestroySGT */


        # #if !defined (NCGetSGT)
        NCGetSGT = lambda classname: None
        def NCSGT(Get):
            # #endif /* NCGetSGT */

            # #if !defined (NCIsInitedSGT)
            NCIsInitedSGT = lambda classname: None
            def NCSGT(IsInit):
                pass  # TODO(snake): port the rest of this
                # #endif /* NCIsInitedSGT */


                #----------------------------------------------------
                # ! '싱글톤(Singleton)-오브젝트' 클래스
                # # 만약, 클래스의 T의 생성자와 소멸자 둘 중 하나라도
                # #public 되어있지 않을 경우,
                # # 싱글톤-오브젝트로 사용할 수 없다.
                # \brief 싱글톤-오브젝트 클래스
                #----------------------------------------------------
                # template <class T> class NCSgtObject  (duck typing has entered the chat)
if True:  # scoped block (python does not have those, so here is an if)
    # public:  (we are all consenting adults here)
    # ! 싱글톤-오브젝트를 초기화(메모리 할당)시킨다.
    # # 만약, 이미 할당되어 있을 경우에는 메모리를 재할당하지 않는다.
    static void Init()
    static void Init( bool binit )

    # ! 싱글톤-오브젝트를 해제시킨다.
    # # 초기화 된 오브젝트는 반드시 Destory()를 호출해 주어야 한다.
    static void Destroy()

    # ! 싱글톤-오브젝트를 참조한다.
    # # 반드시 초기화(Init) 후 호출한다.
    static T* Get()


    static bool IsInit()


    #---------------
    # 생성자/소멸자
    #---------------
    # private:  (we are all consenting adults here)
    NCSgtObject( bool binit = True )

    # public:  (we are all consenting adults here)
    virtual ~NCSgtObject()

    #----------
    # 맴버변수
    #----------
    # public:  (we are all consenting adults here)
    ms_pObject: "T" = None
    # private:  (we are all consenting adults here)
    ms_pThis: "NCSgtObject<T>" = None







# inline
from NCSgtObject import *  # noqa: F403 (it is fine)
