<dev align="center">

# lrcfeed
</div>

a quick python script that fetches lyrics from [lrclib](lrclib.net) and adds them in your music files

## Installing

you can use pipx (if you have it)

```sh
pipx install git+https://github.com/ImAlekzzz/lrcfeed.git
```

or you can du it with a .venv

```sh
git clone https://github.com/ImAlekzzz/lrcfeed.git
cd lrcfeed
python3 -m venv ~/.venvs/lrcfeed
~/.venvs/lrcfeed/bin/pip install .
mkdir -p ~/.local/bin
ln -sf ~/.venvs/lrcfeed/bin/lrcfeed ~/.local/bin/lrcfeed
```

## Use

if you want to do your `~/Music/` folder, run

```sh
lrcfeed
```

else do

```sh
lrcfeed test.mp3
```
```sh
lrcfeed ~/test/
```

random text
