import tkinter as tk
from tkinter import filedialog, ttk
import pygame
import os
from pathlib import Path
import time

class MusicPlayer:
    def __init__(self, root):
        self.root = root
        self.root.title("SoundFlow Player")
        self.root.geometry("800x600")
        self.root.configure(bg='#1a1a2e')
        
        # Inicjalizacja pygame mixer
        pygame.mixer.init()
        
        # Zmienne stanu
        self.playlist = []
        self.current_track_index = -1
        self.is_playing = False
        self.is_paused = False
        self.volume = 0.7
        pygame.mixer.music.set_volume(self.volume)
        
        # Zmienne do trackowania czasu
        self.track_length = 0
        self.current_position = 0
        
        self.setup_ui()
        self.update_time()
        
    def setup_ui(self):
        # Style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TButton', background='#16213e', foreground='#e94560', 
                       borderwidth=0, font=('Arial', 10, 'bold'))
        style.map('TButton', background=[('active', '#0f3460')])
        
        # Header z logo
        header_frame = tk.Frame(self.root, bg='#0f3460', height=60)
        header_frame.pack(fill='x', pady=(0, 10))
        header_frame.pack_propagate(False)
        
        logo_label = tk.Label(header_frame, text="♫ SOUNDFLOW PLAYER", 
                             font=('Arial', 20, 'bold'), 
                             bg='#0f3460', fg='#00d9ff')
        logo_label.pack(pady=15)
        
        # Główny kontener
        main_frame = tk.Frame(self.root, bg='#1a1a2e')
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Informacje o aktualnym utworze
        self.info_frame = tk.Frame(main_frame, bg='#16213e', relief='flat', bd=2)
        self.info_frame.pack(fill='x', pady=(0, 15))
        
        self.track_title = tk.Label(self.info_frame, text="Brak utworu", 
                                    font=('Arial', 16, 'bold'), 
                                    bg='#16213e', fg='#e94560')
        self.track_title.pack(pady=(10, 5))
        
        self.track_info = tk.Label(self.info_frame, text="00:00 / 00:00", 
                                   font=('Arial', 10), 
                                   bg='#16213e', fg='#8892a6')
        self.track_info.pack(pady=(0, 10))
        
        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Scale(self.info_frame, from_=0, to=100, 
                                     variable=self.progress_var, 
                                     orient='horizontal', 
                                     command=self.seek_track)
        self.progress_bar.pack(fill='x', padx=20, pady=(0, 10))
        
        # Kontrolki odtwarzania
        controls_frame = tk.Frame(main_frame, bg='#1a1a2e')
        controls_frame.pack(pady=15)
        
        button_style = {
            'font': ('Arial', 12, 'bold'),
            'bg': '#0f3460',
            'fg': '#00d9ff',
            'activebackground': '#16213e',
            'activeforeground': '#00ff88',
            'relief': 'flat',
            'cursor': 'hand2',
            'width': 8,
            'height': 2
        }
        
        self.prev_btn = tk.Button(controls_frame, text="⏮ Poprzedni", 
                                  command=self.previous_track, **button_style)
        self.prev_btn.grid(row=0, column=0, padx=5)
        
        self.play_btn = tk.Button(controls_frame, text="▶ Play", 
                                  command=self.play_pause, **button_style)
        self.play_btn.grid(row=0, column=1, padx=5)
        
        self.stop_btn = tk.Button(controls_frame, text="⏹ Stop", 
                                  command=self.stop_track, **button_style)
        self.stop_btn.grid(row=0, column=2, padx=5)
        
        self.next_btn = tk.Button(controls_frame, text="Następny ⏭", 
                                  command=self.next_track, **button_style)
        self.next_btn.grid(row=0, column=3, padx=5)
        
        # Kontrolka głośności
        volume_frame = tk.Frame(main_frame, bg='#1a1a2e')
        volume_frame.pack(pady=10)
        
        volume_label = tk.Label(volume_frame, text="🔊 Głośność:", 
                               font=('Arial', 10), bg='#1a1a2e', fg='#8892a6')
        volume_label.pack(side='left', padx=(0, 10))
        
        self.volume_var = tk.DoubleVar(value=70)
        volume_slider = ttk.Scale(volume_frame, from_=0, to=100, 
                                 variable=self.volume_var, 
                                 orient='horizontal', 
                                 length=200,
                                 command=self.change_volume)
        volume_slider.pack(side='left')
        
        # Przyciski zarządzania playlistą
        playlist_controls = tk.Frame(main_frame, bg='#1a1a2e')
        playlist_controls.pack(pady=10)
        
        add_btn = tk.Button(playlist_controls, text="➕ Dodaj plik", 
                           command=self.add_file, **button_style)
        add_btn.grid(row=0, column=0, padx=5)
        
        add_folder_btn = tk.Button(playlist_controls, text="📁 Dodaj folder", 
                                   command=self.add_folder, **button_style)
        add_folder_btn.grid(row=0, column=1, padx=5)
        
        clear_btn = tk.Button(playlist_controls, text="🗑 Wyczyść", 
                             command=self.clear_playlist, **button_style)
        clear_btn.grid(row=0, column=2, padx=5)
        
        # Playlista
        playlist_label = tk.Label(main_frame, text="📋 PLAYLISTA", 
                                 font=('Arial', 12, 'bold'), 
                                 bg='#1a1a2e', fg='#00d9ff')
        playlist_label.pack(pady=(10, 5))
        
        # Frame dla listy z scrollbarem
        list_frame = tk.Frame(main_frame, bg='#16213e')
        list_frame.pack(fill='both', expand=True)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.playlist_box = tk.Listbox(list_frame, 
                                       yscrollcommand=scrollbar.set,
                                       bg='#16213e', 
                                       fg='#e8edf5',
                                       selectbackground='#0f3460',
                                       selectforeground='#00ff88',
                                       font=('Arial', 10),
                                       relief='flat',
                                       highlightthickness=0)
        self.playlist_box.pack(fill='both', expand=True)
        self.playlist_box.bind('<Double-Button-1>', self.play_selected)
        
        scrollbar.config(command=self.playlist_box.yview)
        
    def add_file(self):
        """Dodaje pojedynczy plik MP3 do playlisty"""
        files = filedialog.askopenfilenames(
            title="Wybierz pliki MP3",
            filetypes=[("MP3 Files", "*.mp3"), ("All Files", "*.*")]
        )
        for file in files:
            if file not in self.playlist:
                self.playlist.append(file)
                filename = os.path.basename(file)
                self.playlist_box.insert(tk.END, filename)
    
    def add_folder(self):
        """Dodaje wszystkie pliki MP3 z folderu do playlisty"""
        folder = filedialog.askdirectory(title="Wybierz folder z muzyką")
        if folder:
            for file in Path(folder).rglob("*.mp3"):
                file_path = str(file)
                if file_path not in self.playlist:
                    self.playlist.append(file_path)
                    self.playlist_box.insert(tk.END, file.name)
    
    def clear_playlist(self):
        """Czyści playlistę"""
        self.stop_track()
        self.playlist.clear()
        self.playlist_box.delete(0, tk.END)
        self.current_track_index = -1
        self.track_title.config(text="Brak utworu")
        self.track_info.config(text="00:00 / 00:00")
    
    def play_selected(self, event):
        """Odtwarza wybrany utwór z listy"""
        selection = self.playlist_box.curselection()
        if selection:
            self.current_track_index = selection[0]
            self.play_track()
    
    def play_track(self):
        """Odtwarza aktualny utwór"""
        if 0 <= self.current_track_index < len(self.playlist):
            try:
                track_path = self.playlist[self.current_track_index]
                pygame.mixer.music.load(track_path)
                pygame.mixer.music.play()
                
                self.is_playing = True
                self.is_paused = False
                self.play_btn.config(text="⏸ Pauza")
                
                # Aktualizacja wyświetlanych informacji
                filename = os.path.basename(track_path)
                self.track_title.config(text=filename)
                
                # Podświetl aktualny utwór
                self.playlist_box.selection_clear(0, tk.END)
                self.playlist_box.selection_set(self.current_track_index)
                self.playlist_box.see(self.current_track_index)
                
            except Exception as e:
                print(f"Błąd odtwarzania: {e}")
    
    def play_pause(self):
        """Odtwarza lub pauzuje muzykę"""
        if not self.playlist:
            return
        
        if not self.is_playing:
            if self.current_track_index == -1:
                self.current_track_index = 0
            self.play_track()
        elif self.is_paused:
            pygame.mixer.music.unpause()
            self.is_paused = False
            self.play_btn.config(text="⏸ Pauza")
        else:
            pygame.mixer.music.pause()
            self.is_paused = True
            self.play_btn.config(text="▶ Play")
    
    def stop_track(self):
        """Zatrzymuje odtwarzanie"""
        pygame.mixer.music.stop()
        self.is_playing = False
        self.is_paused = False
        self.play_btn.config(text="▶ Play")
        self.progress_var.set(0)
    
    def next_track(self):
        """Przechodzi do następnego utworu"""
        if self.playlist:
            self.current_track_index = (self.current_track_index + 1) % len(self.playlist)
            self.play_track()
    
    def previous_track(self):
        """Przechodzi do poprzedniego utworu"""
        if self.playlist:
            self.current_track_index = (self.current_track_index - 1) % len(self.playlist)
            self.play_track()
    
    def change_volume(self, value):
        """Zmienia głośność"""
        self.volume = float(value) / 100
        pygame.mixer.music.set_volume(self.volume)
    
    def seek_track(self, value):
        """Przewija utwór (ograniczona funkcjonalność w pygame)"""
        # Pygame ma ograniczoną możliwość przewijania MP3
        pass
    
    def format_time(self, seconds):
        """Formatuje czas do mm:ss"""
        mins = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{mins:02d}:{secs:02d}"
    
    def update_time(self):
        """Aktualizuje wyświetlany czas i progress bar"""
        if self.is_playing and not self.is_paused:
            # Sprawdź czy utwór się zakończył
            if not pygame.mixer.music.get_busy():
                self.next_track()
            else:
                # Aktualizuj progress bar (przybliżony czas)
                pos = pygame.mixer.music.get_pos() / 1000
                if pos > 0:
                    self.track_info.config(text=f"{self.format_time(pos)} / --:--")
        
        # Wywołaj ponownie po 100ms
        self.root.after(100, self.update_time)

def main():
    root = tk.Tk()
    app = MusicPlayer(root)
    root.mainloop()

if __name__ == "__main__":
    main()
