# NGL Spammer ⚡

A PyQt6 desktop app with a terminal-style interface, live statistics and a built-in YouTube player.

![NGL Spammer desktop interface](screenshot.png)

## Features

- **Live stats** — accepted responses, errors and average speed.
- **YouTube player** — play, pause, repeat, seek and adjust the volume.
- **Video background** — play a video behind the terminal with an adjustable frame rate.
- **Saved settings** — text size, log history, timestamps and playback preferences.
- **Session controls** — stop or reset a session directly from the window.

## Quick start

Requires Python 3.12+.

```sh
git clone https://github.com/tomisek158/ngl-spammer.git
cd ngl-spammer
python -m pip install -U -r requirements.txt
python main.py
```

The app creates `messages.txt` and `proxies.txt` on first run. Keep these files local.

<details>
<summary>Linux dependencies</summary>

```sh
sudo apt install libxcb-cursor0 libegl1 libopengl0 libpulse0
```

You can also launch with `./run.sh`.

</details>

<details>
<summary>Build an executable</summary>

On Windows, run `build_exe.bat`. Otherwise:

```sh
python -m pip install pyinstaller
python build_exe.py
```

The executable is saved in `dist/`.

</details>

## Disclaimer

> [!WARNING]
> **Educational purposes only**
>
> This project is intended to demonstrate the risks of automated messaging on NGL and support responsible reporting to ngl.link. It is not intended to harm users, encourage harassment or disrupt the service.
>
> Use this app only for learning and research, and only where you have permission.
> You are responsible for your actions. The app comes with no guarantees.
> Where the law allows, the author is not responsible for damage caused by its use.
