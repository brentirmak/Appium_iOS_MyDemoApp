#!/bin/bash

# ─────────────────────────────────────────────────────────────
# iOS Simulator + Appium Inspector — One-Click Setup Script
#
# Project: My Demo App
#
# Jenkins usage:
#   ./Setup_MyDemoApp_Appium_ios.sh --jenkins
#
# Jenkins mode:
#   - Builds the application for the selected simulator
#   - Boots and waits for the simulator
#   - Installs and launches the application
#   - Determines and verifies the bundle ID
#   - Verifies Appium and the XCUITest driver
#   - Does NOT start Appium (Jenkins manages the server)
#
# Normal/manual usage:
#   ./Setup_MyDemoApp_Appium_ios.sh
#
# Normal mode performs the same setup and then starts Appium
# in the foreground.
#
# Optional environment overrides:
#   DEVICE_UDID=<simulator-udid>
#   DEVICE_NAME="iPhone 17 Pro"
#   IOS_VERSION=26.5
#   APPIUM_HEADLESS=true
# ─────────────────────────────────────────────────────────────

set -Eeuo pipefail

# ─────────────────────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────────────────────

PROJECT_DIR="${PROJECT_DIR:-$HOME/Desktop/my-demo-app-ios-main}"

WORKSPACE="My Demo App.xcworkspace"
PROJECT_FILE="My Demo App.xcodeproj"
SCHEME="My Demo App"

# Default to the exact iPhone 17 Pro simulator previously verified
# with Appium on iOS 26.5. Override DEVICE_UDID if this changes.
DEVICE_NAME="${DEVICE_NAME:-iPhone 17 Pro}"
DEVICE_UDID="${DEVICE_UDID:-89681D14-673F-445A-80AA-351832829080}"
IOS_VERSION="${IOS_VERSION:-26.5}"

DERIVED_DATA="${DERIVED_DATA:-build}"
APP_PATH="$PROJECT_DIR/$DERIVED_DATA/Build/Products/Debug-iphonesimulator/My Demo App.app"
BUILD_LOG="$PROJECT_DIR/xcodebuild.log"

# The updated Xcode installation currently has no discoverable
# Simulator.app GUI. Headless is therefore the safe default.
APPIUM_HEADLESS="${APPIUM_HEADLESS:-true}"

JENKINS_MODE=false
if [[ "${1:-}" == "--jenkins" ]]; then
    JENKINS_MODE=true
elif [[ $# -gt 0 ]]; then
    echo "Usage: $0 [--jenkins]"
    exit 2
fi

# ─────────────────────────────────────────────────────────────
# Colours and logging
# ─────────────────────────────────────────────────────────────

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

log() {
    printf "${GREEN}✔ %s${NC}\n" "$1"
}

warn() {
    printf "${YELLOW}⚠ %s${NC}\n" "$1"
}

fail() {
    printf "${RED}✖ %s${NC}\n" "$1" >&2
    exit 1
}

# ─────────────────────────────────────────────────────────────
# Header and prerequisites
# ─────────────────────────────────────────────────────────────

echo
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  iOS Simulator + Appium Inspector — Setup"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo

if [[ "$JENKINS_MODE" == true ]]; then
    echo "Running in Jenkins mode."
    echo "Jenkins will manage the Appium server."
    echo
fi

echo "▶ Checking required tools..."

for tool in xcodebuild xcrun; do
    command -v "$tool" >/dev/null 2>&1 || fail "Required command not found: $tool"
done

if ! xcodebuild -version >/dev/null 2>&1; then
    fail "Xcode command-line tools are not configured correctly. Check xcode-select -p."
fi

log "Xcode command-line tools are available"

# Validate APPIUM_HEADLESS.
# macOS ships with Bash 3.2 by default, which does not support
# Bash 4's ${variable,,} lowercase expansion. Use tr for compatibility.
APPIUM_HEADLESS="$(printf '%s' "$APPIUM_HEADLESS" | tr '[:upper:]' '[:lower:]')"

case "$APPIUM_HEADLESS" in
    true|false)
        ;;
    *)
        fail "APPIUM_HEADLESS must be either true or false."
        ;;
esac

# ─────────────────────────────────────────────────────────────
# Step 1: Navigate to project
# ─────────────────────────────────────────────────────────────

echo
echo "▶ Step 1: Checking project directory..."

if [[ ! -d "$PROJECT_DIR" ]]; then
    fail "Project folder not found at: $PROJECT_DIR"
fi

cd "$PROJECT_DIR"
log "Found project at $PROJECT_DIR"

