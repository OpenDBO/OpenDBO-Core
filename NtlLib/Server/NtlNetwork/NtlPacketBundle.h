#pragma once
// How packets travel between the game client and a server once the connection is encrypted, shared by both.
//
// Most packets are declared at their largest size and end in zeros. Those are cut off before sending, and the receiver
// fills the packet up again (NewReceivedPacketCopy in the client, CNtlSession::PadsReceivedPackets on the servers).
//
// A server also puts all packets for one client from one round of its main loop (CNtlSendBatch) into one encrypted
// packet. Its body is a bundle: a size in 2 bytes and that many bytes of packet, as often as needed. The client sends
// its packets one by one.

#include <vector>

#include "NtlPacket.h"

namespace NtlPacketBundle
{
	constexpr int ENTRY_HEADSIZE = sizeof(WORD);

	// a packet of the largest size still fits, on its own
	constexpr int MAX_BUNDLE_SIZE = PACKET_MAX_SIZE + ENTRY_HEADSIZE;	// with the packet header

	// the size of a packet body without the zeros at its end; the opcode always stays
	inline WORD GetTrimmedSize(const BYTE* pBody, WORD wSize)
	{
		while (wSize > sizeof(PACKETDATA) && pBody[wSize - 1] == 0)
			--wSize;

		return wSize;
	}

	class CWriter
	{
	public:

		bool		IsEmpty() const { return m_data.size() <= PACKET_HEADSIZE; }

		bool		HasRoomFor(WORD wSize) const { return m_data.size() + ENTRY_HEADSIZE + wSize <= MAX_BUNDLE_SIZE; }

		void		Add(const BYTE* pBody, WORD wSize)
		{
			if (m_data.empty())
			{
				m_data.reserve(MAX_BUNDLE_SIZE);
				m_data.resize(PACKET_HEADSIZE);
			}

			const BYTE* pSize = reinterpret_cast<const BYTE*>(&wSize);
			m_data.insert(m_data.end(), pSize, pSize + ENTRY_HEADSIZE);
			m_data.insert(m_data.end(), pBody, pBody + wSize);
		}

		// the whole packet; its header is for the caller to fill in
		const BYTE*	GetPacket() const { return m_data.data(); }

		WORD		GetPacketSize() const { return static_cast<WORD>(m_data.size()); }

		// keeps the memory for the next bundle
		void		Clear() { m_data.clear(); }

	private:

		std::vector<BYTE>	m_data;
	};

	class CReader
	{
	public:

		CReader(const BYTE* pBody, WORD wSize) : m_pPos(pBody), m_pEnd(pBody + wSize) {}

		bool		IsAtEnd() const { return m_pPos == m_pEnd; }

		// the next packet body; false when the bundle is broken
		bool		Read(const BYTE*& rpBody, WORD& rwSize)
		{
			if (m_pEnd - m_pPos < ENTRY_HEADSIZE)
				return false;

			memcpy(&rwSize, m_pPos, ENTRY_HEADSIZE);
			m_pPos += ENTRY_HEADSIZE;

			if (rwSize < sizeof(PACKETDATA) || m_pEnd - m_pPos < rwSize)
				return false;

			rpBody = m_pPos;
			m_pPos += rwSize;
			return true;
		}

	private:

		const BYTE*			m_pPos;
		const BYTE* const	m_pEnd;
	};
}
