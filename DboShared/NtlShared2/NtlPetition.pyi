# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPetition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPetition.h` (468 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#***********************************************************************************
#
#	File		:	NtlPetition.h
#
#	Begin		:	2008-04-10 오후 4:27:43
#
#	Copyright	:	ⓒ NTL-Inc Co. Ltd
#
#	strAuthor	:	Seung Goon. Chi   ( sgpro@ntl-inc.com )
#
#	strDesc		:
#
#***********************************************************************************
#-- include ------------------------------------------------------------------------
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlMail import *  # noqa: F403 (it is fine)
#-- define -------------------------------------------------------------------------
NTL_MIN_SIZE_QUESTION_CONTENT = (4)
NTL_MAX_SIZE_QUESTION_CONTENT = (256)

NTL_MIN_SIZE_CUSTOMER_SATISFACTION = (4)
NTL_MAX_SIZE_CUSTOMER_SATISFACTION = (512)

NTL_MIN_SIZE_PETITION_RESULTTEXT = (4)
NTL_MAX_SIZE_PETITION_RESULTTEXT = (512)

NTL_MIN_SIZE_NOTE = (0)
NTL_MAX_SIZE_NOTE = (512)

NTL_MAX_PETITION_GETLIST_COUNT = (20)

NTL_MAX_SIZE_RESERVEGMID = (256)//보류 GM ID
NTL_MAX_SIZE_RESERVEGMID_UNICODE = (256)//보류 GM ID


NTL_MAX_SIZE_STARTGMID = (256)// 대응 GM ID


NTL_MAX_SIZE_CHANGECATEGORYGMID = (256)// 전달 GM ID


NTL_MAX_SIZE_LOG_TEXT = (1024)

NTL_MAX_SIZE_PETITIONCOUNSEL_USERID = ( NTL_MAX_SIZE_USERID + NTL_MAX_SIZE_CHAR_NAME )


#-----------------------------------------------------------------------------------
#int Category2SelToEnum( int nCurrentSel1, int nCurrentSel2=0 );
def PetitionCategory1To2(nCategory1index) -> "list": ...
def PetitionCategory2To1(nCategory2index) -> "int": ...
def PetitionCategory2ToSelectionPos(nCategory2EnumValue) -> "int": ...
#-- Petition Data ------------------------------------------------------------------

LINKDATAID = unsigned int
INVALID_LINKDATAID = (((unsigned int)0xFFFFFFFFFFFFFFFF))

PETITIONID = LINKDATAID
INVALID_PETITIONID = INVALID_LINKDATAID

PETITION_CONSULTATIONID = LINKDATAID
INVALID_PETITION_CONSULTATIONID = INVALID_LINKDATAID

PETITION_CHATTINGID = LINKDATAID
INVALID_PETITION_CHATTINGID = INVALID_LINKDATAID

PETITION_MAILID = LINKDATAID
INVALID_PETITION_MAILID = INVALID_LINKDATAID

PETITION_CATEGORYID = LINKDATAID
INVALID_PETITION_CATEGORYID = INVALID_LINKDATAID

PETITION_INVOLVEDGMLISTID = LINKDATAID
INVALID_PETITION_INVOLVEDGMLISTID = INVALID_LINKDATAID

PETITIONCATEGORY = int

PETITIONTIME = sDBO_TIME

# Petition list Control Column information[ by sooshia 2008-09-10 ]
class ePetitionListColumn(IntEnum):
    PETITION_LIST_STATE = 0
    PETITION_LIST_NUMBER = auto()
    PETITION_LIST_CATEGORY1 = auto()
    PETITION_LIST_CATEGORY2 = auto()
    PETTTION_LIST_SERVER = auto()
    PETITION_LIST_CHARACTERNAME = auto()
    PETITION_LIST_DATE = auto()
    PETITION_LIST_PROGRESSSTATE = auto()
    PETITION_LIST_IMPORTANCE = auto()

    PETITION_LIST_COUNT = auto()
    PETITION_LIST_INVALID = 0xFFFFFFFF

