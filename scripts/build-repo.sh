#!/usr/bin/env bash
set -euo pipefail

VERSION="1.2.0"
DEB="pool/main/c/com.siriai.app/SiriAIApp_${VERSION}_iphoneos-arm.deb"
BASE_URL="https://cdn.jsdelivr.net/gh/Criwoma/siriai-repo@gh-pages"

if [ ! -f "$DEB" ]; then
  echo "missing $DEB"
  exit 1
fi

SIZE=$(stat -c%s "$DEB")
MD5=$(md5sum "$DEB" | awk '{print $1}')
SHA1=$(sha1sum "$DEB" | awk '{print $1}')
SHA256=$(sha256sum "$DEB" | awk '{print $1}')

cat > Packages <<EOF
Package: com.siriai.app
Name: Siri AI
Version: ${VERSION}
Architecture: iphoneos-arm
Description: Siri AI 独立应用 - 自带录音和语音识别、聊天问答、多 Token 分组并存（慢响应切换 / 余额不足自动切换）、Token 加密存储与防复制、支持 17 种主流 AI 服务商/协议，内置操作手机与联网搜索技能，可选 feng-30m 与原 TinyStories 15M 两种离线本地模型。
Homepage: ${BASE_URL}/
Maintainer: Siri AI
Author: Siri AI
Section: Applications
Depends: firmware (>= 7.0)
Installed-Size: 1160
Icon: ${BASE_URL}/icons/com.siriai.app.png
Filename: ${DEB}
Size: ${SIZE}
MD5sum: ${MD5}
SHA1: ${SHA1}
SHA256: ${SHA256}

EOF

gzip -9 -n -c Packages > Packages.gz
bzip2 -9 -c Packages > Packages.bz2

MD5_P=$(md5sum Packages | awk '{print $1}')
MD5_G=$(md5sum Packages.gz | awk '{print $1}')
MD5_B=$(md5sum Packages.bz2 | awk '{print $1}')
SIZE_P=$(stat -c%s Packages)
SIZE_G=$(stat -c%s Packages.gz)
SIZE_B=$(stat -c%s Packages.bz2)

SHA1_P=$(sha1sum Packages | awk '{print $1}')
SHA1_G=$(sha1sum Packages.gz | awk '{print $1}')
SHA1_B=$(sha1sum Packages.bz2 | awk '{print $1}')

SHA256_P=$(sha256sum Packages | awk '{print $1}')
SHA256_G=$(sha256sum Packages.gz | awk '{print $1}')
SHA256_B=$(sha256sum Packages.bz2 | awk '{print $1}')

cat > Release <<EOF
Origin: Siri AI
Label: Siri AI
Suite: stable
Version: 1.2.0
Codename: ios
Architectures: iphoneos-arm
Components: main
Description: Siri AI Cydia Repo
Homepage: ${BASE_URL}/
Icon: ${BASE_URL}/CydiaIcon.png
Date: $(date -Ru)
MD5Sum:
 ${MD5_P} ${SIZE_P} Packages
 ${MD5_G} ${SIZE_G} Packages.gz
 ${MD5_B} ${SIZE_B} Packages.bz2
SHA1:
 ${SHA1_P} ${SIZE_P} Packages
 ${SHA1_G} ${SIZE_G} Packages.gz
 ${SHA1_B} ${SIZE_B} Packages.bz2
SHA256:
 ${SHA256_P} ${SIZE_P} Packages
 ${SHA256_G} ${SIZE_G} Packages.gz
 ${SHA256_B} ${SIZE_B} Packages.bz2
EOF

echo "deb: size=${SIZE} md5=${MD5} sha256=${SHA256}"
echo "Packages: ${SIZE_P} bytes; Packages.gz: ${SIZE_G} bytes; Packages.bz2: ${SIZE_B} bytes"
