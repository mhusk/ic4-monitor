#!/usr/bin/env python3
"""Generate the Experiment 4 Xcode project. Safe to re-run."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJ = ROOT / "spikes" / "experiment-4-watch-hr" / "IC4MonitorSpike.xcodeproj"
PROJ.mkdir(parents=True, exist_ok=True)
(PROJ / "xcshareddata" / "xcschemes").mkdir(parents=True, exist_ok=True)

PBXPROJ = r"""// !$*UTF8*$!
{
	archiveVersion = 1;
	classes = {
	};
	objectVersion = 56;
	objects = {

/* Begin PBXBuildFile section */
		A10000000000000000001001 /* PhoneApp.swift in Sources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002001 /* PhoneApp.swift */; };
		A10000000000000000001002 /* PhoneContentView.swift in Sources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002002 /* PhoneContentView.swift */; };
		A10000000000000000001003 /* PhoneSessionController.swift in Sources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002003 /* PhoneSessionController.swift */; };
		A10000000000000000001004 /* HRSampleLog.swift in Sources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002004 /* HRSampleLog.swift */; };
		A10000000000000000001005 /* MirrorMessage.swift in Sources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002011 /* MirrorMessage.swift */; };
		A10000000000000000001006 /* HealthKitTypes.swift in Sources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002012 /* HealthKitTypes.swift */; };
		A10000000000000000001007 /* Assets.xcassets in Resources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002005 /* Assets.xcassets */; };
		A10000000000000000001008 /* WatchApp.swift in Sources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002021 /* WatchApp.swift */; };
		A10000000000000000001009 /* WatchWorkoutView.swift in Sources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002022 /* WatchWorkoutView.swift */; };
		A1000000000000000000100A /* WatchWorkoutManager.swift in Sources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002023 /* WatchWorkoutManager.swift */; };
		A1000000000000000000100B /* MirrorMessage.swift in Sources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002011 /* MirrorMessage.swift */; };
		A1000000000000000000100C /* HealthKitTypes.swift in Sources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002012 /* HealthKitTypes.swift */; };
		A1000000000000000000100D /* Assets.xcassets in Resources */ = {isa = PBXBuildFile; fileRef = A10000000000000000002024 /* Assets.xcassets */; };
		A1000000000000000000100E /* IC4MonitorSpike Watch App.app in Embed Watch Content */ = {isa = PBXBuildFile; fileRef = A10000000000000000002032 /* IC4MonitorSpike Watch App.app */; settings = {ATTRIBUTES = (RemoveHeadersOnCopy, ); }; };
/* End PBXBuildFile section */

/* Begin PBXContainerItemProxy section */
		A10000000000000000003001 /* PBXContainerItemProxy */ = {
			isa = PBXContainerItemProxy;
			containerPortal = A10000000000000000000001 /* Project object */;
			proxyType = 1;
			remoteGlobalIDString = A10000000000000000000003;
			remoteInfo = "IC4MonitorSpike Watch App";
		};
/* End PBXContainerItemProxy section */

