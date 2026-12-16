# 🚢 Trade Empires: World's Largest Merchandise Exporters (1960 – Oct 2026) | Oceanic 3D Edition
# 🚢 Торговые империи: Крупнейшие страны — экспортеры товаров (1960 – Окт 2026) | Oceanic 3D

![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![Format 9:16 MP4](https://img.shields.io/badge/Output-1080x1920%20MP4%20(30%20FPS)-2dd4bf.svg)
![Audio CC0](https://img.shields.io/badge/Audio-CC0%201.0%20Public%20Domain-success.svg)

**[English](#english)** | **[Русский](#русский)**

---

## 🖼️ Visual Preview / Превью кадров (1990 vs 2026)

| **1990: US, Germany, Japan & Asian Tigers / Битва гигантов и «азиатские тигры»** | **2026: China's WTO Dominance & New Hubs / Доминирование Китая и новые хабы** |
| :---: | :---: |
| ![1990 Preview](previews/preview_1990.png) | ![2026 Preview](previews/preview_2026.png) |

---

<a name="english"></a>
## 🇬🇧 English

### Overview
An automated, self-contained Python pipeline that renders a **40-second vertical HD (9:16, 1080x1920, 30 FPS) MP4 video** with a modern progressive-synth soundtrack. It visualizes the history of globalization through **Annual Merchandise Exports by Country (in Billion & Trillion USD)** from **1960 to October 2026** based on **World Trade Organization (WTO)** and **World Bank** historical datasets.

### Historical Drama & Key Turning Points
* **Battle for "Workshop of the World" (1960–1990s):** For decades, the United States, Germany, and Japan compete fiercely at the top of global manufacturing exports.
* **Rise of the Asian Tigers (1980s–1990s):** South Korea, Taiwan, and Singapore surge into the global top 12 through electronics, semiconductors, and maritime trade hubs.
* **China's 2001 WTO Entry & Historic Surge:** Following its accession to the World Trade Organization in December 2001, China overtakes Japan, Germany, and the United States to become the undisputed #1 export superpower ($3.68T by 2026).
* **Supply Chain Shifts (2020–2026):** Nearshoring and global manufacturing diversification propel Mexico, Vietnam, India, and the UAE to record export volumes.

### Key Visual & Technical Features
* **"Oceanic Trade Routes" 3D Aesthetic:** Deep emerald oceanic background (`#031114` / `#061b20`) paired with smooth, glossy 3D capsules transitioning from deep sea-green (`#0f766e`) to bright turquoise-gold (`#2dd4bf` -> `#fde047`) and glowing **coral-amber (`#fb7185` / `#fecdd3`)** during an export boom (`▲`).
* **Maritime Navigation Waypoints & Trade-Wind Wave Animation:** Twinkling navigation beacons drift across the oceanic background while a luminous trade-wind wave glides along each 3D capsule.
* **Royalty-Free Progressive Synth Soundtrack (`CC0 1.0`):** Automatically synthesizes a 40-second stereo track (*"Oceanic Trade Winds"* — sidechain progressive synth-bass, lush oceanic pads, and crisp navigation beacon arpeggios) with a `MUSIC_LICENSE_CC0.txt` certificate.
* **Zero System Clutter (Auto-Venv & Self-Cleanup):** `run.py` automatically creates a temporary `.venv_trade_race` virtual environment, installs all required packages (including a portable `FFmpeg` binary via `imageio-ffmpeg`), renders the final `.mp4`, and removes the virtual environment and temporary files upon completion (preserving `previews/` for GitHub).

### Quick Start
1. Ensure **Python 3.8+** is installed on your machine.
2. Clone this repository or extract the project archive.
3. Run the generator with a single command:
   ```bash
   python run.py
   ```
   *(On macOS/Linux, you may use `python3 run.py`)*.

### Repository Structure & Output Files
* `run.py` — Self-contained 3D video & audio generator script (100% English codebase).
* `previews/preview_1990.png` & `previews/preview_2026.png` — High-resolution 9:16 frame previews for GitHub documentation.
* `global_trade_empires_1960_2026_shorts.mp4` — Final 40-second 1080x1920 vertical video with audio (generated upon running `run.py`).
* `MUSIC_LICENSE_CC0.txt` — Public Domain (CC0 1.0) license certificate for the audio track.
* `YOUTUBE_DESCRIPTION.txt` — Ready-to-use title, description, data sources, and tags for social media publishing.

---

<a name="русский"></a>
## 🇷🇺 Русский

### Описание проекта
Полностью автономный генератор на Python, создающий **40-секундный вертикальный видеоролик высокой четкости (9:16, 1080x1920, 30 FPS) в формате `.mp4`** с современным прогрессив-синт саундтреком. Видео наглядно демонстрирует историю мировой глобализации через **годовой объем товарного экспорта по странам (в миллиардах и триллионах долларов США, USD)** с **1960 по октябрь 2026 года** по данным **Всемирной торговой организации (WTO)** и **Всемирного банка (World Bank)**.

### Драматургия и ключевые повороты истории
* **Борьба за звание «главной фабрики мира» (1960–1990-е):** Десятилетиями США, Германия и Япония ведут плотную борьбу за лидерство в мировом экспорте.
* **Прорыв «азиатских тигров» (1980–90-е):** В элиту мировой торговли стремительно врываются Южная Корея, Тайвань и Сингапур.
* **Вступление Китая в ВТО (2001) и вертикальный взлет:** После присоединения к ВТО Китай совершает исторический обгон Японии, Германии и США, выходя на абсолютное 1-е место в мире ($3.68 трлн к 2026 году).
* **Новые производственные хабы (2020–2026):** Перестройка глобальных цепочек поставок резко укрепляет позиции Мексики, Вьетнама, Индии и ОАЭ.

### Ключевые визуальные и технические особенности
* **Эстетика морской логистики «Oceanic Trade Routes»:** Глубокий темно-изумрудный океанический фон (`#031114` / `#061b20`) и гладкие 3D-капсулы с градиентом от морской волны (`#0f766e`) к яркому бирюзово-золотому (`#2dd4bf` -> `#fde047`) и **коралловому оттенку (`#fb7185` / `#fecdd3`)** при экспортном буме (`▲`).
* **Навигационные маяки и волна торговых ветров:** На фоне плавно дрейфуют и мерцают навигационные точки морских маршрутов, а вдоль каждой 3D-капсулы пробегает световая волна.
* **Лицензионно чистая музыка (`CC0 1.0`):** Скрипт процедурно синтезирует 40-секундную стереодорожку (*«Oceanic Trade Winds»* — динамичный прогрессив-синт бас, объемные океанические пэды и кристальное навигационное арпеджио) и создает сертификат `MUSIC_LICENSE_CC0.txt`.
* **Полная самоочистка (Auto-Venv & Cleanup):** При запуске `run.py` сам создает изолированную виртуальную среду `.venv_trade_race`, скачивает внутрь все библиотеки и портативный видеокодек `FFmpeg` (`imageio-ffmpeg`), собирает готовый `.mp4` и автоматически удаляет виртуальную среду и временные файлы после завершения (сохраняя папку `previews/` для GitHub).

### Быстрый запуск
1. Убедитесь, что у вас установлен **Python 3.8+**.
2. Склонируйте репозиторий или распакуйте архив проекта.
3. Запустите генерацию одной командой в терминале (PowerShell / Bash):
   ```bash
   python run.py
   ```
   *(На macOS / Linux может использоваться команда `python3 run.py`)*.

### Структура репозитория и итоговые файлы
* `run.py` — автономный скрипт генерации 3D-видео и аудио (весь код внутри на английском языке).
* `previews/preview_1990.png` и `previews/preview_2026.png` — превью кадров высокого разрешения для витрины GitHub.
* `global_trade_empires_1960_2026_shorts.mp4` — готовый 40-секундный вертикальный видеоролик со звуком (создается после запуска `run.py`).
* `MUSIC_LICENSE_CC0.txt` — сертификат свободной лицензии (CC0 1.0 Public Domain) на музыкальную дорожку.
* `YOUTUBE_DESCRIPTION.txt` — готовые заголовки, описание, источники и теги для загрузки на YouTube / Reels / TikTok.
