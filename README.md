# SoundFlow Player - Odtwarzacz MP3

Profesjonalny odtwarzacz muzyczny w Pythonie podobny do AIMP.

## Wymagania

- Python 3.7 lub nowszy
- Pygame (do odtwarzania MP3)
- Tkinter (zwykle wbudowany w Pythonie)

## Instalacja

1. Zainstaluj wymagane biblioteki:
```bash
pip install -r requirements.txt
```

Lub ręcznie:
```bash
pip install pygame
```

## Uruchomienie

```bash
python music_player.py
```

## Funkcje

### ✨ Główne funkcje:
- 🎵 Odtwarzanie plików MP3
- 📋 Zarządzanie playlistą
- ⏯️ Pełna kontrola odtwarzania (Play/Pauza/Stop)
- ⏭️ Przełączanie między utworami (Następny/Poprzedni)
- 🔊 Regulacja głośności
- 📁 Dodawanie pojedynczych plików lub całych folderów
- 🎨 Nowoczesny interfejs w ciemnym motywie

### 🎮 Sterowanie:

**Przyciski:**
- **▶ Play/⏸ Pauza** - Odtwarza lub pauzuje muzykę
- **⏹ Stop** - Zatrzymuje odtwarzanie
- **⏮ Poprzedni** - Wraca do poprzedniego utworu
- **⏭ Następny** - Przechodzi do następnego utworu

**Zarządzanie playlistą:**
- **➕ Dodaj plik** - Dodaje pojedyncze pliki MP3
- **📁 Dodaj folder** - Dodaje wszystkie MP3 z wybranego folderu
- **🗑 Wyczyść** - Usuwa wszystkie utwory z playlisty

**Inne:**
- Kliknij dwukrotnie na utwór w playliście, aby go odtworzyć
- Użyj suwaka głośności do regulacji siły dźwięku
- Odtwarzacz automatycznie przechodzi do następnego utworu po zakończeniu

## Obsługiwane formaty

- MP3 (główny format)
- OGG (jeśli obsługiwany przez pygame)
- WAV

## Uwagi

- Pygame ma ograniczone możliwości przewijania utworów MP3 - progress bar jest tylko orientacyjny
- Dla najlepszej jakości dźwięku używaj plików MP3 o wysokim bitrate
- Program wymaga uprawnień do odczytu plików muzycznych

## Rozwiązywanie problemów

**Nie słychać dźwięku:**
- Sprawdź głośność systemową
- Upewnij się, że plik MP3 nie jest uszkodzony
- Sprawdź czy pygame jest poprawnie zainstalowany

**Błąd przy uruchamianiu:**
- Upewnij się, że masz zainstalowany Python 3.7+
- Przeinstaluj pygame: `pip install --upgrade pygame`

**Tkinter nie znaleziony (Linux):**
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter
```

## Licencja

Projekt stworzony w celach edukacyjnych.
