#!/usr/bin/env bash
set -u

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
project_dir="$(cd "${script_dir}/.." && pwd)"
failures=0

check() {
  local label="$1"
  shift
  if "$@" >/dev/null 2>&1; then
    printf '[OK]   %s\n' "${label}"
  else
    printf '[FAIL] %s\n' "${label}"
    failures=$((failures + 1))
  fi
}

check "Ubuntu 22.04" grep -q 'VERSION_ID="22.04"' /etc/os-release
check "aarch64 / Jetson architecture" test "$(uname -m)" = aarch64
check "ROS 2 Humble installation" test -f /opt/ros/humble/setup.bash
check "workspace build" test -f "${project_dir}/ros2_ws/install/setup.bash"
check "stable VESC alias" test -e /dev/f1tenth/vesc
check "stable RPLIDAR alias" test -e /dev/f1tenth/lidar
check "user in dialout group" sh -c "id -nG '${USER}' | grep -qw dialout"

if [[ -f /opt/ros/humble/setup.bash && -f "${project_dir}/ros2_ws/install/setup.bash" ]]; then
  source /opt/ros/humble/setup.bash
  source "${project_dir}/ros2_ws/install/setup.bash"
  check "bringup package visible" ros2 pkg prefix f1tenth_orin_bringup
  check "VESC driver visible" ros2 pkg prefix vesc_driver
  check "RPLIDAR driver visible" ros2 pkg prefix sllidar_ros2
fi

exit "${failures}"
