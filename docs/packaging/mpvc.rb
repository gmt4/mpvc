class Mpvc < Formula
  desc "Minimalist mpc-like CLI and TUI/Web controller for mpv"
  homepage "https://github.com/gmt4/mpvc"
  url "https://github.com/gmt4/mpvc", using: :git, branch: "master"
  version "2.0-git"
  license all_of: ["MIT", "GPL-2.0-or-later"]

  depends_on "curl"
  depends_on "fzf"
  depends_on "jq"
  depends_on "mpv"
  depends_on "socat"
  depends_on "yt-dlp"

  depends_on "ffmpeg" => :optional
  depends_on "imagemagick" => :optional
  depends_on "openssl@3" => :optional
  depends_on "python@3.13" => :optional
  depends_on "qrencode" => :optional

  def install
    bin.install "mpvc", *Dir["extras/mpvc-*"]
    man1.install Dir["docs/man/man1/*.1"]
    doc.install "README.md", "docs/config"
  end

  test do
    assert_match "mpvc", shell_output("#{bin}/mpvc -v")
  end
end
