#pragma once

#include <stdint.h>
#include <map>
#include <set>
#include <string>

// Server-driven weather shared by every player of a world, on every channel.
// Visual only: no combat, drop, table or character state depends on it.
//
// The server picks the weather of each world zone from the UTC time, so all
// channels and late joiners agree without any synchronization. Clients that
// announce the capability on UG_GAME_ENTER_REQ receive GU_SHARED_WEATHER_NFY;
// other clients keep the weather of the map's field properties.
namespace NtlSharedWeather
{
    const uint32_t CapabilityMagic = 0x31544857; // "WHT1", little endian
    const uint16_t Version = 1;
    const uint32_t InvalidId = 0xffffffff;
    const uint32_t MaxFadeMs = 60000;

    // Values are the emitter ids of the client's native weather property.
    enum Weather
    {
        Clear = 0, Rain = 1, HeavyRain = 2, Snow = 3, HeavySnow = 4,
        WindSnow = 8, HeavySand = 9, Sand = 10, WindRain = 11,
        LightWindSnow = 16, Fog = 17, Dust = 18,
        Native = 255 // no override: the map's own weather
    };

    inline bool ValidWeather(uint8_t weather)
    {
        switch (weather)
        {
        case Clear: case Rain: case HeavyRain: case Snow: case HeavySnow:
        case WindSnow: case HeavySand: case Sand: case WindRain:
        case LightWindSnow: case Fog: case Dust: case Native:
            return true;
        default:
            return false;
        }
    }

    inline std::string Trim(const std::string& value)
    {
        const size_t first = value.find_first_not_of(" \t");
        if (first == std::string::npos) return std::string();
        return value.substr(first, value.find_last_not_of(" \t") - first + 1);
    }

    inline bool ParseUnsigned(const std::string& value, uint32_t minimum, uint32_t maximum, uint32_t& result)
    {
        if (value.empty() || value.size() > 10) return false;
        uint64_t number = 0;
        for (size_t i = 0; i < value.size(); ++i)
        {
            if (value[i] < '0' || value[i] > '9') return false;
            number = number * 10 + (value[i] - '0');
            if (number > maximum) return false;
        }
        if (number < minimum) return false;
        result = static_cast<uint32_t>(number);
        return true;
    }

    // Splits "a, b, c" into trimmed tokens. Fails on an empty token.
    template <typename Fn>
    inline bool ForEachToken(const std::string& list, Fn fn)
    {
        size_t begin = 0;
        while (true)
        {
            const size_t end = list.find(',', begin);
            const std::string token = Trim(list.substr(begin, end == std::string::npos ? end : end - begin));
            if (token.empty() || !fn(token)) return false;
            if (end == std::string::npos) return true;
            begin = end + 1;
        }
    }

    enum Biome { Temperate, SnowBiome, DesertBiome, NativeBiome };

    class Policy
    {
    public:
        enum Mode { Rotation, Variety };

        Policy() : enabled(false), allWorlds(false), mode(Rotation), intervalSeconds(900), fadeMs(7000) {}

        // flag: "0" or "1". worlds: "*" or a list of WorldTable indices.
        // mode: "rotation" (clear, rain, heavy rain; snow and sand in bound biomes)
        //       or "variety" (every native weather effect).
        // biomes: "world:zone:biome, ..." with biome = temperate, snow, desert or native.
        bool Configure(const std::string& flag, const std::string& worlds, const std::string& interval,
                       const std::string& fade, const std::string& modeName, const std::string& biomeList)
        {
            enabled = false;
            allWorlds = false;
            worldIndices.clear();
            biomes.clear();
            if (flag == "0") return true;
            if (flag != "1") return false;
            if (!ParseUnsigned(interval, 60, 86400, intervalSeconds) ||
                !ParseUnsigned(fade, 0, MaxFadeMs, fadeMs)) return false;
            if (modeName == "rotation") mode = Rotation;
            else if (modeName == "variety") mode = Variety;
            else return false;

            if (Trim(worlds).empty() || Trim(worlds) == "*") allWorlds = true;
            else if (!ForEachToken(worlds, [this](const std::string& token) {
                    uint32_t index;
                    return ParseUnsigned(token, 1, InvalidId - 1, index) &&
                        worldIndices.insert(index).second && worldIndices.size() <= 256; }))
                return false;

            if (!Trim(biomeList).empty() && !ForEachToken(biomeList, [this](const std::string& token) {
                    const size_t a = token.find(':');
                    const size_t b = a == std::string::npos ? std::string::npos : token.find(':', a + 1);
                    if (b == std::string::npos || token.find(':', b + 1) != std::string::npos) return false;
                    uint32_t world = 0, zone = 0;
                    if (!ParseUnsigned(Trim(token.substr(0, a)), 1, InvalidId - 1, world) ||
                        !ParseUnsigned(Trim(token.substr(a + 1, b - a - 1)), 1, InvalidId - 1, zone)) return false;
                    const std::string name = Trim(token.substr(b + 1));
                    Biome biome;
                    if (name == "temperate") biome = Temperate;
                    else if (name == "snow") biome = SnowBiome;
                    else if (name == "desert") biome = DesertBiome;
                    else if (name == "native") biome = NativeBiome;
                    else return false;
                    return biomes.insert(std::make_pair(Key(world, zone), biome)).second && biomes.size() <= 512; }))
                return false;

            enabled = true;
            return true;
        }

