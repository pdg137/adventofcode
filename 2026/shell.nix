let
  mynix = import ./defs.nix;
  pkgs = mynix.pkgs;

in

mynix.mkBuildableShell {
  packages = [
    pkgs.python3
    pkgs.inotify-tools
  ];
}
