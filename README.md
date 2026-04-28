# Bitwig Studio RPM Builder

This project provides a script and an RPM specification file to convert the Bitwig Studio Debian package (.deb) into an installable RPM package for distributions like Fedora.

## Prerequisites

- `rpm-build`
- `binutils` (for `ar`)
- `zstd` (for extracting `data.tar.zst` if present in the deb)
- `tar`

On Fedora, you can install these with:
```bash
sudo dnf install rpm-build binutils zstd tar
```

## Usage

Use the `build.sh` script to build the RPM. You must provide the path to the Bitwig `.deb` file and the version.

```bash
./build.sh <path-to-deb> <version>
```

### Example

```bash
./build.sh ~/Downloads/bitwig-studio-5.1.9.deb 5.1.9
```

The resulting RPM will be located in `/tmp/bitwig-rpm-build/RPMS/x86_64/`.

## How it works

1. The script sets up a temporary RPM build environment in `/tmp/bitwig-rpm-build`.
2. It copies the `.deb` file and the `.spec` file to the appropriate locations.
3. It runs `rpmbuild` to:
   - Extract the `.deb` file using `ar`.
   - Extract the internal `data.tar.*` archive.
   - Package the resulting files into an RPM with the appropriate dependencies.