class ePETITIONFINISHTYPE(IntEnum):
    PETITION_FINISHTYPE_WRONG = 0
    PETITION_FINISHTYPE_FINISH = auto()

    PETITION_FINISHTYPE_COUNT = auto()
    INVALID_FINISHTYPE = 0xFFFFFFFF

class ePETITIONSYSTEM_PETITIONINSERTTYPE(IntEnum):
    PETITION_INSERT_TYPE_USER = 0
    PETITION_INSERT_TYPE_GM = auto()

    PETITION_INSERT_TYPE_COUNT = auto()
    PETITION_INSERT_INVALID = 0xFFFFFFFF

class ePETITIONSYSTEM_CATEGORY_1(IntEnum):
    PETITION_CATEGORY_1_ACCUSE = 0  # 불량 이용자 신고
    PETITION_CATEGORY_1_BUG = auto()  # 버그 관련
    PETITION_CATEGORY_1_GAMEINFO = auto()  # 게임 정보
    PETITION_CATEGORY_1_STUCK = auto()  # 캐릭터 이동 불가

    PETITION_CATEGORY_1_COUNT = auto()
    PETITION_CATEGORY_1_INVALID = 0xFFFFFFFF

class ePETITIONSYSTEM_CATEGORY_2(IntEnum):
    PETITION_CATEGORY_2_ACCUSE_AUTOPROGRAM = 0  # 불법프로그램
    PETITION_CATEGORY_2_ACCUSE_FRAUD = auto()  # 사기
    PETITION_CATEGORY_2_ACCUSE_PAPERING = auto()  # 도배
    PETITION_CATEGORY_2_BUG_SYSTEM = auto()  # 시스템
    PETITION_CATEGORY_2_BUG_GRAPHIC = auto()  # 그래픽
    PETITION_CATEGORY_2_BUG_ETC = auto()  # 기타
    PETITION_CATEGORY_2_GAMEINFO = auto()  # 게임 정보
    PETITION_CATEGORY_2_STUCK = auto()  # 캐릭터 이동 불가
    PETITION_CATEGORY_2_CANCEL = auto()

    PETITION_CATEGORY_2_COUNT = auto()
    PETITION_CATEGORY_2_INVALID = 0xFFFFFFFF

g_nPetitionCategory1to2 = [ 3, 3, 1, 1 ]

class ePETITIONSYSTEM_DATASTATE(IntEnum):
    PETITIONSTATE_NONE = 0
    PETITIONSTATE_WAIT = auto()
    PETITIONSTATE_START = auto()
    PETITIONSTATE_FINISH = auto()

    PETITIONSTATE_COUNT = auto()
    PETITIONSTATE_INVALID = 0xFFFFFFFF


class ePETITIONSYSTEM_PROGRESSSTATE(IntEnum):
    PETITIONPROGRESSSTATE_NONE = 0
    PETITIONPROGRESSSTATE_REQUEST = auto()  # Petition 생성
    PETITIONPROGRESSSTATE_CANCEL = auto()  # 취소
    PETITIONPROGRESSSTATE_START = auto()  # 시작
    PETITIONPROGRESSSTATE_INIT = auto()  # 초기화
    PETITIONPROGRESSSTATE_WRONG = auto()  # 상담 불가
    PETITIONPROGRESSSTATE_RESERVE = auto()  # 보류
    PETITIONPROGRESSSTATE_FINISH = auto()  # 완료
    PETITIONPROGRESSSTATE_FINISHMAILSEND = auto()  # 메일 답변
    PETITIONPROGRESSSTATE_CHANGECATEGORY = auto()  # 전달
    PETITIONPROGRESSSTATE_CHATTING_START = auto()  # 챗팅 시작
    PETITIONPROGRESSSTATE_CHATTING_GMSAY = auto()  # GM이 말함
    PETITIONPROGRESSSTATE_CHATTING_USERSAY = auto()  # User가 말함
    PETITIONPROGRESSSTATE_CHATTING_END = auto()  # 챗팅 끝
    PETITIONPROGRESSSTATE_MAIL = auto()  # 메일
    PETITIONPROGRESSSTATE_CUSTOMERSATISFACTION = auto()  # 고객만족도
    PETITIONPROGRESSSTATE_NOTE = auto()  # 비고

    PETITIONPROGRESSSTATE_COUNT = auto()
    PETITIONPROGRESSSTATE_INVALID = 0xFFFFFFFF

