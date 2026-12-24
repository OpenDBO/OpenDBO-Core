#pragma once


#include "NtlConnection.h"


// Session delete macro
#define RELEASE_SESSION(p)			if(p) { p->Release(); }


class CNtlSession : public CNtlConnection
{
	friend class CNtlSessionListBase;

public:

	CNtlSession(SESSIONTYPE sessionType);
	virtual ~CNtlSession();


public:

	virtual int						OnConnect();

	virtual int						OnAccept();

	virtual void					OnClose() {}

	virtual void					SetDestroy() { SetStatus(STATUS_DESTROY); } 

	virtual int						OnDispatch(CNtlPacket * pPacket);

	// true for sessions with game clients: their packets can be shorter than the struct of the opcode,
	// so OnDispatch gets a copy padded with zeros instead of a view into the receive buffer
	virtual bool					PadsReceivedPackets() const { return false; }

public:

	int								ProcessPacket();

	// server-to-server key (DBO_SERVER_LINK_KEY): unset, links work as before. Set, a connecting server sends it first
	// and an accepted server session drops the link unless its first packet carries the same key
	static bool					IsServerLinkKeySet();

	void						SendServerLinkKey();

	void						RequireServerLinkKey() { m_bServerLinkKeyPending = true; }

	// a session of the game client: sends our key, everything after it is encrypted
	int							OpenSecureChannel() { return StartSecureChannel(); }

private:

	bool						CheckServerLinkKey(CNtlPacket& rPacket);

public:

	HSESSION						GetHandle() { return m_hSession; }

	HSESSION						GetAcceptingHandle() { return m_hAcceptingSession; }

	SESSIONTYPE						GetSessionType() { return m_sessionType; }

	const UINT32					GetUniqueHandle() { return m_uniqueHandle; }


public:

	void							Acquire();

	void							Release();


public:

	static bool						IsInternalConnection(char* pIp);


protected:

	void							Init();

	void							Destroy();

	void							PacketLog() {}

private:

	CNtlSession&					operator=(CNtlSession&);


private:

	DWORD							m_dwReferenceCount;

	HSESSION						m_hSession;

	HSESSION						m_hAcceptingSession;

	const SESSIONTYPE				m_sessionType;

	int								ALLOWED_DECRYPTION_FAILURE_COUNT = 1;

	int								m_nDecryptionFailureCount;

	UINT32							m_uniqueHandle;

	bool							m_bServerLinkKeyPending;

	bool							m_bSecureChannelBroken;

};
