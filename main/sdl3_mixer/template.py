pkgname = "sdl3_mixer"
pkgver = "3.2.6"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DCMAKE_BUILD_TYPE=Release",
    "-DSDLMIXER_TESTS=OFF",
    "-DSDLMIXER_EXAMPLES=OFF",
    "-DSDLMIXER_FLAC_LIBFLAC=ON",
    "-DSDLMIXER_FLAC_DRFLAC=OFF",
    "-DSDLMIXER_FLAC_LIBFLAC_SHARED=OFF",
    "-DSDLMIXER_GME=OFF",
    "-DSDLMIXER_MP3_MPG123=ON",
    "-DSDLMIXER_MP3_DRMP3=OFF",
    "-DSDLMIXER_MP3_MPG123_SHARED=OFF",
    "-DSDLMIXER_MIDI_FLUIDSYNTH=ON",
    "-DSDLMIXER_MIDI_FLUIDSYNTH_SHARED=OFF",
    "-DSDLMIXER_MIDI_TIMIDITY=OFF",
    "-DSDLMIXER_OPUS=ON",
    "-DSDLMIXER_OPUS_SHARED=OFF",
    "-DSDLMIXER_VORBIS_STB=OFF",
    "-DSDLMIXER_VORBIS_VORBISFILE=ON",
    "-DSDLMIXER_VORBIS_VORBISFILE_SHARED=OFF",
    "-DSDLMIXER_WAVPACK=ON",
    "-DSDLMIXER_WAVPACK_SHARED=OFF",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "flac-devel",
    "fluidsynth-devel",
    "libvorbis-devel",
    "mpg123-devel",
    "opusfile-devel",
    "sdl3-devel",
    "wavpack-devel",
]
pkgdesc = "SDL audio mixer library"
license = "Zlib"
url = "https://github.com/libsdl-org/SDL_mixer"
source = (
    f"https://libsdl.org/projects/SDL_mixer/release/SDL3_mixer-{pkgver}.tar.gz"
)
sha256 = "21ae2d101350e0aae075383c01a51aa5a66f18bf87181fd83df1707926b50569"
# no check target
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")


@split("devel")
def _(self):
    return self.default_devel()
