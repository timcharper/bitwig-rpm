#!/bin/bash
set -e

if [ "$#" -ne 2 ]; then
    echo "Usage: $0 <path-to-deb> <version>"
    echo "Example: $0 ~/Downloads/bitwig-studio-6.0.deb 6.0"
    exit 1
fi

DEB_PATH=$1
VERSION=$2
DEB_NAME=$(basename "${DEB_PATH}")
BUILD_DIR="/tmp/bitwig-rpm-build"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "--- Setting up build environment in ${BUILD_DIR} ---"
rm -rf "${BUILD_DIR}"
mkdir -p "${BUILD_DIR}"/{SOURCES,SPECS,RPMS,SRPMS,BUILD,BUILDROOT}

if [ ! -f "${DEB_PATH}" ]; then
    echo "Error: ${DEB_PATH} not found."
    exit 1
fi

echo "--- Preparing Sources ---"
cp "${DEB_PATH}" "${BUILD_DIR}/SOURCES/bitwig-studio-${VERSION}.deb"
cp "${SCRIPT_DIR}/bitwig-studio.spec" "${BUILD_DIR}/SPECS/"

echo "--- Building RPM ---"
# Define %_topdir to use /tmp instead of ~/rpmbuild
QA_RPATHS=0x0002 rpmbuild -bb \
    --define "_topdir ${BUILD_DIR}" \
    --define "version ${VERSION}" \
    "${BUILD_DIR}/SPECS/bitwig-studio.spec"

echo "--- Build Complete ---"
RPM_FILE=$(ls ${BUILD_DIR}/RPMS/x86_64/bitwig-studio-${VERSION}-*.rpm)
echo "Package is located at: ${RPM_FILE}"
