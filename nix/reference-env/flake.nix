{
  description = "Living Room Ocean: reference environment for build and test";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "aarch64-darwin" ];
      forAll = f: nixpkgs.lib.genAttrs systems (s: f nixpkgs.legacyPackages.${s});
    in {
      # Build and test run inside this shell, locally and in CI:
      #   nix develop ./nix/reference-env -c make test
      devShells = forAll (pkgs: {
        default = pkgs.mkShell { packages = with pkgs; [ gnumake ]; };
      });
    };
}
