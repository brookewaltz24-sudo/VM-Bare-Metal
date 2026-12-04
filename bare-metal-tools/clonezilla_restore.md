# Resetting the OptiPlex between runs (Clonezilla)

The clean Windows 10 install (tools in place, before any sample) was saved once with
Clonezilla Live `device-image` to a separate hard drive. Before every run:

1. Shut down the OptiPlex. Connect the image hard drive and the Clonezilla boot USB.
   No network cable (the machine has no Wi-Fi or Bluetooth hardware).
2. Boot the Clonezilla USB (F12 boot menu) and choose `device-image` > `local_dev`,
   select the image drive, then `restoredisk`, the saved image, and the OptiPlex's disk.
3. Let Clonezilla check the image before restoring (it verifies the image's saved
   checksums; answer yes to "check the image before restoring"). A damaged or changed
   image stops here instead of being restored.
4. After the restore, power off and **unplug the image drive and the boot USB**, so a
   sample can never reach the clean image.
5. Boot Windows and confirm it is the clean state (no sample folder, tools present,
   `Get-Process netreport*` returns nothing).

Why this is "read-only" in practice: Clonezilla only reads the image drive during a
restore, and the drive is physically disconnected whenever Windows (and any sample)
is running.

A BIOS recovery USB (`BIOS_IMG.rcv`) was kept for the case of firmware tampering;
it was never needed.
