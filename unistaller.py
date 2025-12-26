#!/usr/bin/env python3
"""
STORMY ARCH UNINSTALLER
Hapus semua komponen Stormy Arch dari system
By DeemZetz
"""

import os
import sys
import shutil
from pathlib import Path

class Colors:
    RED = '\033[1;31m'
    GREEN = '\033[1;32m'
    YELLOW = '\033[1;33m'
    BLUE = '\033[1;34m'
    MAGENTA = '\033[1;35m'
    CYAN = '\033[1;36m'
    WHITE = '\033[1;37m'
    RESET = '\033[0m'

class StormyUninstaller:
    def __init__(self):
        self.colors = Colors()
        self.home = str(Path.home())
        
        # Files to remove
        self.files_to_remove = [
            os.path.join(self.home, ".stormy_arch.py"),
            os.path.join(self.home, ".stormy_wrapper.sh"),
            os.path.join(self.home, ".stormy_bash.sh"),
            os.path.join(self.home, ".stormy_termux.sh"),
            os.path.join(self.home, ".stormy_arch.sh"),
        ]
        
        # Directories to remove
        self.dirs_to_remove = [
            os.path.join(self.home, ".stormy-arch"),
            os.path.join(self.home, ".stormy_arch_dir"),
        ]
        
        # Backup file pattern
        self.backup_pattern = ".bashrc.backup"
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_banner(self):
        """Print uninstaller banner"""
        banner = f"""
{self.colors.RED}
╔══════════════════════════════════════════════════════╗
║            STORMY ARCH UNINSTALLER                   ║
║               BY DEEMZETZ                            ║
╚══════════════════════════════════════════════════════╝
{self.colors.RESET}
"""
        print(banner)
    
    def check_installed(self):
        """Check if Stormy Arch is installed"""
        installed_files = []
        
        for file_path in self.files_to_remove:
            if os.path.exists(file_path):
                installed_files.append(file_path)
        
        for dir_path in self.dirs_to_remove:
            if os.path.exists(dir_path):
                installed_files.append(dir_path)
        
        # Check .bashrc for stormy configuration
        bashrc_path = os.path.join(self.home, ".bashrc")
        if os.path.exists(bashrc_path):
            with open(bashrc_path, 'r') as f:
                content = f.read()
                if 'STORMY ARCH' in content or 'stormy_wrapper' in content:
                    installed_files.append("Configuration in .bashrc")
        
        return installed_files
    
    def remove_files(self):
        """Remove Stormy Arch files"""
        print(f"{self.colors.YELLOW}[1/4] Removing files...{self.colors.RESET}")
        
        removed_count = 0
        for file_path in self.files_to_remove:
            if os.path.exists(file_path):
                try:
                    os.remove(file_path)
                    print(f"{self.colors.GREEN}  ✓ Removed: {os.path.basename(file_path)}{self.colors.RESET}")
                    removed_count += 1
                except Exception as e:
                    print(f"{self.colors.RED}  ✗ Failed to remove {file_path}: {e}{self.colors.RESET}")
        
        return removed_count
    
    def remove_directories(self):
        """Remove Stormy Arch directories"""
        print(f"{self.colors.YELLOW}[2/4] Removing directories...{self.colors.RESET}")
        
        removed_count = 0
        for dir_path in self.dirs_to_remove:
            if os.path.exists(dir_path):
                try:
                    shutil.rmtree(dir_path)
                    print(f"{self.colors.GREEN}  ✓ Removed directory: {os.path.basename(dir_path)}{self.colors.RESET}")
                    removed_count += 1
                except Exception as e:
                    print(f"{self.colors.RED}  ✗ Failed to remove directory {dir_path}: {e}{self.colors.RESET}")
        
        return removed_count
    
    def clean_bashrc(self):
        """Remove Stormy Arch configuration from .bashrc"""
        print(f"{self.colors.YELLOW}[3/4] Cleaning .bashrc...{self.colors.RESET}")
        
        bashrc_path = os.path.join(self.home, ".bashrc")
        if not os.path.exists(bashrc_path):
            print(f"{self.colors.YELLOW}  ⚠ .bashrc not found{self.colors.RESET}")
            return 0
        
        try:
            with open(bashrc_path, 'r') as f:
                lines = f.readlines()
            
            # Find and remove Stormy Arch sections
            new_lines = []
            in_stormy_section = False
            removed_lines = 0
            
            for line in lines:
                if 'STORMY ARCH' in line or 'stormy_wrapper' in line or 'stormy_bash' in line:
                    if 'STORMY ARCH' in line and 'END' not in line:
                        in_stormy_section = True
                    elif 'STORMY ARCH' in line and 'END' in line:
                        in_stormy_section = False
                        removed_lines += 1
                        continue
                
                if in_stormy_section:
                    removed_lines += 1
                    continue
                
                # Skip lines containing stormy references
                if any(keyword in line.lower() for keyword in ['stormy', 'deemzetz', '.stormy_']):
                    removed_lines += 1
                    continue
                
                new_lines.append(line)
            
            # Write cleaned .bashrc
            if removed_lines > 0:
                with open(bashrc_path, 'w') as f:
                    f.writelines(new_lines)
                
                print(f"{self.colors.GREEN}  ✓ Removed {removed_lines} lines from .bashrc{self.colors.RESET}")
                return removed_lines
            else:
                print(f"{self.colors.YELLOW}  ⚠ No Stormy Arch configuration found in .bashrc{self.colors.RESET}")
                return 0
                
        except Exception as e:
            print(f"{self.colors.RED}  ✗ Failed to clean .bashrc: {e}{self.colors.RESET}")
            return 0
    
    def restore_backup(self):
        """Restore .bashrc from backup"""
        print(f"{self.colors.YELLOW}[4/4] Checking for backups...{self.colors.RESET}")
        
        bashrc_path = os.path.join(self.home, ".bashrc")
        backups = []
        
        # Find all backup files
        for file in os.listdir(self.home):
            if file.startswith(".bashrc.backup"):
                backups.append(os.path.join(self.home, file))
        
        if not backups:
            print(f"{self.colors.YELLOW}  ⚠ No backup files found{self.colors.RESET}")
            return None
        
        # Sort by modification time (newest first)
        backups.sort(key=lambda x: os.path.getmtime(x), reverse=True)
        latest_backup = backups[0]
        
        print(f"{self.colors.CYAN}  Found backup: {os.path.basename(latest_backup)}{self.colors.RESET}")
        
        # Ask user if they want to restore
        choice = input(f"{self.colors.YELLOW}  Restore from backup? (y/N): {self.colors.RESET}").strip().lower()
        
        if choice == 'y':
            try:
                shutil.copy2(latest_backup, bashrc_path)
                print(f"{self.colors.GREEN}  ✓ Restored .bashrc from backup{self.colors.RESET}")
                return latest_backup
            except Exception as e:
                print(f"{self.colors.RED}  ✗ Failed to restore backup: {e}{self.colors.RESET}")
                return None
        else:
            print(f"{self.colors.YELLOW}  Skipping backup restoration{self.colors.RESET}")
            return None
    
    def show_summary(self, files_removed, dirs_removed, bashrc_lines_removed, backup_restored):
        """Show uninstallation summary"""
        print(f"\n{self.colors.CYAN}╔══════════════════════════════════════════════════════╗{self.colors.RESET}")
        print(f"{self.colors.CYAN}║            UNINSTALLATION COMPLETE!                   ║{self.colors.RESET}")
        print(f"{self.colors.CYAN}╚══════════════════════════════════════════════════════╝{self.colors.RESET}")
        
        print(f"\n{self.colors.GREEN}📊 SUMMARY:{self.colors.RESET}")
        print(f"  {self.colors.YELLOW}• Files removed:{self.colors.RESET} {files_removed}")
        print(f"  {self.colors.YELLOW}• Directories removed:{self.colors.RESET} {dirs_removed}")
        print(f"  {self.colors.YELLOW}• .bashrc lines cleaned:{self.colors.RESET} {bashrc_lines_removed}")
        
        if backup_restored:
            print(f"  {self.colors.YELLOW}• Backup restored:{self.colors.RESET} {os.path.basename(backup_restored)}")
        
        print(f"\n{self.colors.GREEN}✅ Stormy Arch has been completely removed!{self.colors.RESET}")
        print(f"\n{self.colors.YELLOW}⚠ IMPORTANT:{self.colors.RESET}")
        print(f"  1. Restart your terminal or run: {self.colors.CYAN}source ~/.bashrc{self.colors.RESET}")
        print(f"  2. The 'stormy' command will no longer work")
        print(f"  3. Your terminal will return to default settings")
        
        print(f"\n{self.colors.MAGENTA}💔 Goodbye! Thanks for trying Stormy Arch!{self.colors.RESET}")
    
    def run(self, force=False):
        """Run the uninstaller"""
        self.clear_screen()
        self.print_banner()
        
        # Check if installed
        installed_files = self.check_installed()
        
        if not installed_files and not force:
            print(f"{self.colors.YELLOW}⚠ Stormy Arch doesn't seem to be installed.{self.colors.RESET}")
            print(f"{self.colors.CYAN}Nothing to uninstall.{self.colors.RESET}")
            return False
        
        # Show what will be removed
        print(f"{self.colors.YELLOW}The following will be removed:{self.colors.RESET}")
        for item in installed_files:
            if isinstance(item, str):
                print(f"  • {item}")
            else:
                print(f"  • {os.path.basename(item)}")
        
        # Ask for confirmation
        if not force:
            print(f"\n{self.colors.RED}⚠ WARNING: This action cannot be undone!{self.colors.RESET}")
            confirm = input(f"{self.colors.YELLOW}Are you sure you want to uninstall Stormy Arch? (y/N): {self.colors.RESET}")
            
            if confirm.lower() != 'y':
                print(f"{self.colors.CYAN}Uninstallation cancelled.{self.colors.RESET}")
                return False
        
        # Start uninstallation
        print(f"\n{self.colors.RED}Starting uninstallation...{self.colors.RESET}")
        
        # Remove files and directories
        files_removed = self.remove_files()
        dirs_removed = self.remove_directories()
        
        # Clean .bashrc
        bashrc_lines_removed = self.clean_bashrc()
        
        # Restore backup if available
        backup_restored = self.restore_backup()
        
        # Show summary
        self.show_summary(files_removed, dirs_removed, bashrc_lines_removed, backup_restored)
        
        return True

def main():
    """Main function"""
    uninstaller = StormyUninstaller()
    
    # Check command line arguments
    force = False
    if len(sys.argv) > 1:
        if sys.argv[1] in ['-f', '--force']:
            force = True
        elif sys.argv[1] in ['-h', '--help']:
            print(f"{uninstaller.colors.CYAN}Stormy Arch Uninstaller Help:{uninstaller.colors.RESET}")
            print(f"  python3 uninstall_stormy.py      # Interactive uninstall")
            print(f"  python3 uninstall_stormy.py -f   # Force uninstall (no confirmation)")
            print(f"  python3 uninstall_stormy.py -h   # Show this help")
            return
    
    try:
        success = uninstaller.run(force)
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print(f"\n{uninstaller.colors.YELLOW}Uninstallation cancelled by user.{uninstaller.colors.RESET}")
        sys.exit(1)
    except Exception as e:
        print(f"\n{uninstaller.colors.RED}Uninstallation failed: {e}{uninstaller.colors.RESET}")
        sys.exit(1)

if __name__ == "__main__":
    main()