/* Begin PBXCopyFilesBuildPhase section */
		A10000000000000000004001 /* Embed Watch Content */ = {
			isa = PBXCopyFilesBuildPhase;
			buildActionMask = 2147483647;
			dstPath = "$(CONTENTS_FOLDER_PATH)/Watch";
			dstSubfolderSpec = 16;
			files = (
				A1000000000000000000100E /* IC4MonitorSpike Watch App.app in Embed Watch Content */,
			);
			name = "Embed Watch Content";
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXCopyFilesBuildPhase section */

/* Begin PBXFileReference section */
		A10000000000000000002001 /* PhoneApp.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = PhoneApp.swift; sourceTree = "<group>"; };
		A10000000000000000002002 /* PhoneContentView.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = PhoneContentView.swift; sourceTree = "<group>"; };
		A10000000000000000002003 /* PhoneSessionController.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = PhoneSessionController.swift; sourceTree = "<group>"; };
		A10000000000000000002004 /* HRSampleLog.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = HRSampleLog.swift; sourceTree = "<group>"; };
		A10000000000000000002005 /* Assets.xcassets */ = {isa = PBXFileReference; lastKnownFileType = folder.assetcatalog; path = Assets.xcassets; sourceTree = "<group>"; };
		A10000000000000000002006 /* Info.plist */ = {isa = PBXFileReference; lastKnownFileType = text.plist.xml; path = Info.plist; sourceTree = "<group>"; };
		A10000000000000000002007 /* IC4MonitorSpike.entitlements */ = {isa = PBXFileReference; lastKnownFileType = text.plist.entitlements; path = IC4MonitorSpike.entitlements; sourceTree = "<group>"; };
		A10000000000000000002011 /* MirrorMessage.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = MirrorMessage.swift; sourceTree = "<group>"; };
		A10000000000000000002012 /* HealthKitTypes.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = HealthKitTypes.swift; sourceTree = "<group>"; };
		A10000000000000000002021 /* WatchApp.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = WatchApp.swift; sourceTree = "<group>"; };
		A10000000000000000002022 /* WatchWorkoutView.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = WatchWorkoutView.swift; sourceTree = "<group>"; };
		A10000000000000000002023 /* WatchWorkoutManager.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = WatchWorkoutManager.swift; sourceTree = "<group>"; };
		A10000000000000000002024 /* Assets.xcassets */ = {isa = PBXFileReference; lastKnownFileType = folder.assetcatalog; path = Assets.xcassets; sourceTree = "<group>"; };
		A10000000000000000002025 /* Info.plist */ = {isa = PBXFileReference; lastKnownFileType = text.plist.xml; path = Info.plist; sourceTree = "<group>"; };
		A10000000000000000002026 /* IC4MonitorSpikeWatch.entitlements */ = {isa = PBXFileReference; lastKnownFileType = text.plist.entitlements; path = IC4MonitorSpikeWatch.entitlements; sourceTree = "<group>"; };
		A10000000000000000002031 /* IC4MonitorSpike.app */ = {isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = IC4MonitorSpike.app; sourceTree = BUILT_PRODUCTS_DIR; };
		A10000000000000000002032 /* IC4MonitorSpike Watch App.app */ = {isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = "IC4MonitorSpike Watch App.app"; sourceTree = BUILT_PRODUCTS_DIR; };
/* End PBXFileReference section */

/* Begin PBXFrameworksBuildPhase section */
		A10000000000000000005001 /* Frameworks */ = {
			isa = PBXFrameworksBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		A10000000000000000005002 /* Frameworks */ = {
			isa = PBXFrameworksBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXFrameworksBuildPhase section */

/* Begin PBXGroup section */
		A10000000000000000000010 /* Root */ = {
			isa = PBXGroup;
			children = (
				A10000000000000000000011 /* iOS */,
				A10000000000000000000012 /* Watch */,
				A10000000000000000000013 /* Shared */,
				A10000000000000000000014 /* Products */,
			);
			sourceTree = "<group>";
		};
		A10000000000000000000011 /* iOS */ = {
			isa = PBXGroup;
			children = (
				A10000000000000000002001 /* PhoneApp.swift */,
				A10000000000000000002002 /* PhoneContentView.swift */,
				A10000000000000000002003 /* PhoneSessionController.swift */,
				A10000000000000000002004 /* HRSampleLog.swift */,
				A10000000000000000002005 /* Assets.xcassets */,
				A10000000000000000002006 /* Info.plist */,
				A10000000000000000002007 /* IC4MonitorSpike.entitlements */,
			);
			path = iOS;
			sourceTree = "<group>";
		};
		A10000000000000000000012 /* Watch */ = {
			isa = PBXGroup;
			children = (
				A10000000000000000002021 /* WatchApp.swift */,
				A10000000000000000002022 /* WatchWorkoutView.swift */,
				A10000000000000000002023 /* WatchWorkoutManager.swift */,
				A10000000000000000002024 /* Assets.xcassets */,
				A10000000000000000002025 /* Info.plist */,
				A10000000000000000002026 /* IC4MonitorSpikeWatch.entitlements */,
			);
			path = Watch;
			sourceTree = "<group>";
		};
		A10000000000000000000013 /* Shared */ = {
			isa = PBXGroup;
			children = (
				A10000000000000000002011 /* MirrorMessage.swift */,
				A10000000000000000002012 /* HealthKitTypes.swift */,
			);
			path = Shared;
			sourceTree = "<group>";
		};
		A10000000000000000000014 /* Products */ = {
			isa = PBXGroup;
			children = (
				A10000000000000000002031 /* IC4MonitorSpike.app */,
				A10000000000000000002032 /* IC4MonitorSpike Watch App.app */,
			);
			name = Products;
			sourceTree = "<group>";
		};
/* End PBXGroup section */

/* Begin PBXNativeTarget section */
		A10000000000000000000002 /* IC4MonitorSpike */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = A10000000000000000007001 /* Build configuration list for PBXNativeTarget "IC4MonitorSpike" */;
			buildPhases = (
				A10000000000000000006001 /* Sources */,
				A10000000000000000005001 /* Frameworks */,
				A10000000000000000006003 /* Resources */,
				A10000000000000000004001 /* Embed Watch Content */,
			);
			buildRules = (
			);
			dependencies = (
				A10000000000000000008001 /* PBXTargetDependency */,
			);
			name = IC4MonitorSpike;
			productName = IC4MonitorSpike;
			productReference = A10000000000000000002031 /* IC4MonitorSpike.app */;
			productType = "com.apple.product-type.application";
		};
		A10000000000000000000003 /* IC4MonitorSpike Watch App */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = A10000000000000000007002 /* Build configuration list for PBXNativeTarget "IC4MonitorSpike Watch App" */;
			buildPhases = (
				A10000000000000000006002 /* Sources */,
				A10000000000000000005002 /* Frameworks */,
				A10000000000000000006004 /* Resources */,
			);
			buildRules = (
			);
			dependencies = (
			);
			name = "IC4MonitorSpike Watch App";
			productName = "IC4MonitorSpike Watch App";
			productReference = A10000000000000000002032 /* IC4MonitorSpike Watch App.app */;
			productType = "com.apple.product-type.application";
		};
/* End PBXNativeTarget section */

/* Begin PBXProject section */
		A10000000000000000000001 /* Project object */ = {
			isa = PBXProject;
			attributes = {
				BuildIndependentTargetsInParallel = 1;
				LastSwiftUpdateCheck = 1500;
				LastUpgradeCheck = 1500;
				TargetAttributes = {
					A10000000000000000000002 = {
						CreatedOnToolsVersion = 15.0;
						SystemCapabilities = {
							com.apple.HealthKit = {
								enabled = 1;
							};
						};
					};
					A10000000000000000000003 = {
						CreatedOnToolsVersion = 15.0;
						SystemCapabilities = {
							com.apple.HealthKit = {
								enabled = 1;
							};
						};
					};
				};
			};
			buildConfigurationList = A10000000000000000007000 /* Build configuration list for PBXProject "IC4MonitorSpike" */;
			compatibilityVersion = "Xcode 14.0";
			developmentRegion = en;
			hasScannedForEncodings = 0;
			knownRegions = (
				en,
				Base,
			);
			mainGroup = A10000000000000000000010 /* Root */;
			productRefGroup = A10000000000000000000014 /* Products */;
			projectDirPath = "";
			projectRoot = "";
			targets = (
				A10000000000000000000002 /* IC4MonitorSpike */,
				A10000000000000000000003 /* IC4MonitorSpike Watch App */,
			);
		};
/* End PBXProject section */

/* Begin PBXResourcesBuildPhase section */
		A10000000000000000006003 /* Resources */ = {
			isa = PBXResourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
				A10000000000000000001007 /* Assets.xcassets in Resources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		A10000000000000000006004 /* Resources */ = {
			isa = PBXResourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
				A1000000000000000000100D /* Assets.xcassets in Resources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXResourcesBuildPhase section */

/* Begin PBXSourcesBuildPhase section */
		A10000000000000000006001 /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
				A10000000000000000001001 /* PhoneApp.swift in Sources */,
				A10000000000000000001002 /* PhoneContentView.swift in Sources */,
				A10000000000000000001003 /* PhoneSessionController.swift in Sources */,
				A10000000000000000001004 /* HRSampleLog.swift in Sources */,
				A10000000000000000001005 /* MirrorMessage.swift in Sources */,
				A10000000000000000001006 /* HealthKitTypes.swift in Sources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
		A10000000000000000006002 /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
				A10000000000000000001008 /* WatchApp.swift in Sources */,
				A10000000000000000001009 /* WatchWorkoutView.swift in Sources */,
				A1000000000000000000100A /* WatchWorkoutManager.swift in Sources */,
				A1000000000000000000100B /* MirrorMessage.swift in Sources */,
				A1000000000000000000100C /* HealthKitTypes.swift in Sources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* End PBXSourcesBuildPhase section */

/* Begin PBXTargetDependency section */
		A10000000000000000008001 /* PBXTargetDependency */ = {
			isa = PBXTargetDependency;
			target = A10000000000000000000003 /* IC4MonitorSpike Watch App */;
			targetProxy = A10000000000000000003001 /* PBXContainerItemProxy */;
		};
/* End PBXTargetDependency section */

/* Begin XCBuildConfiguration section */
		A10000000000000000009001 /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ALWAYS_SEARCH_USER_PATHS = NO;
				CLANG_ENABLE_MODULES = YES;
				CLANG_ENABLE_OBJC_ARC = YES;
				COPY_PHASE_STRIP = NO;
				DEBUG_INFORMATION_FORMAT = dwarf;
				ENABLE_TESTABILITY = YES;
				GCC_DYNAMIC_NO_PIC = NO;
				GCC_OPTIMIZATION_LEVEL = 0;
				ONLY_ACTIVE_ARCH = YES;
				SDKROOT = iphoneos;
				SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG;
				SWIFT_OPTIMIZATION_LEVEL = "-Onone";
				SWIFT_VERSION = 5.0;
			};
			name = Debug;
		};
		A10000000000000000009002 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ALWAYS_SEARCH_USER_PATHS = NO;
				CLANG_ENABLE_MODULES = YES;
				CLANG_ENABLE_OBJC_ARC = YES;
				COPY_PHASE_STRIP = NO;
				DEBUG_INFORMATION_FORMAT = "dwarf-with-dsym";
				SDKROOT = iphoneos;
				SWIFT_COMPILATION_MODE = wholemodule;
				SWIFT_VERSION = 5.0;
				VALIDATE_PRODUCT = YES;
			};
			name = Release;
		};
		A10000000000000000009003 /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon;
				ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor;
				CODE_SIGN_ENTITLEMENTS = iOS/IC4MonitorSpike.entitlements;
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				DEVELOPMENT_TEAM = "";
				ENABLE_PREVIEWS = YES;
				GENERATE_INFOPLIST_FILE = NO;
				INFOPLIST_FILE = iOS/Info.plist;
				INFOPLIST_KEY_CFBundleDisplayName = "IC4 HR Spike";
				IPHONEOS_DEPLOYMENT_TARGET = 17.0;
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/Frameworks",
				);
				MARKETING_VERSION = 0.1.0;
				PRODUCT_BUNDLE_IDENTIFIER = com.mhusk.ic4monitor.spike;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SDKROOT = iphoneos;
				SUPPORTED_PLATFORMS = "iphoneos iphonesimulator";
				SUPPORTS_MACCATALYST = NO;
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = 1;
			};
			name = Debug;
		};
		A10000000000000000009004 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon;
				ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor;
				CODE_SIGN_ENTITLEMENTS = iOS/IC4MonitorSpike.entitlements;
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				DEVELOPMENT_TEAM = "";
				ENABLE_PREVIEWS = YES;
				GENERATE_INFOPLIST_FILE = NO;
				INFOPLIST_FILE = iOS/Info.plist;
				INFOPLIST_KEY_CFBundleDisplayName = "IC4 HR Spike";
				IPHONEOS_DEPLOYMENT_TARGET = 17.0;
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/Frameworks",
				);
				MARKETING_VERSION = 0.1.0;
				PRODUCT_BUNDLE_IDENTIFIER = com.mhusk.ic4monitor.spike;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SDKROOT = iphoneos;
				SUPPORTED_PLATFORMS = "iphoneos iphonesimulator";
				SUPPORTS_MACCATALYST = NO;
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = 1;
			};
			name = Release;
		};
		A10000000000000000009005 /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon;
				ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor;
				CODE_SIGN_ENTITLEMENTS = Watch/IC4MonitorSpikeWatch.entitlements;
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				DEVELOPMENT_TEAM = "";
				ENABLE_PREVIEWS = YES;
				GENERATE_INFOPLIST_FILE = NO;
				INFOPLIST_FILE = Watch/Info.plist;
				INFOPLIST_KEY_CFBundleDisplayName = "IC4 HR Spike";
				INFOPLIST_KEY_WKCompanionAppBundleIdentifier = com.mhusk.ic4monitor.spike;
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/Frameworks",
				);
				MARKETING_VERSION = 0.1.0;
				PRODUCT_BUNDLE_IDENTIFIER = com.mhusk.ic4monitor.spike.watchkitapp;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SDKROOT = watchos;
				SKIP_INSTALL = YES;
				SUPPORTED_PLATFORMS = "watchos watchsimulator";
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = 4;
				WATCHOS_DEPLOYMENT_TARGET = 10.0;
			};
			name = Debug;
		};
		A10000000000000000009006 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon;
				ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor;
				CODE_SIGN_ENTITLEMENTS = Watch/IC4MonitorSpikeWatch.entitlements;
				CODE_SIGN_STYLE = Automatic;
				CURRENT_PROJECT_VERSION = 1;
				DEVELOPMENT_TEAM = "";
				ENABLE_PREVIEWS = YES;
				GENERATE_INFOPLIST_FILE = NO;
				INFOPLIST_FILE = Watch/Info.plist;
				INFOPLIST_KEY_CFBundleDisplayName = "IC4 HR Spike";
				INFOPLIST_KEY_WKCompanionAppBundleIdentifier = com.mhusk.ic4monitor.spike;
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/Frameworks",
				);
				MARKETING_VERSION = 0.1.0;
				PRODUCT_BUNDLE_IDENTIFIER = com.mhusk.ic4monitor.spike.watchkitapp;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SDKROOT = watchos;
				SKIP_INSTALL = YES;
				SUPPORTED_PLATFORMS = "watchos watchsimulator";
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = 4;
				WATCHOS_DEPLOYMENT_TARGET = 10.0;
			};
			name = Release;
		};
