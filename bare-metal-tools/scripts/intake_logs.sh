#!/usr/bin/env bash
# intake_logs.sh - on the Ubuntu analysis VM: copy one run's logs off the
# log USB, check them against the hashes made on the OptiPlex, then wipe the USB.
#
# Usage: sudo ./intake_logs.sh /dev/sdX1 ~/logs/run03_baremetal
# The USB is mounted read-only (noexec) so nothing on it can run.
set -euo pipefail
DEV=${1:?usage: intake_logs.sh /dev/sdX1 DEST}
DEST=${2:?usage: intake_logs.sh /dev/sdX1 DEST}
MNT=/mnt/logusb
mkdir -p "$MNT" "$DEST"
mount -o ro,noexec,nosuid,nodev "$DEV" "$MNT"
cp -r "$MNT"/. "$DEST"/
umount "$MNT"
cd "$DEST"
# Windows writes upper-case hex; sha256sum wants lower-case "hash  name" lines.
for f in *_SHA256SUMS.txt; do
    sed -e 's/\r$//' "$f" | sha256sum -c -
done
echo "Hashes match. To wipe the USB for the next run (destroys everything on it):"
echo "  sudo wipefs -a ${DEV%[0-9]*} && sudo dd if=/dev/zero of=${DEV%[0-9]*} bs=4M count=64 status=progress"
echo "  sudo parted -s ${DEV%[0-9]*} mklabel msdos mkpart primary ntfs 1MiB 100% && sudo mkfs.ntfs -f ${DEV}"
