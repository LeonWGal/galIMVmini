<h1 align="center">galIMVmini 2.0.0</h1>

<p align="center">mini · Инспектор одного изображения · Python / PyQt6<br /><a href="README.md">English</a> · <strong>Русский</strong></p>

![galIMVmini · Графит · Purple](docs/screenshots/readme/ru/viewer-dark.png)

<p align="center">
  <img src="docs/assets/badges/python.svg" alt="Python 3" height="26" />
  <img src="docs/assets/badges/pyqt.svg" alt="PyQt6 Widgets" height="26" />
  <img src="docs/assets/badges/windows.svg" alt="Windows" height="26" />
  <img src="docs/assets/badges/locales.svg" alt="20 interface languages" height="26" />
  <img src="docs/assets/badges/license.svg" alt="MIT license" height="26" />
</p>
<p align="center">
  <img src="docs/assets/badges/a1111.svg" alt="Automatic1111 parameter text" height="26" />
  <img src="docs/assets/badges/comfyui.svg" alt="ComfyUI graphs" height="26" />
  <img src="docs/assets/badges/novelai.svg" alt="NovelAI JSON" height="26" />
</p>

Откройте AI-изображение и изучите его промпт, параметры генерации и встроенные метаданные в одном окне. Холст и инспектор расположены рядом: проверяйте детали и копируйте нужные значения.

**Windows x64 · 2.0.0** · [EXE](https://github.com/LeonWGal/galIMVmini/releases/download/v2.0.0/galIMVmini-2.0.0-Windows-x64-Portable.exe) · [ZIP](https://github.com/LeonWGal/galIMVmini/releases/download/v2.0.0/galIMVmini-2.0.0-Windows-x64-Portable.zip) · [SHA-256](https://github.com/LeonWGal/galIMVmini/releases/download/v2.0.0/SHA256SUMS.txt)

## Начните с изображения

Для запуска из исходников см. [инструкцию запуска](#запустите-из-исходников).

1. Откройте `galIMVmini.exe` из portable-папки. В проекте она находится в `dist/galIMVmini/`. Python входит в комплект.
2. Нажмите **Открыть** (`Ctrl+O`) или перетащите изображение на холст. Превью и метаданные появятся рядом.
3. Выберите вкладку **Промпт**, **Метаданные** или **Исходные данные**, чтобы изучить нужные данные.

## Проверяйте всё в одном окне

Основные действия:

- **Рассматривайте изображение.** Меняйте масштаб, перемещайте холст и открывайте полноэкранный просмотр.
- **Читайте структурированные данные.** Изучайте промпты, параметры, соотношение сторон, категории метаданных и исходный текст.
- **Сохраняйте результат.** Копируйте промпт или экспортируйте метаданные в TXT, Markdown, JSON и CSV.

## Посмотрите дальше промпта

Инспектор разделяет читаемые промпты, категории метаданных и исходное содержимое. Параметры генерации и расширений появляются, когда они есть в файле; для фотографий доступны данные EXIF.

<p align="center"><img src="docs/screenshots/readme/ru/metadata.png" alt="Категории метаданных в galIMV mini" /></p>

Парсер читает параметры Automatic1111, графы ComfyUI, JSON NovelAI, текст PNG, EXIF и соседние `.txt`-файлы. Набор полей зависит от содержимого изображения.

## Выберите общее оформление

Откройте настройки оформления через кнопку на панели или `Ctrl+,`. Выберите тему, один из 12 акцентов Lobe и один из 8 подтонов. Иконка программы меняет цвет вместе с акцентом. Панели используют сплошную заливку без стекла и авроры. На верхнем снимке выбран «Графит» с акцентом Purple, ниже — «Холодный алебастр» с Blue.

![galIMVmini · Холодный алебастр · Blue](docs/screenshots/readme/ru/viewer-light.png)

## Полезные сочетания

Основные сочетания для работы с клавиатуры:

| Сочетание | Действие |
| --- | --- |
| `Ctrl+O` | Открыть изображение |
| `Ctrl+H` | Открыть недавние файлы |
| `Ctrl+C` | Скопировать промпт |
| `Ctrl+E` | Экспортировать метаданные |
| `0 / 1` | Вписать изображение / показать 100% |
| `I / F11` | Показать инспектор / включить полный экран |

## Запустите из исходников

Нужен Python 3; приложение проверено с Python 3.14. Зависимости PyQt6, Pillow и pyperclip перечислены в `requirements.txt`.

Из папки проекта выполните:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe main.py
```

Чтобы собрать portable-папку, установите PyInstaller в это окружение и выполните:

```powershell
.venv\Scripts\python.exe -m pip install pyinstaller
.venv\Scripts\python.exe build_exe.py
```

Результат находится в `dist/galIMVmini/`.

## Файлы и документация

Программа читает локальные изображения. Настройки и кэш находятся в `%LOCALAPPDATA%/LeonWGal/galIMVmini`, временные файлы — в `%TEMP%/LeonWGal/galIMVmini`.

См. [справочник общего интерфейса](docs/shared-ui.md): иконки, палитры, размеры элементов и проверки.

Откройте тестовое изображение и убедитесь, что превью и его метаданные появились в инспекторе. Затем выберите тему и язык интерфейса.

---

**LeonWGal** · [Лицензия MIT](LICENSE)