/* End XCBuildConfiguration section */

/* Begin XCConfigurationList section */
		A10000000000000000007000 /* Build configuration list for PBXProject "IC4MonitorSpike" */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				A10000000000000000009001 /* Debug */,
				A10000000000000000009002 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		A10000000000000000007001 /* Build configuration list for PBXNativeTarget "IC4MonitorSpike" */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				A10000000000000000009003 /* Debug */,
				A10000000000000000009004 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
		A10000000000000000007002 /* Build configuration list for PBXNativeTarget "IC4MonitorSpike Watch App" */ = {
			isa = XCConfigurationList;
			buildConfigurations = (
				A10000000000000000009005 /* Debug */,
				A10000000000000000009006 /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		};
/* End XCConfigurationList section */
	};
	rootObject = A10000000000000000000001 /* Project object */;
}
"""

SCHEME_IOS = """<?xml version="1.0" encoding="UTF-8"?>
<Scheme
   LastUpgradeVersion = "1500"
   version = "1.7">
   <BuildAction
      parallelizeBuildables = "YES"
      buildImplicitDependencies = "YES">
      <BuildActionEntries>
         <BuildActionEntry
            buildForTesting = "YES"
            buildForRunning = "YES"
            buildForProfiling = "YES"
            buildForArchiving = "YES"
            buildForAnalyzing = "YES">
            <BuildableReference
               BuildableIdentifier = "primary"
               BlueprintIdentifier = "A10000000000000000000002"
               BuildableName = "IC4MonitorSpike.app"
               BlueprintName = "IC4MonitorSpike"
               ReferencedContainer = "container:IC4MonitorSpike.xcodeproj">
            </BuildableReference>
         </BuildActionEntry>
      </BuildActionEntries>
   </BuildAction>
   <LaunchAction
      buildConfiguration = "Debug"
      selectedDebuggerIdentifier = "Xcode.DebuggerFoundation.Debugger.LLDB"
      selectedLauncherIdentifier = "Xcode.DebuggerFoundation.Launcher.LLDB"
      launchStyle = "0"
      useCustomWorkingDirectory = "NO"
      ignoresPersistentStateOnLaunch = "NO"
      debugDocumentVersioning = "YES"
      debugServiceExtension = "internal"
      allowLocationSimulation = "YES">
      <BuildableProductRunnable
         runnableDebuggingMode = "0">
         <BuildableReference
            BuildableIdentifier = "primary"
            BlueprintIdentifier = "A10000000000000000000002"
            BuildableName = "IC4MonitorSpike.app"
            BlueprintName = "IC4MonitorSpike"
            ReferencedContainer = "container:IC4MonitorSpike.xcodeproj">
         </BuildableReference>
      </BuildableProductRunnable>
   </LaunchAction>
