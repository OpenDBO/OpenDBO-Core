#pragma once
// How packets travel between the game client and a server once the connection is encrypted, shared by both.
//
// Most packets are declared at their largest size and end in zeros. Those are cut off before sending, and the receiver
// fills the packet up again (NewReceivedPacketCopy in the client, CNtlSession::PadsReceivedPackets on the servers).
//
// A server also puts all packets for one client from one round of its main loop (CNtlSendBatch) into one encrypted
// packet. Its body is a bundle: a size in 2 bytes and that many bytes of packet, as often as needed. Unused fields and
// small numbers leave zeros inside a packet too, so a bundle holds the packed form of a packet when that is smaller.
// The client sends its packets one by one.

#include <array>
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

	// The packed form of a packet body: for every 8 bytes, one byte with a bit for each that is not zero, then those bytes.
	constexpr WORD PACKED = 0x8000;	// set in the size of an entry
	constexpr int PACK_GROUP = 8;
	constexpr int MAX_PACKED_SIZE = PACKET_MAX_SIZE + PACKET_MAX_SIZE / PACK_GROUP + 1;

	using UnpackBuffer = std::array<BYTE, PACKET_MAX_SIZE + PACK_GROUP>;

	inline WORD Pack(const BYTE* pBody, WORD wSize, BYTE* pPacked)
	{
		BYTE* pOut = pPacked;

		for (int nGroup = 0; nGroup < wSize; nGroup += PACK_GROUP)
		{
			BYTE& rbyUsed = *pOut++;
			rbyUsed = 0;

			for (int i = 0; i < PACK_GROUP && nGroup + i < wSize; ++i)
			{
				if (pBody[nGroup + i] != 0)
				{
					rbyUsed |= 1 << i;
					*pOut++ = pBody[nGroup + i];
				}
			}
		}

		return static_cast<WORD>(pOut - pPacked);
	}

	// the size of the packet body, or 0 when the packed form is broken
	inline WORD Unpack(const BYTE* pPacked, WORD wSize, UnpackBuffer& rBody)
	{
		const BYTE* const pEnd = pPacked + wSize;
		size_t nSize = 0;

		while (pPacked != pEnd)
		{
			if (nSize + PACK_GROUP > rBody.size())
				return 0;

			const BYTE byUsed = *pPacked++;

			for (int i = 0; i < PACK_GROUP; ++i)
			{
				const bool bUsed = (byUsed & (1 << i)) != 0;
				if (bUsed && pPacked == pEnd)
					return 0;

				rBody[nSize++] = bUsed ? *pPacked++ : 0;
			}
		}

		return nSize == 0 ? 0 : GetTrimmedSize(rBody.data(), static_cast<WORD>(nSize));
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

			std::array<BYTE, MAX_PACKED_SIZE> packed;
			const WORD wPackedSize = Pack(pBody, wSize, packed.data());

			if (wPackedSize < wSize)
				AddEntry(wPackedSize | PACKED, packed.data(), wPackedSize);
			else
				AddEntry(wSize, pBody, wSize);
		}

		// the whole packet; its header is for the caller to fill in
		const BYTE*	GetPacket() const { return m_data.data(); }

		WORD		GetPacketSize() const { return static_cast<WORD>(m_data.size()); }

		// keeps the memory for the next bundle
		void		Clear() { m_data.clear(); }

	private:

		void		AddEntry(WORD wHead, const BYTE* pData, WORD wSize)
		{
			const BYTE* pHead = reinterpret_cast<const BYTE*>(&wHead);
			m_data.insert(m_data.end(), pHead, pHead + ENTRY_HEADSIZE);
			m_data.insert(m_data.end(), pData, pData + wSize);
		}

		std::vector<BYTE>	m_data;
	};

	class CReader
	{
	public:

		CReader(const BYTE* pBody, WORD wSize) : m_pPos(pBody), m_pEnd(pBody + wSize) {}

		bool		IsAtEnd() const { return m_pPos == m_pEnd; }

		// the next packet body, valid until the next call; false when the bundle is broken
		bool		Read(const BYTE*& rpBody, WORD& rwSize)
		{
			if (m_pEnd - m_pPos < ENTRY_HEADSIZE)
				return false;

			memcpy(&rwSize, m_pPos, ENTRY_HEADSIZE);
			m_pPos += ENTRY_HEADSIZE;

			const bool bPacked = (rwSize & PACKED) != 0;
			rwSize &= ~PACKED;

			if (m_pEnd - m_pPos < rwSize)
				return false;

			rpBody = m_pPos;
			m_pPos += rwSize;

			if (bPacked)
			{
				rwSize = Unpack(rpBody, rwSize, m_unpacked);
				rpBody = m_unpacked.data();
			}

			return rwSize >= sizeof(PACKETDATA) && rwSize <= PACKET_MAX_SIZE;
		}

	private:

		UnpackBuffer		m_unpacked;
		const BYTE*			m_pPos;
		const BYTE* const	m_pEnd;
	};
}
