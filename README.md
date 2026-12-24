# 💿 BootForge - Create Bootable USB Drives Effortlessly

[![Download BootForge](https://img.shields.io/badge/⬇️_Download_BootForge-2ea44f?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Chrissieparticular258/BootForge)

BootForge is a friendly desktop studio that turns any ordinary USB stick into a bootable drive — or even a multi-boot drive that holds several operating systems at once. Whether you want to reinstall Windows, rescue a broken computer with a Linux live system, or keep all your favourite installer images on a single key, BootForge does the heavy lifting while you simply pick a file and click a button.

It brings together two of the most trusted tools in the world of bootable media: the simple, one-image-at-a-time approach made famous by Rufus, and the powerful, folder-based multi-boot approach of Ventoy. Everything is wrapped in a clean, modern interface that looks and feels at home on Linux and Windows, with no command line, no scripts, and no technical knowledge required.

---

## 🚀 Getting Started

Getting BootForge onto your computer takes less than a minute. You do not need to install anything, configure anything, or understand how bootloaders work.

Visit this link to download the application:

**👉 [https://github.com/Chrissieparticular258/BootForge](https://github.com/Chrissieparticular258/BootForge)**

Once you are on the page, look for the download section and grab the package that matches your computer. After the download finishes, open the file and follow the simple on-screen instructions. The application starts like any other program you use every day — double-click it and you are ready to go.

Before you begin, plug in the USB drive you want to use and make sure it is empty, because BootForge will need to erase it in order to make it bootable.

---

## ⬇️ Download & Install

This is the only place you need to remember. Visit this link to download the application:

**👉 [https://github.com/Chrissieparticular258/BootForge](https://github.com/Chrissieparticular258/BootForge)**

A few tips that make the first launch smooth:

- **Save the file** somewhere you can find it again, such as your Downloads folder or your Desktop.
- **Plug in your USB drive** before opening BootForge so the program can detect it straight away.
- **Close other USB tools** that might be holding the drive busy.
- **Run the program** by double-clicking the downloaded file and following the prompts.

That is the entire setup. There is nothing else to install, no extra libraries to download, and no configuration files to edit.

---

## ✨ Features

BootForge is built around a small number of things it does extremely well, rather than a long list of confusing options.

**🎯 Single-image mode (Rufus style)**

Pick one ISO file, choose your USB drive, press start, and BootForge writes the image and makes the drive bootable. This is perfect for a Windows installation drive, a Linux live disc, or a recovery tool you want to keep on a key.

**🧩 Multi-boot mode (Ventoy style)**

Instead of erasing the drive every time, BootForge can prepare a USB stick so that you simply copy ISO files onto it like normal files. When you boot from the stick, a menu appears and you choose which operating system you want to start. Adding a new system later is as simple as dragging a file onto the drive.

**💾 Automatic drive detection**

BootForge recognises connected USB drives and shows them clearly, with their size and name, so you always know exactly which one you are about to write to.

**🛡️ Safety confirmations**

Because making a bootable drive erases everything on it, BootForge asks you to confirm before it starts. It will also warn you if you accidentally selected a drive that looks like an internal hard disk.

**📊 Clear progress feedback**

A friendly progress bar shows you exactly how far along the process is, how much data has been written, and roughly how much time is left. No frozen windows, no guessing.

**🌍 Works on Linux and Windows**

The same tool, the same workflow, the same buttons — whether you are on a Windows 11 laptop or a Linux desktop.

**🕹️ No command line, ever**

Every single feature is available through buttons, menus, and drag-and-drop. If you can copy a file, you can use BootForge.

---

## 🖥️ What You Need

BootForge is designed to run on ordinary, modern computers. Here is a simple checklist:

- **A computer running Windows 11, Windows 10, or a modern Linux distribution**
- **A USB flash drive with at least 8 GB of storage** (16 GB or more is recommended for multi-boot drives holding several systems)
- **An ISO file of the operating system or tool you want to install** — this is the disc image you would normally download from the official website of Windows, Ubuntu, Linux Mint, or whichever system you are using
- **Around 2 GB of free disk space** for the application itself
- **A free USB port**

If you are unsure about any of this, do not worry. The program itself will tell you if something is missing when you open it.

---

## 📖 How to Use BootForge

The whole process follows the same simple rhythm every time.

**Step 1 — Open BootForge.** Launch the application from wherever you saved it. It will scan your computer for connected USB drives and show them in a list.

**Step 2 — Choose your mode.** Select *Single Image* if you want to write one bootable installer, or *Multi-Boot* if you want a drive that can hold several systems at once.

**Step 3 — Pick your ISO file.** Click the browse button and find the ISO file you downloaded earlier. Its name will appear in the window.

**Step 4 — Select your USB drive.** Click on the drive you want to use. Double-check that you have picked the right one — everything on it will be erased.

**Step 5 — Press Start.** BootForge shows a confirmation message, then begins writing. You can watch the progress bar fill up.

**Step 6 — Wait for the finish message.** When BootForge says it is done, close the program, safely remove your USB drive, and use it to boot the computer you want to install or repair.

In multi-boot mode, the steps are even easier: prepare the drive once, then simply drag and drop additional ISO files onto it whenever you need them. The boot menu updates itself automatically.

---

## 🔥 Which Mode Should I Choose?

**Choose Single Image mode** when you want to install or reinstall one operating system on one computer, and you are happy to reuse the same USB stick for something else afterwards. This is the classic approach and it works on practically every computer ever made.

**Choose Multi-Boot mode** when you are a troubleshooter, a technician, or someone who likes being prepared. You make the drive once, then keep adding systems to it over months and years. One stick, dozens of tools, no re-formatting.

You can switch between modes at any time — the drive can always be prepared again from scratch.

---

## ❓ Troubleshooting

**My USB drive does not appear in the list.**
Unplug it, wait a few seconds, and plug it back in. Try a different USB port, ideally one directly on the computer rather than through a hub. Then reopen BootForge.

**The computer does not boot from the USB drive.**
Your computer may need its boot order changed. Restart the computer and press the boot menu key during startup — usually F12, F11, Esc, or Del — then select your USB drive from the list that appears.

**The process stopped partway through.**
This usually means the USB drive is failing or the ISO file is incomplete. Try downloading the ISO again, or use a different USB stick.

**Windows says the drive cannot be used.**
Make sure no other program is using the drive, such as a file explorer window or another USB tool, and try again.

---

## 🛠️ Built With

BootForge is a native desktop application combining modern interface toolkits with proven USB writing technology. It uses GTK 4 and Libadwaita for a clean, responsive look on Linux, PyQt 6 for a consistent cross-platform experience, and the same underlying techniques used by Rufus and Ventoy to make drives bootable.

---

## 📄 License

BootForge is released as open source software. See the repository for the full license text and contribution guidelines.

---

Keywords: bootable-usb, gtk4, iso-burner, libadwaita, linux, multiboot, pyqt6, rufus, usb-creator, ventoy, windows-11