</Scheme>
"""

SCHEME_WATCH = """<?xml version="1.0" encoding="UTF-8"?>
<Scheme
   LastUpgradeVersion = "1500"
   version = "1.7">
   <BuildAction
      parallelizeBuildables = "YES"
      buildImplicitDependencies = "YES">
      <BuildActionEntries>
         <BuildActionEntry
            buildForTesting = "YES"
            buildForRunning = "YES"
            buildForProfiling = "YES"
            buildForArchiving = "YES"
            buildForAnalyzing = "YES">
            <BuildableReference
               BuildableIdentifier = "primary"
               BlueprintIdentifier = "A10000000000000000000003"
               BuildableName = "IC4MonitorSpike Watch App.app"
               BlueprintName = "IC4MonitorSpike Watch App"
               ReferencedContainer = "container:IC4MonitorSpike.xcodeproj">
            </BuildableReference>
         </BuildActionEntry>
      </BuildActionEntries>
   </BuildAction>
   <LaunchAction
      buildConfiguration = "Debug"
      selectedDebuggerIdentifier = "Xcode.DebuggerFoundation.Debugger.LLDB"
      selectedLauncherIdentifier = "Xcode.DebuggerFoundation.Launcher.LLDB"
      launchStyle = "0"
      useCustomWorkingDirectory = "NO"
      ignoresPersistentStateOnLaunch = "NO"
      debugDocumentVersioning = "YES"
      debugServiceExtension = "internal"
      allowLocationSimulation = "YES">
      <BuildableProductRunnable
         runnableDebuggingMode = "0">
         <BuildableReference
            BuildableIdentifier = "primary"
            BlueprintIdentifier = "A10000000000000000000003"
            BuildableName = "IC4MonitorSpike Watch App.app"
            BlueprintName = "IC4MonitorSpike Watch App"
            ReferencedContainer = "container:IC4MonitorSpike.xcodeproj">
         </BuildableReference>
      </BuildableProductRunnable>
   </LaunchAction>
</Scheme>
"""

(PROJ / "project.pbxproj").write_text(PBXPROJ)
(PROJ / "xcshareddata" / "xcschemes" / "IC4MonitorSpike.xcscheme").write_text(SCHEME_IOS)
(PROJ / "xcshareddata" / "xcschemes" / "IC4MonitorSpike Watch App.xcscheme").write_text(SCHEME_WATCH)
print(f"Wrote {PROJ}")