# ─────────────────────────────────────────────────────────────
# Step 2: Install pods if Podfile exists
# ─────────────────────────────────────────────────────────────

echo
echo "▶ Step 2: Checking for Podfile..."

if [[ -f "Podfile" ]]; then
    warn "Podfile found — running pod install..."

    command -v pod >/dev/null 2>&1 ||
        fail "CocoaPods is required but not installed. Install it before continuing."

    pod install
    log "Pods installed"
else
    log "No Podfile found — skipping pod install"
fi

# ─────────────────────────────────────────────────────────────
# Step 3: Build for the selected simulator
# ─────────────────────────────────────────────────────────────

echo
echo "▶ Step 3: Building app for simulator..."
echo "Simulator: $DEVICE_NAME"
echo "Simulator UDID: $DEVICE_UDID"
echo "iOS version expected: $IOS_VERSION"

rm -f "$BUILD_LOG"

if [[ -d "$WORKSPACE" ]]; then
    echo "Using workspace: $WORKSPACE"

    if xcodebuild \
        -workspace "$WORKSPACE" \
        -scheme "$SCHEME" \
        -destination "platform=iOS Simulator,id=$DEVICE_UDID" \
        -configuration Debug \
        -derivedDataPath "$DERIVED_DATA" \
        CODE_SIGNING_ALLOWED=NO \
        >"$BUILD_LOG" 2>&1; then
        log "Build succeeded"
    else
        echo
        echo "Last 100 lines of xcodebuild output:"
        echo "────────────────────────────────────────────"
        tail -n 100 "$BUILD_LOG" || true
        echo "────────────────────────────────────────────"
        fail "Build failed. Full build log: $BUILD_LOG"
    fi
elif [[ -d "$PROJECT_FILE" ]]; then
    warn ".xcworkspace not found — falling back to .xcodeproj"

    if xcodebuild \
        -project "$PROJECT_FILE" \
        -scheme "$SCHEME" \
        -destination "platform=iOS Simulator,id=$DEVICE_UDID" \
        -configuration Debug \
        -derivedDataPath "$DERIVED_DATA" \
        CODE_SIGNING_ALLOWED=NO \
        >"$BUILD_LOG" 2>&1; then
        log "Build succeeded"
    else
        echo
        echo "Last 100 lines of xcodebuild output:"
        echo "────────────────────────────────────────────"
        tail -n 100 "$BUILD_LOG" || true
        echo "────────────────────────────────────────────"
        fail "Build failed. Full build log: $BUILD_LOG"
    fi
else
    fail "No .xcworkspace or .xcodeproj found in $PROJECT_DIR"
fi

# ─────────────────────────────────────────────────────────────
# Step 4: Validate and boot the exact simulator
# ─────────────────────────────────────────────────────────────

echo
echo "▶ Step 4: Validating and booting simulator..."

DEVICE_LINE="$(
    xcrun simctl list devices available |
    grep -F "$DEVICE_UDID" || true
)"

if [[ -z "$DEVICE_LINE" ]]; then
    fail "Simulator UDID is not available: $DEVICE_UDID. Check the installed simulator runtimes and DEVICE_UDID."
fi

if [[ "$DEVICE_LINE" != *"$DEVICE_NAME"* ]]; then
    fail "Simulator UDID $DEVICE_UDID exists, but it does not match expected device name '$DEVICE_NAME'. Found: $DEVICE_LINE"
fi

echo "Simulator: $DEVICE_NAME"
echo "UDID:      $DEVICE_UDID"
echo "State:     $DEVICE_LINE"
echo

if [[ "$DEVICE_LINE" == *"(Booted)"* ]]; then
    log "Simulator is already booted"
else
    echo "Booting simulator..."

    if ! xcrun simctl boot "$DEVICE_UDID"; then
        # A concurrent boot can make simctl boot return non-zero.
        # Continue only if the simulator is now actually booted.
        CURRENT_LINE="$(
            xcrun simctl list devices |
            grep -F "$DEVICE_UDID" || true
        )"
        if [[ "$CURRENT_LINE" != *"(Booted)"* ]]; then
            fail "Could not boot simulator $DEVICE_UDID. Current state: ${CURRENT_LINE:-unknown}"
        fi
    fi
fi

echo "Waiting for simulator boot to complete..."
xcrun simctl bootstatus "$DEVICE_UDID" -b
log "Simulator is ready"

# ─────────────────────────────────────────────────────────────
# Step 5: Install app
# ─────────────────────────────────────────────────────────────

echo
echo "▶ Step 5: Installing app on simulator..."

