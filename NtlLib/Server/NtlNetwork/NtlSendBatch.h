#pragma once

#include <unordered_set>

class CNtlConnection;
class CNtlSession;

// Holds back what a server loop sends to clients until Flush(), so all packets for one client from one round of the
// loop travel as one. Lives in the thread that runs the loop. Packets sent by other threads, and packets to other
// servers, go out at once.
class CNtlSendBatch
{
public:

	CNtlSendBatch();
	~CNtlSendBatch();

	CNtlSendBatch(const CNtlSendBatch&) = delete;
	CNtlSendBatch& operator=(const CNtlSendBatch&) = delete;

public:

	// the batch of the calling thread, or NULL
	static CNtlSendBatch*			GetCurrent();

	void							Add(CNtlConnection* pConnection);

	void							Flush();

private:

	std::unordered_set<CNtlSession*>	m_sessions;

};