@dataclass  # was a struct
class sPETITION_PROGRESSSTATE_DATA:
    self.objType: "ePETITIONSYSTEM_PROGRESSSTATE" = None
    self.petitionID: "PETITIONID" = None
    self.gmAccountId: "GMACCOUNTID" = None
    self.awchGMUserId = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID  + 1]
    self.awchPetitionCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

    class uDATA:
        @dataclass  # was a struct
        class sSTART:
            pass  # TODO(snake): port the rest of this

        @dataclass  # was a struct
        class sRESERVE:
            self.awchNote = [None] * NTL_MAX_SIZE_NOTE + 1  # was WCHAR[NTL_MAX_SIZE_NOTE + 1]  #비고

        @dataclass  # was a struct
        class sCHANGECATEGORY:
            self.eNewCategory1: "ePETITIONSYSTEM_CATEGORY_1" = None
            self.eNewCategory2: "ePETITIONSYSTEM_CATEGORY_2" = None

        @dataclass  # was a struct
        class sFINISH:
            self.eFinishType: "ePETITIONFINISHTYPE" = None
            self.eNewCategory1: "ePETITIONSYSTEM_CATEGORY_1" = None
            self.eNewCategory2: "ePETITIONSYSTEM_CATEGORY_2" = None
            self.awchPetitionResultText = [None] * NTL_MAX_SIZE_PETITION_RESULTTEXT + 1  # was WCHAR[NTL_MAX_SIZE_PETITION_RESULTTEXT + 1]

        @dataclass  # was a struct
        class sMAIL:
            self.targetAccountID: "ACCOUNTID" = None
            self.targetCharID: "CHARACTERID" = None
            self.wszTargetName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 받을 캐릭 이름
            self.eMailType: "eMAIL_TYPE" = None  # eMAIL_TYPE
            self.eSenderType: "eMAIL_SENDER_TYPE" = None  #eMAIL_SENDER_TYPE
            self.sItemData: "sITEM_DATA" = None  #아이템정보
            self.dwZenny: "DWORD" = None  # Req or Give Zenny
            self.byDay: "BYTE" = None  # 유효만료날짜 최대 10일
            self.byTextSize: "BYTE" = None
            self.wszText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]  # 메일내용

        @dataclass  # was a struct
        class sINIT:
            pass  # TODO(snake): port the rest of this

        @dataclass  # was a struct
        class sSAY:  # Start, End, GM Say, User Say
            self.wResultCode: "WORD" = None
            self.userAccountId: "GMACCOUNTID" = None
            self.awchUserId = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID  + 1]
            self.awchUserCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
            self.serverFarmID: "SERVERFARMID" = None
            self.wMessageLengthInUnicode: "WORD" = None
            self.wszPetitionSay = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]


    # public:  (we are all consenting adults here)
    def __init__(self):
        super().__init__()  # was a C++ initializer list: objType ( PETITIONPROGRESSSTATE_INVALID )
        def petitionID(self, arg1) -> ",":
            def gmAccountId(self, arg1) -> ",":
                memset( awchGMUserId, 0x00, len( awchGMUserId ) )
                memset( awchPetitionCharName, 0x00, len( awchPetitionCharName ) )

    def __init__(self, _objType, _petitionID, _gmAccountId, _pawchGMUserId, _pawchPetitionCharName):
        super().__init__()  # was a C++ initializer list: objType ( _objType )
        def petitionID(self, _petitionID) -> ",":
            def gmAccountId(self, _gmAccountId) -> ",":
                CopyMemory( awchGMUserId, _pawchGMUserId, len( awchGMUserId ) )
                CopyMemory( awchPetitionCharName, _pawchPetitionCharName, len( awchPetitionCharName ) )



