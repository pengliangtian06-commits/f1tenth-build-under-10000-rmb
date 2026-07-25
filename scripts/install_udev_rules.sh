#!/usr/bin/env bash
set -euo pipefail

usage() {
  echo "Usage: $0 --vesc /dev/ttyACM0 --lidar /dev/ttyUSB0" >&2
  exit 2
}

vesc_device=""
lidar_device=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --vesc) vesc_device="${2:-}"; shift 2 ;;
    --lidar) lidar_device="${2:-}"; shift 2 ;;
    *) usage ;;
  esac
done

[[ -n "${vesc_device}" && -n "${lidar_device}" ]] || usage
[[ -c "${vesc_device}" ]] || { echo "Not a character device: ${vesc_device}" >&2; exit 1; }
[[ -c "${lidar_device}" ]] || { echo "Not a character device: ${lidar_device}" >&2; exit 1; }

property() {
  local device="$1"
  local key="$2"
  udevadm info --query=property --name="${device}" \
    | sed -n "s/^${key}=//p" | head -n 1
}

rule_for() {
  local device="$1"
  local alias_name="$2"
  local vendor product serial_value
  vendor="$(property "${device}" ID_VENDOR_ID)"
  product="$(property "${device}" ID_MODEL_ID)"
  serial_value="$(property "${device}" ID_SERIAL_SHORT)"

  if [[ -z "${vendor}" || -z "${product}" ]]; then
    echo "Could not identify USB vendor/product for ${device}." >&2
    exit 1
  fi

  if [[ -n "${serial_value}" ]]; then
    printf 'SUBSYSTEM=="tty", ATTRS{idVendor}=="%s", ATTRS{idProduct}=="%s", ATTRS{serial}=="%s", SYMLINK+="f1tenth/%s", MODE="0660", GROUP="dialout"\n' \
      "${vendor}" "${product}" "${serial_value}" "${alias_name}"
  else
    echo "Warning: ${device} exposes no USB serial; rule is vendor/product based." >&2
    printf 'SUBSYSTEM=="tty", ATTRS{idVendor}=="%s", ATTRS{idProduct}=="%s", SYMLINK+="f1tenth/%s", MODE="0660", GROUP="dialout"\n' \
      "${vendor}" "${product}" "${alias_name}"
  fi
}

rules_file="$(mktemp)"
trap 'rm -f "${rules_file}"' EXIT
rule_for "${vesc_device}" vesc >> "${rules_file}"
rule_for "${lidar_device}" lidar >> "${rules_file}"

echo "Rules to install:"
sed -n '1,10p' "${rules_file}"
sudo install -m 0644 "${rules_file}" /etc/udev/rules.d/99-f1tenth.rules
sudo udevadm control --reload-rules
sudo udevadm trigger
sudo usermod -aG dialout "${USER}"

echo "Rules installed. Unplug/replug both USB devices, then log out and back in."
echo "Expected aliases: /dev/f1tenth/vesc and /dev/f1tenth/lidar"
