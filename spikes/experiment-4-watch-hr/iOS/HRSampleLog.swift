import Foundation

/// Appends one JSON object per line so a 10-minute ride can be summarized later.
final class HRSampleLog {
    private(set) var fileURL: URL?
    private let encoder: JSONEncoder = {
        let encoder = JSONEncoder()
        encoder.dateEncodingStrategy = .iso8601
        encoder.outputFormatting = [.sortedKeys]
        return encoder
    }()

    private let iso8601 = ISO8601DateFormatter()

    func startNewRide() throws -> URL {
        let directory = try Self.logsDirectory()
        let stamp = iso8601.string(from: Date()).replacingOccurrences(of: ":", with: "")
        let url = directory.appendingPathComponent("hr-log-\(stamp).jsonl")
        FileManager.default.createFile(atPath: url.path, contents: nil)
        fileURL = url
        try append(LogRecord(kind: "rideStarted", receivedAt: Date()))
        return url
    }

    func append(_ record: LogRecord) throws {
        guard let fileURL else { return }
        var line = try encoder.encode(record)
        line.append(contentsOf: [0x0A])
        let handle = try FileHandle(forWritingTo: fileURL)
        defer { try? handle.close() }
        try handle.seekToEnd()
        try handle.write(contentsOf: line)
    }

    static func logsDirectory() throws -> URL {
        let documents = FileManager.default.urls(for: .documentDirectory, in: .userDomainMask)[0]
        let directory = documents.appendingPathComponent("Experiment4Logs", isDirectory: true)
        try FileManager.default.createDirectory(at: directory, withIntermediateDirectories: true)
        return directory
    }
}

struct LogRecord: Codable {
    var kind: String
    var receivedAt: Date
    var sampleStart: Date?
    var sampleEnd: Date?
    var heartRateBPM: Double?
    var watchSentAt: Date?
    var receiveLatencyMs: Double?
    var sampleAgeMs: Double?
    var averageHeartRateBPM: Double?
    var maxHeartRateBPM: Double?
    var minHeartRateBPM: Double?
    var activeEnergyKilocalories: Double?
    var elapsedSeconds: Double?
    var sessionState: String?
    var eventName: String?
    var detail: String?
    var batchIndex: Int?
    var batchCount: Int?
}