class PETITION_CONSULTATIONDATA_WRITEBY(IntEnum):
    PETITION_CONSULTATIONDATA_WRITEBY_TYPE_USER = 0
    PETITION_CONSULTATIONDATA_WRITEBY_TYPE_GM = auto()

    PETITION_CONSULTATIONDATA_WRITEBY_TYPE_COUNT = auto()
    PETITION_CONSULTATIONDATA_WRITEBY_INVALID = 0xFFFFFFFF

class ePETITIONDATALOADTYPE(IntEnum):
    PETITION_DATA_SUMMARY = auto()
    PETITION_DATA_DETAILS = auto()

    PETITION_DATA_COUNT = auto()
    PETITION_DATA_INVALID = -1

class eCUSTOMERSATISFACTION(IntEnum):
    CUSTOMERSATISFACTION_NULL = auto()
    CUSTOMERSATISFACTION_VERYGOOD = auto()
    CUSTOMERSATISFACTION_GOOD = auto()
    CUSTOMERSATISFACTION_NORMAL = auto()
    CUSTOMERSATISFACTION_BAD = auto()
    CUSTOMERSATISFACTION_VERYBAD = auto()

    CUSTOMERSATISFACTION_COUNT = auto()
    CUSTOMERSATISFACTION_INVALID = -1

#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sPETITIONLISTDATA:
    self.petitionId: "PETITIONID" = None

    self.serverfarmID: "SERVERFARMID" = None
    self.userAccountID_PetitionCreate: "ACCOUNTID" = None
    self.userCharacterID_PetitionCreate: "CHARACTERID" = None
    self.awchUserCharacterName_PetitionCreate = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.awchGMCharacterName_PetitionCreate = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 없애자

    self.eCategory1: "ePETITIONSYSTEM_CATEGORY_1" = None
    self.eCategory2: "ePETITIONSYSTEM_CATEGORY_2" = None

    self.tmCreateTime: "PETITIONTIME" = None

    self.eIsCreateWho: "ePETITIONSYSTEM_PETITIONINSERTTYPE" = None  # 없애자

    self.ePetitionDataState: "ePETITIONSYSTEM_DATASTATE" = None
    self.ePetitionProgressState: "ePETITIONSYSTEM_PROGRESSSTATE" = None

    # public:  (we are all consenting adults here)
    def __init__(self):
        super().__init__()  # was a C++ initializer list: petitionId ( INVALID_PETITIONID )
        def serverfarmID(self, arg1) -> ",":
            def userAccountID_PetitionCreate(self, arg1) -> ",":
                def userCharacterID_PetitionCreate(self, arg1) -> ",":
                    def eCategory1(self, arg1) -> ",":
                        def eCategory2(self, arg1) -> ",":
                            def tmCreateTime(self) -> ",":
                                def ePetitionDataState(self, arg1) -> ",":
                                    def ePetitionProgressState(self, arg1) -> ",":
                                        memset( awchUserCharacterName_PetitionCreate, 0, len( awchUserCharacterName_PetitionCreate ) )

#end of struct sPETITIONLISTDATA

