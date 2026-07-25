#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
project_dir="$(cd "${script_dir}/.." && pwd)"

if [[ ! -r /etc/os-release ]]; then
  echo "Cannot read /etc/os-release; expected Ubuntu 22.04 on Jetson Orin Nano." >&2
  exit 1
fi

source /etc/os-release
if [[ "${ID:-}" != "ubuntu" || "${VERSION_ID:-}" != "22.04" ]]; then
  echo "Expected Ubuntu 22.04 (JetPack 6). Found ${PRETTY_NAME:-unknown}." >&2
  exit 1
fi

if [[ "$(uname -m)" != "aarch64" ]]; then
  echo "This installer targets Jetson Orin Nano (aarch64); found $(uname -m)." >&2
  exit 1
fi

sudo apt-get update
sudo apt-get install -y \
  curl git gnupg2 locales lsb-release software-properties-common \
  python3-colcon-common-extensions python3-pip python3-rosdep python3-vcstool

if [[ ! -f /usr/share/keyrings/ros-archive-keyring.gpg ]]; then
  key_file="$(mktemp)"
  trap 'rm -f "${key_file}"' EXIT
  curl -fsSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key \
    -o "${key_file}"
  gpg --dearmor < "${key_file}" \
    | sudo tee /usr/share/keyrings/ros-archive-keyring.gpg >/dev/null
fi

ros_arch="$(dpkg --print-architecture)"
ros_codename="$(. /etc/os-release && echo "${UBUNTU_CODENAME}")"
echo "deb [arch=${ros_arch} signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu ${ros_codename} main" \
  | sudo tee /etc/apt/sources.list.d/ros2.list >/dev/null

sudo apt-get update
sudo apt-get install -y \
  ros-humble-desktop \
  ros-humble-ackermann-msgs \
  ros-humble-joy \
  ros-humble-nav2-map-server \
  ros-humble-slam-toolbox \
  ros-humble-tf2-ros \
  ros-humble-tf2-tools

if [[ ! -f /etc/ros/rosdep/sources.list.d/20-default.list ]]; then
  sudo rosdep init
fi
rosdep update

mkdir -p "${project_dir}/ros2_ws/src"
vcs import --skip-existing "${project_dir}" < "${project_dir}/upstream/core.repos"

source /opt/ros/humble/setup.bash
rosdep install \
  --from-paths "${project_dir}/ros2_ws/src" \
  --ignore-src --rosdistro humble -r -y

cd "${project_dir}/ros2_ws"
colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release

echo
echo "Core workspace built successfully."
echo "For each shell, run:"
echo "  source /opt/ros/humble/setup.bash"
echo "  source ${project_dir}/ros2_ws/install/setup.bash"
echo
echo "Next: follow docs/QUICKSTART.md. Propulsion remains disabled by default."