if [[ ! -d "$APP_PATH" ]]; then
    echo "Expected app path:"
    echo "$APP_PATH"
    echo
    echo "Available .app bundles under the derived-data directory:"
    find "$PROJECT_DIR/$DERIVED_DATA" -name '*.app' -type d -print 2>/dev/null || true
    fail "Built application was not found at the expected path."
fi

echo "Installing:"
echo "$APP_PATH"

xcrun simctl install "$DEVICE_UDID" "$APP_PATH" ||
    fail "Failed to install app on simulator."

log "App installed"

# ─────────────────────────────────────────────────────────────
# Step 6: Determine bundle ID and launch app
# ─────────────────────────────────────────────────────────────

echo
echo "▶ Step 6: Determining bundle ID and launching app..."

INFO_PLIST="$APP_PATH/Info.plist"

if [[ ! -f "$INFO_PLIST" ]]; then
    fail "Info.plist not found at: $INFO_PLIST"
fi

if ! BUNDLE_ID="$(
    /usr/libexec/PlistBuddy \
        -c "Print :CFBundleIdentifier" \
        "$INFO_PLIST" 2>/dev/null
)"; then
    fail "Could not determine bundle ID from $INFO_PLIST"
fi

if [[ -z "$BUNDLE_ID" ]]; then
    fail "The bundle ID read from $INFO_PLIST is empty."
fi

echo "Bundle ID: $BUNDLE_ID"

# Verify installation by asking CoreSimulator for the app container.
if ! xcrun simctl get_app_container "$DEVICE_UDID" "$BUNDLE_ID" app >/dev/null 2>&1; then
    fail "Application $BUNDLE_ID is not installed on simulator $DEVICE_UDID"
fi

echo "Launching application..."

xcrun simctl launch "$DEVICE_UDID" "$BUNDLE_ID" ||
    fail "Could not launch application with bundle ID: $BUNDLE_ID"

log "App launched with bundle ID: $BUNDLE_ID"

# ─────────────────────────────────────────────────────────────
# Step 7: Verify Appium and XCUITest driver
# ─────────────────────────────────────────────────────────────

echo
echo "▶ Step 7: Checking Appium..."

if ! command -v appium >/dev/null 2>&1; then
    warn "Appium not found — installing..."

    command -v npm >/dev/null 2>&1 ||
        fail "npm is not installed. Cannot install Appium."

    npm install -g appium
fi

if ! command -v appium >/dev/null 2>&1; then
    fail "Appium installation did not provide an 'appium' command in PATH."
fi

if ! APPIUM_VERSION="$(appium --version 2>&1)"; then
    fail "Unable to determine the installed Appium version: $APPIUM_VERSION"
fi

log "Appium installed: $APPIUM_VERSION"

if ! appium driver list --installed 2>&1 | grep -qi "xcuitest"; then
    warn "XCUITest driver not found — installing..."
    appium driver install xcuitest
fi

if ! appium driver list --installed 2>&1 | grep -qi "xcuitest"; then
    fail "XCUITest driver is still not detected after installation."
fi

log "XCUITest driver is installed"

# ─────────────────────────────────────────────────────────────
# Jenkins mode — do not start Appium here
# ─────────────────────────────────────────────────────────────

if [[ "$JENKINS_MODE" == true ]]; then
    echo
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "  Jenkins Setup Complete"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo
    echo "Simulator:     $DEVICE_NAME"
    echo "iOS version:   $IOS_VERSION"
    echo "UDID:          $DEVICE_UDID"
    echo "Bundle ID:     $BUNDLE_ID"
    echo "App:           $APP_PATH"
    echo "Appium:        $APPIUM_VERSION"
    echo "Headless:      $APPIUM_HEADLESS"
    echo
    echo "The app has been built, installed, and launched."
    echo "Jenkins will now start and manage the Appium server."
    echo
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo
    exit 0
fi

# ─────────────────────────────────────────────────────────────
# Normal/manual mode — start Appium in the foreground
# ─────────────────────────────────────────────────────────────

echo
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  Setup complete! Appium is starting..."
echo
echo "  Appium Inspector capabilities:"
echo
cat <<CAPABILITIES
  {
    "platformName": "iOS",
    "appium:automationName": "XCUITest",
    "appium:deviceName": "$DEVICE_NAME",
    "appium:platformVersion": "$IOS_VERSION",
    "appium:app": "$APP_PATH",
    "appium:udid": "$DEVICE_UDID",
    "appium:isHeadless": $APPIUM_HEADLESS,
    "appium:noReset": true
  }
CAPABILITIES
echo
echo "  Remote host: 127.0.0.1  |  Port: 4723  |  Path: /"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo

appium