#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sPETITIONDATA:
    self.petitionId: "PETITIONID" = None  # 접수번호
    self.serverfarmID: "SERVERFARMID" = None  # 서버

    self.userAccountID_PetitionCreate: "ACCOUNTID" = None  # Petition 생성당시 유져의 Account ID ( 시리얼 : 무조건 채워진다 )
    self.userCharacterID_PetitionCreate: "CHARACTERID" = None  # Petition 생성당시 유져의 Char ID ( 시리얼 : 무조건 채워진다 )
    self.gmAccountID_PetitionCreate: "GMACCOUNTID" = None  # Petition을 생성한 GM의 Account ID ( 시리얼 : 유져 생성시 - INVALID )
    self.gmCharacterID_PetitionCreate: "CHARACTERID" = None  # Petition을 생성한 GM의 Account ID ( 시리얼 : 유져 생성시 - INVALID )

    self.awchUserAccount_PetitionCreate = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]  # Petition 생성당시 유져의 Account ID ( 무조건 채워진다 )
    self.awchUserCharacterName_PetitionCreate = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # Petition 생성당시 유져의 Char ID ( 무조건 채워진다 )
    self.awchGMAccount_PetitionCreate = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]  # Petition을 생성한 GM의 Account ID ( 유져 생성시 "" )
    self.awchGMCharacterName_PetitionCreate = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # Petition을 생성한 GM의 Account ID ( 유져 생성시 "" )

    self.awchQuestionContent = [None] * NTL_MAX_SIZE_QUESTION_CONTENT + 1  # was WCHAR[NTL_MAX_SIZE_QUESTION_CONTENT + 1]  # 문의 내용
    self.eCustomerSatisfaction: "eCUSTOMERSATISFACTION" = None  # 고객 만족도
    self.awchPetitionResultText = [None] * NTL_MAX_SIZE_PETITION_RESULTTEXT + 1  # was WCHAR[NTL_MAX_SIZE_PETITION_RESULTTEXT + 1]  # 상담 결과
    self.awchNote = [None] * NTL_MAX_SIZE_NOTE + 1  # was WCHAR[NTL_MAX_SIZE_NOTE + 1]  # 비고 ( 보류할때 쓰는 비고 )

    self.eCategory_Create1: "ePETITIONSYSTEM_CATEGORY_1" = None
    self.eCategory_Create2: "ePETITIONSYSTEM_CATEGORY_2" = None

    self.eCategory_Now1: "ePETITIONSYSTEM_CATEGORY_1" = None
    self.eCategory_Now2: "ePETITIONSYSTEM_CATEGORY_2" = None

    self.tmCreateTime: "PETITIONTIME" = None
    self.tmFinishTime: "PETITIONTIME" = None
    self.tmStartTime: "PETITIONTIME" = None

    self.bIsMailSend: "bool" = None
    self.bIsFinish: "bool" = None
    self.eIsCreateWho: "ePETITIONSYSTEM_PETITIONINSERTTYPE" = None  # Petition을 GM이 생성했냐 유져가 생성했는지를 표시

    self.ePetitionDataState: "ePETITIONSYSTEM_DATASTATE" = None
    self.ePetitionProgressState: "ePETITIONSYSTEM_PROGRESSSTATE" = None

    self.awchBlackList = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[ NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]

    #bool									bIsConnectUser;
    #SERVERFARMID							serverfarmID_ConnectUser;
    #WCHAR									awchUserCharacterName_ConnectUser[NTL_MAX_SIZE_CHAR_NAME + 1];
    #CHARACTERID							characterID_ConnectUser;

    self.gmAccountID_Consult: "GMACCOUNTID" = None  # 대응 정보의 GM Account ID( 시리얼 )
    self.awchGMAccount_Consult = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]  # 대응 상황의 GM Account ( Char )
    self.awchGMCharName_Consult = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 대응 상황의 GM 이름

    self.awchReserveGMID = [None] * NTL_MAX_SIZE_RESERVEGMID_UNICODE + 1  # was WCHAR[NTL_MAX_SIZE_RESERVEGMID_UNICODE + 1]  #대응 상황의 보류 GM ID
    self.awchStartGMID = [None] * NTL_MAX_SIZE_STARTGMID + 1  # was WCHAR[NTL_MAX_SIZE_STARTGMID + 1]  # 대응 상황의 대응 GM ID
    self.awchChangeCategoryGMID = [None] * NTL_MAX_SIZE_CHANGECATEGORYGMID + 1  # was WCHAR[NTL_MAX_SIZE_CHANGECATEGORYGMID + 1]  # 대응상황의 카테고리 변경 GM ID

    # public:  (we are all consenting adults here)
    def __init__(self):
        super().__init__()  # was a C++ initializer list: petitionId ( INVALID_PETITIONID )
        def serverfarmID(self, arg1) -> ",":
            def userAccountID_PetitionCreate(self, arg1) -> ",":
                def userCharacterID_PetitionCreate(self, arg1) -> ",":
                    def gmAccountID_PetitionCreate(self, arg1) -> ",":
                        def gmCharacterID_PetitionCreate(self, arg1) -> ",":
                            def eCustomerSatisfaction(self, arg1) -> ",":
                                def eCategory_Create1(self, arg1) -> ",":
                                    def eCategory_Create2(self, arg1) -> ",":
                                        def eCategory_Now1(self, arg1) -> ",":
                                            def eCategory_Now2(self, arg1) -> ",":
                                                def tmCreateTime(self) -> ",":
                                                    def tmFinishTime(self) -> ",":
                                                        def tmStartTime(self) -> ",":
                                                            def bIsMailSend(self, false) -> ",":
                                                                def bIsFinish(self, false) -> ",":
                                                                    def eIsCreateWho(self, arg1) -> ",":
                                                                        def ePetitionDataState(self, arg1) -> ",":
                                                                            def ePetitionProgressState(self, arg1) -> ",":
                                                                                def gmAccountID_Consult(self, arg1) -> ",":
                                                                                    memset( awchUserAccount_PetitionCreate, 0, len( awchUserAccount_PetitionCreate ) )
                                                                                    memset( awchUserCharacterName_PetitionCreate, 0, len( awchUserCharacterName_PetitionCreate ) )
                                                                                    memset( awchGMAccount_PetitionCreate, 0, len( awchGMAccount_PetitionCreate ) )
                                                                                    memset( awchGMCharacterName_PetitionCreate, 0, len( awchGMCharacterName_PetitionCreate ) )

                                                                                    memset( awchQuestionContent, 0, len( awchQuestionContent ) )
                                                                                    memset( awchPetitionResultText, 0, len( awchPetitionResultText ) )
                                                                                    memset( awchNote, 0, len( awchNote ) )

                                                                                    memset( awchBlackList, 0, len( awchBlackList ) )
                                                                                    memset( awchGMAccount_Consult, 0, len( awchGMAccount_Consult ) )

                                                                                    memset( awchReserveGMID, 0, len(awchReserveGMID) )
                                                                                    memset( awchStartGMID, 0, len(awchStartGMID) )
                                                                                    memset( awchChangeCategoryGMID, 0, len( awchChangeCategoryGMID ) )
                                                                                    return

