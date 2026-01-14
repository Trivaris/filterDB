{
  pkgs ? import <nixpkgs> {}
}:
pkgs.mkShell {
  packages = [
    (pkgs.python313.withPackages (ps: [
      ps.pandas
      ps.sqlite-utils
      ps.tkinter
      ps.ttkbootstrap
    ]))
  ];
}
