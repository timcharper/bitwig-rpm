# Agent Context: Bitwig RPM Builder

This repository is dedicated to converting Bitwig Studio's official Debian package into an RPM package.

## Project Structure

- `build.sh`: The main entry point for the build process. It takes the deb path and version as arguments.
- `bitwig-studio.spec`: The RPM specification file used by `rpmbuild`.

## Key Information for Agents

- **Build Environment**: The script uses `/tmp/bitwig-rpm-build` as the RPM top directory to avoid cluttering the user's `~/rpmbuild` directory.
- **Dependencies**: The `.spec` file contains a list of runtime dependencies required by Bitwig Studio on Fedora-based systems.
- **Extraction**: The `.deb` format is essentially an `ar` archive containing `data.tar.zst`, `data.tar.xz`, or `data.tar.gz`. The `.spec` file handles this extraction.
- **Version Management**: The version is passed dynamically from `build.sh` to `rpmbuild` using the `--define "version ..."` flag.

## Common Tasks

- **Updating Dependencies**: If a new version of Bitwig Studio requires new system libraries, update the `Requires:` section in `bitwig-studio.spec`.
- **Modifying Build Logic**: Changes to how the package is extracted or installed should be made in the `%prep`, `%build`, or `%install` sections of the `.spec` file.
