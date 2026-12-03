#!/bin/zsh
# Removes Agent usage monitor, its login item and its preferences.
set -e
cd "$(dirname "$0")"
/usr/bin/python3 Sources/configure_statusline.py uninstall
BUNDLE_ID="io.github.agent-usage-monitor"
launchctl bootout "gui/$(id -u)/$BUNDLE_ID" 2>/dev/null || true
pkill -x AgentUsageMonitor 2>/dev/null || true
rm -f "$HOME/Library/LaunchAgents/$BUNDLE_ID.plist"
rm -rf "$HOME/Applications/AgentUsageMonitor.app"
defaults delete "$BUNDLE_ID" 2>/dev/null || true
echo "Uninstalled."
