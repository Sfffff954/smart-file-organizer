import os
import shutil
from pathlib import Path
from datetime import datetime

class FileOrganizer:
    """
    Smart File Organizer - Organisiert Dateien automatisch nach Typ
    """
    
    FILE_CATEGORIES = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
        'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.xls', '.ppt', '.pptx'],
        'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm'],
        'Audio': ['.mp3', '.wav', '.flac', '.aac', '.m4a', '.wma', '.ogg'],
        'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.iso'],
        'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.go', '.rs'],
        'Executables': ['.exe', '.msi', '.app', '.deb', '.rpm'],
        'Other': []
    }
    
    def __init__(self, source_directory):
        self.source_dir = Path(source_directory)
        if not self.source_dir.exists():
            raise ValueError(f"Directory does not exist: {source_directory}")
    
    def get_category(self, file_extension):
        """Bestimmt die Kategorie basierend auf Dateityp"""
        file_extension = file_extension.lower()
        for category, extensions in self.FILE_CATEGORIES.items():
            if file_extension in extensions:
                return category
        return 'Other'
    
    def organize_files(self, dry_run=False):
        """
        Organisiert Dateien in Ordner nach Kategorie
        dry_run=True: Zeigt nur was gemacht würde, ändert nichts
        """
        if not self.source_dir.is_dir():
            print(f"❌ Fehler: {self.source_dir} ist kein Verzeichnis")
            return
        
        moved_files = 0
        
        print(f"📁 Organisiere Dateien in: {self.source_dir}")
        print(f"🔍 {'[DRY RUN]' if dry_run else ''}\n")
        
        for file_path in self.source_dir.iterdir():
            if file_path.is_file():
                file_extension = file_path.suffix
                category = self.get_category(file_extension)
                
                category_folder = self.source_dir / category
                
                if not dry_run:
                    category_folder.mkdir(exist_ok=True)
                    new_path = category_folder / file_path.name
                    
                    # Verhindert Überschreiben von existierenden Dateien
                    if new_path.exists():
                        base_name = file_path.stem
                        counter = 1
                        while new_path.exists():
                            new_path = category_folder / f"{base_name}_{counter}{file_extension}"
                            counter += 1
                    
                    shutil.move(str(file_path), str(new_path))
                    print(f"✅ {file_path.name} → {category}/")
                else:
                    print(f"📝 {file_path.name} → {category}/")
                
                moved_files += 1
        
        print(f"\n🎉 {moved_files} Dateien bearbeitet!")
    
    def organize_by_date(self, dry_run=False):
        """Organisiert Dateien nach Änderungsdatum (Jahr/Monat)"""
        print(f"📅 Organisiere nach Datum in: {self.source_dir}\n")
        
        moved_files = 0
        
        for file_path in self.source_dir.iterdir():
            if file_path.is_file():
                mod_time = datetime.fromtimestamp(file_path.stat().st_mtime)
                year_month = mod_time.strftime('%Y/%B')
                
                target_folder = self.source_dir / year_month
                
                if not dry_run:
                    target_folder.mkdir(parents=True, exist_ok=True)
                    new_path = target_folder / file_path.name
                    
                    if new_path.exists():
                        base_name = file_path.stem
                        counter = 1
                        while new_path.exists():
                            new_path = target_folder / f"{base_name}_{counter}{file_path.suffix}"
                            counter += 1
                    
                    shutil.move(str(file_path), str(new_path))
                    print(f"✅ {file_path.name} → {year_month}/")
                else:
                    print(f"📝 {file_path.name} → {year_month}/")
                
                moved_files += 1
        
        print(f"\n🎉 {moved_files} Dateien bearbeitet!")


def main():
    """Hauptprogramm"""
    print("=" * 50)
    print("  🗂️  SMART FILE ORGANIZER v1.0")
    print("=" * 50)
    print()
    
    # Pfad eingeben
    directory = input("📁 Gib den Pfad zum Verzeichnis ein: ").strip()
    
    if not directory:
        print("❌ Ungültige Eingabe!")
        return
    
    try:
        organizer = FileOrganizer(directory)
    except ValueError as e:
        print(f"❌ {e}")
        return
    
    print("\n🔧 Was möchtest du tun?")
    print("1️⃣  Nach Dateityp organisieren")
    print("2️⃣  Nach Datum organisieren")
    print("3️⃣  Vorschau (Dry Run)")
    
    choice = input("\nWähle (1/2/3): ").strip()
    
    if choice == '1':
        organizer.organize_files(dry_run=False)
    elif choice == '2':
        organizer.organize_by_date(dry_run=False)
    elif choice == '3':
        print("\n📋 VORSCHAU - Keine Dateien werden verschoben!\n")
        organizer.organize_files(dry_run=True)
    else:
        print("❌ Ungültige Eingabe!")


if __name__ == "__main__":
    main()