        bool Eligible(uint32_t worldIndex, bool dynamicWorld, bool normalRule) const
        {
            return enabled && !dynamicWorld && normalRule && (allWorlds || worldIndices.count(worldIndex) != 0);
        }

        // Changes once per interval; never 0.
        uint64_t Cycle(uint64_t utcSeconds) const { return utcSeconds / intervalSeconds + 1; }

        uint8_t Resolve(uint64_t cycle, uint32_t worldIndex, uint32_t zone) const
        {
            if (!enabled || cycle == 0) return static_cast<uint8_t>(Native);
            std::map<uint64_t, Biome>::const_iterator it = biomes.find(Key(worldIndex, zone));
            const Biome biome = it == biomes.end() ? Temperate : it->second;
            if (biome == NativeBiome) return static_cast<uint8_t>(Native);

            const uint64_t seed = Mix(cycle, worldIndex, zone);
            if (mode == Variety)
            {
                // 25% clear; otherwise one of the eleven native effects.
                static const uint8_t pool[] = { Rain, HeavyRain, Snow, HeavySnow, WindSnow, HeavySand,
                                                Sand, WindRain, LightWindSnow, Fog, Dust };
                return seed % 100 < 25 ? static_cast<uint8_t>(Clear) : pool[(seed / 100) % 11];
            }

            // 45% clear, 35% light, 20% heavy.
            const unsigned roll = static_cast<unsigned>(seed % 100);
            const int strength = roll < 45 ? 0 : roll < 80 ? 1 : 2;
            Weather weather = Clear;
            if (strength != 0 && biome == SnowBiome) weather = strength == 1 ? Snow : HeavySnow;
            else if (strength != 0 && biome == DesertBiome) weather = strength == 1 ? Sand : HeavySand;
            else if (strength != 0) weather = strength == 1 ? Rain : HeavyRain;
            return static_cast<uint8_t>(weather);
        }

        bool enabled;
        bool allWorlds;
        Mode mode;
        uint32_t intervalSeconds;
        uint32_t fadeMs;
        std::set<uint32_t> worldIndices;
        std::map<uint64_t, Biome> biomes;

    private:
        static uint64_t Key(uint32_t world, uint32_t zone) { return (static_cast<uint64_t>(world) << 32) | zone; }

        // splitmix64 over (cycle, world, zone): deterministic on every channel.
        static uint64_t Mix(uint64_t cycle, uint32_t world, uint32_t zone)
        {
            uint64_t seed = cycle ^ Key(world, zone);
            seed += UINT64_C(0x9e3779b97f4a7c15);
            seed = (seed ^ (seed >> 30)) * UINT64_C(0xbf58476d1ce4e5b9);
            seed = (seed ^ (seed >> 27)) * UINT64_C(0x94d049bb133111eb);
            return seed ^ (seed >> 31);
        }
    };

    // Server side, one per connection: sends only when something changed.
    class Delivery
    {
    public:
        Delivery() { Reset(); }
        void Reset() { sequence = 0; world = zone = InvalidId; weather = Native; }
        // Returns false when the client already shows this state.
        bool Prepare(uint32_t nextWorld, uint32_t nextZone, uint8_t nextWeather, bool force)
        {
            if (!force && sequence != 0 && world == nextWorld && zone == nextZone && weather == nextWeather) return false;
            ++sequence; world = nextWorld; zone = nextZone; weather = nextWeather;
            return true;
        }
        uint64_t sequence;
        uint32_t world, zone;
        uint8_t weather;
    };

    // Client side: last accepted state for the current world instance.
    class Inbox
    {
    public:
        Inbox() : revision(0) { Reset(); }
        // revision keeps counting across resets, so a renderer never mistakes a new state for one it saw.
        void Reset() { world = zone = InvalidId; sequence = 0; weather = Native; fadeMs = 0; ++revision; }
        // A packet for another world instance is never applied.
        void SetWorld(uint32_t next) { if (world != next) { Reset(); world = next; } }
        bool Receive(uint16_t version, uint32_t packetWorld, uint32_t packetZone, uint64_t nextSequence,
                     uint8_t nextWeather, uint16_t nextFade)
        {
            if (version != Version || world == InvalidId || packetWorld != world ||
                nextSequence == 0 || nextSequence <= sequence ||
                !ValidWeather(nextWeather) || nextFade > MaxFadeMs) return false;
            sequence = nextSequence; zone = packetZone; weather = nextWeather; fadeMs = nextFade;
            ++revision;
            return true;
        }
        bool HasOverride() const { return sequence != 0 && weather != Native; }

        uint32_t world, zone;
        uint64_t sequence;
        uint32_t revision; // bumps on every reset and accepted packet; the renderer polls it
        uint8_t weather;
        uint16_t fadeMs;
    };

    // One instance shared by the client and its statically linked libraries.
    inline Inbox& ClientInbox() { static Inbox inbox; return inbox; }
}
