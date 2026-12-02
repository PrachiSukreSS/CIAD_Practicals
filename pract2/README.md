# Practical 2: Virtual machine configuration

## Aim

Create a guest virtual machine in a Type-II hypervisor (VirtualBox), allocate
CPU, RAM, disk, and network resources, then inspect the guest and host to see
how those resources are presented. This procedure uses a local Ubuntu guest;
it does not create a cloud VM.

## Requirements

- Oracle VirtualBox installed on the host.
- Hardware virtualization (Intel VT-x/AMD-V) enabled in firmware.
- Ubuntu Desktop ISO downloaded from ubuntu.com.
- Recommended host: at least 8 GB RAM and 30 GB free disk space.

Downloads: [VirtualBox](https://www.virtualbox.org/wiki/Downloads) and
[Ubuntu Desktop](https://ubuntu.com/download/desktop).

## Windows host procedure

1. Install VirtualBox for Windows and open it.
2. Select **New**. Name the VM `Ubuntu-Practical`, choose Linux / Ubuntu
   (64-bit), and select the downloaded Ubuntu ISO.
3. Allocate **2 CPUs**, **2–4 GB RAM** (leave at least 2 GB for Windows), and a
   **25 GB dynamically allocated VDI** virtual disk.
4. Open **Settings > Network** and use **NAT**. This gives the guest outbound
   internet access without exposing it directly to the LAN.
5. Start the VM and follow the Ubuntu installer. When installation completes,
   eject the ISO from the virtual optical drive and reboot.
6. In the guest terminal, inspect its allocated resources:

   ```bash
   nproc
   free -h
   df -h /
   ip addr
   ```

7. Compare with the Windows host using Task Manager (**Performance > CPU /
   Memory**) and VirtualBox's VM settings. A dynamically allocated disk grows
   as data is written; its maximum size is not reserved in full immediately.

## Ubuntu host procedure

1. Install VirtualBox from the Ubuntu Software app or the official VirtualBox
   Linux download page, then launch it.
2. Select **New**, name the VM `Ubuntu-Practical`, select the Ubuntu ISO, and
   allocate 2 CPUs, 2–4 GB RAM, and a 25 GB dynamically allocated VDI disk.
3. Set **Settings > Network > Adapter 1** to **NAT**.
4. Start the VM and complete the Ubuntu installer. Eject the ISO and reboot.
5. In the guest, run `nproc`, `free -h`, `df -h /`, and `ip addr`.
6. On the host, compare the VM settings with `nproc`, `free -h`, `df -h /`,
   and `ip addr`.

## Notes

VirtualBox is a Type-II hypervisor because it runs as an application on a host
operating system. Never allocate all host RAM or CPU cores to the guest. If a
64-bit guest option is missing, enable virtualization in BIOS/UEFI and check
that another hypervisor is not preventing VirtualBox from using it.

## Cleanup

Shut down Ubuntu from inside the guest. In VirtualBox Manager, right-click the
VM and choose **Remove**. Choose **Delete all files** only if you no longer
need the VM or its virtual disk.
