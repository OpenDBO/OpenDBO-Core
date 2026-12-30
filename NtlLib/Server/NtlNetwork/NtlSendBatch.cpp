#include "stdafx.h"
#include "NtlSendBatch.h"

#include "NtlSession.h"
#include "NtlError.h"
#include "Utils.h"


namespace
{
	thread_local CNtlSendBatch* s_pCurrentBatch = nullptr;
}


CNtlSendBatch::CNtlSendBatch()
{
	_ASSERT(s_pCurrentBatch == nullptr);
	s_pCurrentBatch = this;
}

CNtlSendBatch::~CNtlSendBatch()
{
	Flush();
	s_pCurrentBatch = nullptr;
}

CNtlSendBatch* CNtlSendBatch::GetCurrent()
{
	return s_pCurrentBatch;
}

void CNtlSendBatch::Add(CNtlConnection* pConnection)
{
	CNtlSession* pSession = check_cast<CNtlSession*>(pConnection);

	if (m_sessions.insert(pSession).second)
		pSession->Acquire();	// it may be closed before the flush
}

void CNtlSendBatch::Flush()
{
	for (CNtlSession* pSession : m_sessions)
	{
		if (NTL_SUCCESS != pSession->FlushBatch())
			pSession->Disconnect(false);

		pSession->Release();
	}

	m_sessions.clear();
}
