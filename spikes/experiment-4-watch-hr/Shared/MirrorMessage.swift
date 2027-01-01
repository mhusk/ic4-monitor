import Foundation

/// Payload sent over `HKWorkoutSession.sendToRemoteWorkoutSession`.
/// `HKLiveWorkoutBuilder` is watchOS-only through iOS 25, so the Watch
/// forwards HR samples and builder statistics to the phone this way.
enum MirrorMessage: Codable, Equatable {
    case heartRate(HeartRateSample)
    case statistics(BuilderStatistics)
    case event(SessionEvent)

    struct HeartRateSample: Codable, Equatable {
        var bpm: Double
        var sampleStart: Date
        var sampleEnd: Date
        var watchSentAt: Date
        var sessionState: String
    }

    struct BuilderStatistics: Codable, Equatable {
        var averageHeartRateBPM: Double?
        var maxHeartRateBPM: Double?
        var minHeartRateBPM: Double?
        var activeEnergyKilocalories: Double?
        var elapsedSeconds: TimeInterval?
        var watchSentAt: Date
        var sessionState: String
    }

    struct SessionEvent: Codable, Equatable {
        var name: String
        var detail: String?
        var watchSentAt: Date
        var sessionState: String
    }
}

enum MirrorCodec {
    static let encoder: JSONEncoder = {
        let encoder = JSONEncoder()
        encoder.dateEncodingStrategy = .iso8601
        encoder.outputFormatting = [.sortedKeys]
        return encoder
    }()

    static let decoder: JSONDecoder = {
        let decoder = JSONDecoder()
        decoder.dateDecodingStrategy = .iso8601
        return decoder
    }()

    static func encode(_ message: MirrorMessage) throws -> Data {
        try encoder.encode(message)
    }

    static func decode(_ data: Data) throws -> MirrorMessage {
        try decoder.decode(MirrorMessage.self, from: data)
    }
}

enum WorkoutSessionStateName {
    static func string(from rawValue: Int) -> String {
        switch rawValue {
        case 1: return "notStarted"
        case 2: return "running"
        case 3: return "ended"
        case 4: return "paused"
        case 5: return "prepared"
        case 6: return "stopped"
        default: return "unknown(\(rawValue))"
        }
    }
}
