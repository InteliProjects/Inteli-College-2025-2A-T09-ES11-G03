{
  description = "Spell Checker - Word proximity analysis for Excel data validation";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = nixpkgs.legacyPackages.${system};

        python = pkgs.python313;

        pythonEnv = python.withPackages (ps: with ps; [
          pandas
          openpyxl
          xlrd
          rich
          prompt-toolkit
          setuptools
          wheel
          pip
        ]);

      in
      {
        # Development shell
        devShells.default = pkgs.mkShell {
          buildInputs = with pkgs; [
            pythonEnv
            uv

            # System libraries needed by numpy/pandas
            stdenv.cc.cc.lib
            zlib

            # Optional but useful
            git
          ];

          shellHook = ''
            echo "=========================================="
            echo "Spell Checker Development Environment"
            echo "=========================================="
            echo ""
            echo "Python: $(python --version)"
            echo "uv: $(uv --version)"
            echo ""
            echo "Available commands:"
            echo "  python spell_checker/demo_cli.py    - Run demo (no pandas install needed)"
            echo "  python spell_checker/test_algorithms.py - Test algorithms"
            echo "  uv venv .venv                        - Create venv with uv"
            echo "  uv pip install -e .                  - Install spell_checker"
            echo "  python -m spell_checker analyze FILE - Run CLI"
            echo ""
            echo "Quick start:"
            echo "  cd /home/mister/code/2025-2A-T09-ES11-G03/src"
            echo "  python spell_checker/demo_cli.py"
            echo ""

            # Set up library path for numpy
            export LD_LIBRARY_PATH="${pkgs.stdenv.cc.cc.lib}/lib:$LD_LIBRARY_PATH"
          '';

          # Environment variables
          PYTHONPATH = ".";
        };

        # App for running the CLI directly
        apps.default = {
          type = "app";
          program = "${pkgs.writeShellScript "spell-checker" ''
            export LD_LIBRARY_PATH="${pkgs.stdenv.cc.cc.lib}/lib:$LD_LIBRARY_PATH"
            cd /home/mister/code/2025-2A-T09-ES11-G03/src
            ${pythonEnv}/bin/python -m spell_checker "$@"
          ''}";
        };

        # Package definition
        packages.default = python.pkgs.buildPythonApplication {
          pname = "spell-checker";
          version = "0.1.0";

          src = ./.;

          propagatedBuildInputs = with python.pkgs; [
            pandas
            openpyxl
            xlrd
          ];

          meta = with pkgs.lib; {
            description = "Word proximity analysis for Excel data validation";
            license = licenses.free;
          };
        };
      }
    );
}
