import Foundation
import HealthKit

enum HealthKitTypes {
    static let heartRate = HKQuantityType(.heartRate)
    static let activeEnergy = HKQuantityType(.activeEnergyBurned)
    static let workout = HKObjectType.workoutType()

    static let heartRateUnit = HKUnit.count().unitDivided(by: .minute())
    static let energyUnit = HKUnit.kilocalorie()

    /// Watch writes the indoor-cycling workout plus HR and energy samples.
    static var watchShare: Set<HKSampleType> {
        [workout, heartRate, activeEnergy]
    }

    static var watchRead: Set<HKObjectType> {
        [heartRate, activeEnergy, workout]
    }

    /// Phone reads mirrored metrics; it does not save the workout in this spike.
    static var phoneRead: Set<HKObjectType> {
        [heartRate, activeEnergy, workout]
    }

    static func indoorCyclingConfiguration() -> HKWorkoutConfiguration {
        let configuration = HKWorkoutConfiguration()
        configuration.activityType = .cycling
        configuration.locationType = .indoor
        return configuration
    }
}
