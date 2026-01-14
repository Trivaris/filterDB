{
  python3Packages,
  lib,
  ...
}:
python3Packages.buildPythonApplication {
  pname = "filterDB";
  version = "1.0.0";  
  src = ./.;

  pyproject = true;
  build-system = [ python3Packages.setuptools ];

  propagatedBuildInputs = [
    python3Packages.pandas
    python3Packages.sqlite-utils
    python3Packages.tkinter
    python3Packages.ttkbootstrap
  ];
}
