//***********************************************************************************
//
//	File		:	NtlPacket.h
//
//	Begin		:	2005-12-13
//
//	Copyright	:	ⓒ NTL-Inc Co., Ltd
//
//	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
//
//	Desc		:	Network Packet Class
//
//***********************************************************************************

#pragma once

typedef unsigned long long      QWORD;


//------------------------------------------------------------------
//
//------------------------------------------------------------------
// 
typedef struct STHeaderBase
{
	WORD		wPacketLen:15;
	WORD		bEncrypt:1; // specify packet header encryption
	WORD		packetSequence;
	QWORD		checksumm;

} STHeaderBase, *LPSTHeaderBase;

#pragma pack(push, 1)  /* push current alignment to stack */
typedef struct PACKETDATA
{
	WORD	wOpCode;

} PACKETDATA, * LPPACKETDATA;
#pragma pack(pop)   /* restore original alignment from stack */


//------------------------------------------------------------------
//
//------------------------------------------------------------------
const int		PACKET_LIMIT_SIZE = 0x7FFF; // except encrypt 1 bit
const int		PACKET_HEADSIZE	= sizeof(STHeaderBase);
const WORD		PACKET_MAX_SEQUENCE = 0xFFFF; // max value of packet sequence
const int		PACKET_MAX_SIZE = 4095; // 일반적으로 사용되는 packet 최대 값
//------------------------------------------------------------------



class CNtlPacket
{
public:


	CNtlPacket();
	CNtlPacket(CNtlPacket & rhs);
	CNtlPacket(BYTE * pPacketData, WORD wPacketBodySize);
	CNtlPacket(WORD wPacketBodySize);
	CNtlPacket(BYTE * pAttachBuffer);

	//
	//	CNtlPacket(BYTE * pBuffer, int nSize);

	//
	virtual ~CNtlPacket();


public:

	//
	void							Destroy();

	//
	void							AttachData(BYTE * pPacketBuffer, WORD wBufferUsedSize);

	//
	virtual void					Attach(BYTE * pPacketBuffer);
	//
	void							InitUseExternalBuffer(BYTE * pPacketBuffer, WORD wBufferUsedSize);

	// copy of rhs in an own buffer of at least wMinBufferSize bytes, zero filled past the copied bytes. The used size stays rhs's
	void							InitPaddedCopy(CNtlPacket & rhs, WORD wMinBufferSize);
private:

	//
	void							Realloc(int nSize);



public:


	//
	bool							IsValidHeader();

	//
	bool							IsValidTailer();

	//
	bool							IsValidPacket();

	//
	void							CopyToBuffer(BYTE * pDestBuffer, int nSize);

	//
	void							CopyFromBuffer(BYTE * pSrcBuffer, int nSize);

	//
	void							ReadData(void * pDest, int nSize);

	//
	void							WriteData(void * pSrc, int nSize);

	virtual int						GetHeaderSize() {return PACKET_HEADSIZE;}

public:


	//
	void							SetPacket(BYTE * pPacketData, WORD wPacketSize);

	//
	virtual void					SetPacketLen(WORD wPacketLen);

	//
	void							SetUsedSize(WORD wSize) { m_wBufferUsedSize = wSize; }

	// 현재 사용되는 버퍼길이를 세팅되어있는 메시지크기로 변경한다
	void							SetPacketLenToUsedSize() { m_wBufferUsedSize = GetPacketLen(); } 

	//
	void							AdjustPacketLen(WORD wPacketLen) { SetPacketLen(wPacketLen); SetPacketLenToUsedSize(); }



public:


	//
	BYTE *							GetPacketBuffer() { return m_pPacketBufferPtr; }

	//
	LPSTHeaderBase					GetPacketHeader() { return	m_pPacketHeader; }

	//
	BYTE *							GetPacketData() { return m_pPacketData; }

	//
	WORD							GetPacketLen() { return (WORD)GetHeaderSize() + GetPacketDataSize(); }

	//
	virtual WORD					GetPacketDataSize() { return m_pPacketHeader->wPacketLen; }

	//
	WORD							GetUsedSize() { return m_wBufferUsedSize; }


public:


	CNtlPacket &					operator =( CNtlPacket & rhs );

	CNtlPacket &					operator <<( CNtlPacket & rhs );

	CNtlPacket &					operator >>( CNtlPacket & rhs );


	CNtlPacket &					operator <<( bool arg );

	CNtlPacket &					operator <<( int arg );

	CNtlPacket &					operator <<( long arg );

	CNtlPacket &					operator <<( DWORD arg );

	CNtlPacket &					operator <<( LPTSTR arg );



	CNtlPacket &					operator >>( bool & arg );

	CNtlPacket &					operator >>( int & arg );

	CNtlPacket &					operator >>( long & arg );

	CNtlPacket &					operator >>( DWORD & arg );

	CNtlPacket &					operator >>( LPTSTR arg );


protected:

	void							Init();

	void							InitUseInternalBuffer(const BYTE * pPacketBuffer, WORD wBufferUsedSize, WORD wBufferCapacity = 0);


protected:


	BYTE *							m_pAllocateBuffer;					// 메시지 버퍼 포인터

	BYTE *							m_pPacketBufferPtr;					// 메시지 버퍼 포인터

	BYTE *							m_pEndPos;							// 메시지 버퍼의 맨 끝점 (접근시 이 지점을 넘어서면 안된다)

	WORD							m_wBufferCapacity;					// readable bytes at m_pPacketBufferPtr: the used size, or more when zero padded

	WORD							m_wBufferUsedSize;					// 메시지 버퍼의 사용 크기


	LPSTHeaderBase					m_pPacketHeader;					// 패킷헤더
		
	BYTE *							m_pPacketData;						// 패킷데이터

	BYTE *							m_pReadDataPos;						// 읽기 데이타 위치

	BYTE *							m_pWriteDataPos;					// 쓰기 데이타 위치

};


//------------------------------------------------------------------
//	A packet of the structure T. Length and number come from the structure, every other field starts at zero.
//	Not for BEGIN_PROTOCOL_IDENTITY names: they are aliases and carry the number of the original.
//
//		TNtlPacket<sGU_CHAR_REVIVAL_RES> packet;
//		packet->wResultCode = GAME_SUCCESS;
//		Send(handle, &packet);
//------------------------------------------------------------------
template <class T>
class TNtlPacket : public CNtlPacket
{
	static_assert(sizeof(T) <= PACKET_LIMIT_SIZE, "the length does not fit into the packet header");

public:

	TNtlPacket()
		:CNtlPacket(static_cast<WORD>(sizeof(T)))
	{
		GetData()->wOpCode = T().wOpCode;
	}

	T *								GetData() { return reinterpret_cast<T *>(GetPacketData()); }

	T *								operator ->() { return GetData(); }
};