#end of struct sPETITIONDATA

#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sPETITION_COUNSELDATA:
    self.petitionId: "PETITIONID" = None
    self.ePetitionProgressState: "ePETITIONSYSTEM_PROGRESSSTATE" = None
    self.tmCreateTime: "PETITIONTIME" = None

    self.awchAccount = [None] * NTL_MAX_SIZE_PETITIONCOUNSEL_USERID + 1  # was WCHAR[NTL_MAX_SIZE_PETITIONCOUNSEL_USERID + 1]
    self.awchText = [None] * NTL_MAX_SIZE_LOG_TEXT + 1  # was WCHAR[NTL_MAX_SIZE_LOG_TEXT + 1]

    # public:  (we are all consenting adults here)
    def __init__(self):
        super().__init__()  # was a C++ initializer list: petitionId ( INVALID_PETITIONID )
        def ePetitionProgressState(self, arg1) -> ",":
            def tmCreateTime(self) -> ",":
                memset( awchAccount, 0, len( awchAccount ) )
                memset( awchText, 0, len( awchText ) )
#end of struct sPETITION_COUNSELDATA

#-- Petition Observer --------------------------------------------------------------
OBSERVERID = unsigned __int64
INVALID_OBSERVERID = 0xFFFFFFFFFFFFFFFF

class eGMSTATE(IntEnum):
    GMSTATE_LOGIN = 0
    GMSTATE_LOGOUT = auto()
    GMSTATE_COUNSELSTART = auto()
#end of enum( eGMSTATE )
#-----------------------------------------------------------------------------------
