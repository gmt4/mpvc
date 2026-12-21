{
  description = "Minimalist mpc-like CLI and TUI/Web controller for mpv";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "x86_64-darwin" "aarch64-darwin" ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in {
      packages = forAllSystems (pkgs: {
        default = pkgs.stdenvNoCC.mkDerivation {
          pname = "mpvc";
          version = "2.0";
          src = ../..;

          nativeBuildInputs = [ pkgs.makeWrapper ];

          installPhase = ''
            mkdir -p $out/bin $out/share/man/man1 $out/share/doc/mpvc
            install -m755 mpvc extras/mpvc-* $out/bin/
            ln -s mpvc $out/bin/m
            ln -s mpvc-fzf $out/bin/mx
            install -m644 docs/man/man1/*.1 $out/share/man/man1/
            install -m644 README.md docs/config/* $out/share/doc/mpvc/
            for bin in $out/bin/mpvc $out/bin/mpvc-*; do
              wrapProgram "$bin" --prefix PATH : ${ pkgs.lib.makeBinPath [
                  pkgs.mpv pkgs.socat pkgs.fzf pkgs.yt-dlp pkgs.jq pkgs.curl pkgs.gawk
                  pkgs.python3 pkgs.ffmpeg-headless pkgs.openssl pkgs.qrencode pkgs.coreutils
              ]}
            done
          '';

          meta = with pkgs.lib; {
            description = "Minimalist mpc-like CLI and TUI/Web controller for mpv";
            homepage = "https://github.com/gmt4/mpvc";
            license = [ licenses.mit licenses.gpl2Plus ];
            platforms = platforms.unix;
          };
        };
      });
    };
}
