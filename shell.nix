{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  buildInputs = [
    pkgs.python3
    pkgs.python3Packages.flask
    pkgs.python3Packages.requests
    pkgs.python3Packages.gunicorn
    pkgs.python3Packages.python-dotenv
  ];
}
